"""AwiiDev · PDF vers Excel — les tableaux d'un PDF dans un classeur Excel propre.

Basé sur pdfplumber (MIT) et openpyxl (MIT). Outil gratuit, non revendable.
"""
from __future__ import annotations

import os
import re
import sys
import tempfile
from datetime import datetime
from pathlib import Path

HERE = Path(__file__).resolve().parent
for p in (HERE, HERE.parent / "kit"):
    if (p / "awiidev_kit.py").exists():
        sys.path.insert(0, str(p))
        break

import gradio as gr  # noqa: E402
import pandas as pd  # noqa: E402
import pdfplumber  # noqa: E402
from openpyxl import Workbook  # noqa: E402
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side  # noqa: E402
from openpyxl.utils import get_column_letter  # noqa: E402

import awiidev_kit as kit  # noqa: E402

SOURCE_URL = "https://github.com/AwiiDev/Pdf-excel"
MAX_PAGES = int(os.environ.get("AWIIDEV_MAX_PAGES", "500"))  # garde-fou pour un serveur partagé

AUTO, LINES, SPACES = "Automatique", "Tableaux avec bordures", "Tableaux sans bordures"
MODES = [AUTO, LINES, SPACES]
LINE_SETTINGS = {"vertical_strategy": "lines", "horizontal_strategy": "lines"}
LAYOUTS = ["Une feuille par tableau", "Tout dans une seule feuille"]

i18n = gr.I18n(
    fr={
        "pdf": "Votre PDF", "pages": "Pages (ex. 1-3, 5) — vide = toutes",
        "mode": "Type de tableaux", "layout": "Classeur", "numbers": "Convertir nombres et dates (1 234,56 · 25/12/2026)",
        "header": "La première ligne est un en-tête", "run": "Convertir en Excel",
        "xlsx": "Classeur Excel", "preview": "Aperçu du premier tableau", "report": "Résultat",
    },
    ar={
        "pdf": "ملف PDF", "pages": "الصفحات (مثال 1-3، 5) — فارغ = الكل",
        "mode": "نوع الجداول", "layout": "المصنف", "numbers": "تحويل الأرقام والتواريخ (1 234,56 · 25/12/2026)",
        "header": "السطر الأول عنوان", "run": "تحويل إلى Excel",
        "xlsx": "ملف Excel", "preview": "معاينة الجدول الأول", "report": "النتيجة",
    },
)

# ---------------------------------------------------------------- conversion

NUM_RE = re.compile(
    r"^(?P<sign>[-+−])?\s*(?P<int>\d{1,3}(?:[\u00a0\u202f .]\d{3})+|\d+)(?:[,.](?P<dec>\d+))?\s*(?P<unit>%|DA|DZD|€|\$|dh)?$",
    re.IGNORECASE,
)
DATE_RE = re.compile(r"^(\d{1,2})[/.-](\d{1,2})[/.-](\d{4})$")


def parse_cell(raw, convert: bool):
    if raw is None:
        return None, None
    s = re.sub(r"\s*\n\s*", " ", str(raw)).strip()
    if not s:
        return None, None
    if not convert:
        return s, None
    d = DATE_RE.match(s)
    if d:
        try:
            return datetime(int(d[3]), int(d[2]), int(d[1])), "DD/MM/YYYY"
        except ValueError:
            return s, None
    m = NUM_RE.match(s)
    if m:
        whole = m["int"]
        # « 0012 », numéros de téléphone, codes : on garde le texte
        if len(whole) > 1 and whole.startswith("0") and not m["dec"]:
            return s, None
        digits = re.sub(r"[\u00a0\u202f .]", "", whole)
        value = float(f"{digits}.{m['dec']}") if m["dec"] else int(digits)
        if m["sign"] in ("-", "−"):
            value = -value
        unit = (m["unit"] or "").upper()
        if unit == "%":
            return value / 100, "0.00%" if m["dec"] else "0%"
        decimals = len(m["dec"]) if m["dec"] else 0
        fmt = "#,##0" + ("." + "0" * min(decimals, 4) if decimals else "")
        if unit in ("DA", "DZD"):
            fmt += ' "DA"'
        elif unit == "€":
            fmt += ' "€"'
        return value, fmt
    return s, None


def parse_pages(spec: str, total: int) -> list[int]:
    if not spec or not spec.strip():
        return list(range(1, total + 1))
    pages: list[int] = []
    for part in re.split(r"[,;\s]+", spec.strip()):
        if not part:
            continue
        if "-" in part:
            a, _, b = part.partition("-")
            a, b = int(a or 1), int(b or total)
            pages.extend(range(min(a, b), max(a, b) + 1))
        else:
            pages.append(int(part))
    return [p for p in dict.fromkeys(pages) if 1 <= p <= total]


def _cells(line_words, gap):
    """Regroupe les mots d'une ligne en cellules : un grand espace sépare deux cellules."""
    cells = []
    for w in line_words:
        if cells and w["x0"] - cells[-1]["x1"] < gap:
            cells[-1]["text"] += " " + w["text"]
            cells[-1]["x1"] = w["x1"]
        else:
            cells.append({"text": w["text"], "x0": w["x0"], "x1": w["x1"]})
    return cells


def borderless_tables(page, used_boxes=()):
    """Tableaux sans traits : colonnes déduites des espaces vides communs à toutes les lignes."""
    def inside(w):
        return any(b[0] - 1 <= w["x0"] and w["x1"] <= b[2] + 1 and b[1] - 1 <= w["top"] and w["bottom"] <= b[3] + 1 for b in used_boxes)

    words = [w for w in page.extract_words(x_tolerance=1.5, y_tolerance=3) if not inside(w)]
    if not words:
        return []
    words.sort(key=lambda w: (round(w["top"]), w["x0"]))
    lines = []
    for w in words:
        if lines and abs(w["top"] - lines[-1]["top"]) <= 3:
            lines[-1]["words"].append(w)
        else:
            lines.append({"top": w["top"], "bottom": w["bottom"], "words": [w]})
    sizes = sorted(w["bottom"] - w["top"] for w in words)
    h = sizes[len(sizes) // 2] or 10
    gap = max(5.0, h * 0.75)
    for ln in lines:
        ln["words"].sort(key=lambda w: w["x0"])
        ln["cells"] = _cells(ln["words"], gap)

    blocks, cur = [], []
    for ln in lines:
        ok = len(ln["cells"]) >= 3
        near = cur and ln["top"] - cur[-1]["bottom"] < h * 2.2
        if ok and (not cur or near):
            cur.append(ln)
        else:
            if len(cur) >= 3:
                blocks.append(cur)
            cur = [ln] if ok else []
    if len(cur) >= 3:
        blocks.append(cur)

    tables = []
    for block in blocks:
        spans = sorted((c["x0"], c["x1"]) for ln in block for c in ln["cells"])
        cols = []
        for a, b in spans:
            if cols and a <= cols[-1][1] + 2:
                cols[-1][1] = max(cols[-1][1], b)
            else:
                cols.append([a, b])
        if len(cols) < 2:
            continue
        rows = []
        for ln in block:
            row = [""] * len(cols)
            for c in ln["cells"]:
                k = max(range(len(cols)), key=lambda i: min(c["x1"], cols[i][1]) - max(c["x0"], cols[i][0]))
                row[k] = (row[k] + " " + c["text"]).strip()
            rows.append(row)
        tables.append(rows)
    return tables


def page_tables(page, mode: str):
    found, boxes = [], []
    if mode in (AUTO, LINES):
        for t in page.find_tables(LINE_SETTINGS):
            rows = t.extract()
            if len(rows) >= 2 and max(len(r) for r in rows) >= 2:
                found.append(rows)
                boxes.append(t.bbox)
    if mode in (AUTO, SPACES):
        found.extend(borderless_tables(page, boxes))
    return found


def extract(pdf_path: str, pages_spec: str, mode: str):
    tables, scanned, total = [], 0, 0
    with pdfplumber.open(pdf_path) as pdf:
        total = len(pdf.pages)
        pages = parse_pages(pages_spec, total)
        limited = len(pages) > MAX_PAGES
        pages = pages[:MAX_PAGES]
        for n in pages:
            page = pdf.pages[n - 1]
            if not page.chars:
                scanned += 1
                continue
            for k, rows in enumerate(page_tables(page, mode), 1):
                rows = [r for r in rows if any(c not in (None, "") for c in r)]
                if len(rows) >= 2 and max(len(r) for r in rows) >= 2:
                    tables.append({"page": n, "index": k, "rows": rows})
    return tables, pages, total, limited, scanned


INK = "141414"
PAPER = "F3EEE4"
THIN = Side(style="thin", color="DDD5C6")


def has_header(rows) -> bool:
    """La première ligne est un en-tête si elle n'a que du texte (pas de nombre ni de date)."""
    first = [c for c in rows[0] if c not in (None, "")]
    return bool(first) and all(isinstance(parse_cell(c, True)[0], str) for c in first)


def write_sheet(ws, rows, header: bool, convert: bool, start_row: int = 1, title: str | None = None):
    header = header and has_header(rows)
    r0 = start_row
    if title:
        ws.cell(row=r0, column=1, value=title).font = Font(bold=True, size=12, color="5E17EB")
        r0 += 1
    widths: dict[int, int] = {}
    for i, row in enumerate(rows):
        for j, raw in enumerate(row, 1):
            is_head = header and i == 0
            value, fmt = parse_cell(raw, convert and not is_head)
            c = ws.cell(row=r0 + i, column=j, value=value)
            c.border = Border(top=THIN, bottom=THIN, left=THIN, right=THIN)
            c.alignment = Alignment(vertical="top", wrap_text=True)
            if fmt:
                c.number_format = fmt
                c.alignment = Alignment(horizontal="right", vertical="top")
            if is_head:
                c.font = Font(bold=True, color=PAPER)
                c.fill = PatternFill("solid", fgColor=INK)
                c.alignment = Alignment(vertical="center", wrap_text=True)
            text = "" if value is None else (value.strftime("%d/%m/%Y") if isinstance(value, datetime) else str(raw or ""))
            widths[j] = max(widths.get(j, 0), min(60, max(len(x) for x in text.split("\n")) if text else 0))
    for j, w in widths.items():
        col = get_column_letter(j)
        ws.column_dimensions[col].width = max(ws.column_dimensions[col].width or 0, w + 3, 9)
    return r0 + len(rows)


def build_workbook(tables, layout: str, header: bool, convert: bool, src_name: str) -> str:
    wb = Workbook()
    if layout == LAYOUTS[1]:
        ws = wb.active
        ws.title = "Tableaux"
        r = 1
        for t in tables:
            r = write_sheet(ws, t["rows"], header, convert, r, f"Page {t['page']} · tableau {t['index']}") + 2
    else:
        wb.remove(wb.active)
        for t in tables:
            ws = wb.create_sheet(f"P{t['page']}-T{t['index']}"[:31])
            write_sheet(ws, t["rows"], header, convert)
            if header and has_header(t["rows"]):
                ws.freeze_panes = "A2"
    info = wb.create_sheet("À propos")
    info["A1"] = "Converti avec AwiiDev · PDF vers Excel"
    info["A1"].font = Font(bold=True, size=13)
    info["A2"] = f"Source : {src_name}"
    info["A3"] = f"Date : {datetime.now():%d/%m/%Y %H:%M}"
    info["A4"] = "awiidev.site · WhatsApp +213 660 90 51 35"
    info.column_dimensions["A"].width = 60
    out = Path(tempfile.mkdtemp(prefix="awii-")) / f"{Path(src_name).stem}-tableaux.xlsx"
    wb.save(out)
    return str(out)


def preview_frame(rows, header: bool) -> pd.DataFrame:
    header = header and has_header(rows)
    rows = [[("" if c is None else re.sub(r"\s*\n\s*", " ", str(c))) for c in r] for r in rows[:30]]
    width = max(len(r) for r in rows)
    rows = [r + [""] * (width - len(r)) for r in rows]
    if header:
        cols = [c or f"Col {i + 1}" for i, c in enumerate(rows[0])]
        cols = [c if cols.count(c) == 1 else f"{c} ({i + 1})" for i, c in enumerate(cols)]
        return pd.DataFrame(rows[1:], columns=cols)
    return pd.DataFrame(rows, columns=[f"Col {i + 1}" for i in range(width)])


def run(pdf_file, pages_spec, mode, layout, header, convert):
    if not pdf_file:
        raise gr.Error("Ajoutez d'abord un PDF.")
    path = pdf_file if isinstance(pdf_file, str) else pdf_file.name
    try:
        tables, pages, total, limited, scanned = extract(path, pages_spec, mode)
    except ValueError:
        raise gr.Error("Pages invalides. Exemple : 1-3, 5")
    except Exception:
        raise gr.Error("Ce fichier ne s'ouvre pas comme un PDF (protégé ou abîmé ?).")

    notes = [f"**{len(tables)} tableau(x)** trouvé(s) sur {len(pages)} page(s) lue(s), le PDF en compte {total}."]
    if limited:
        notes.append(
            f"Seules les **{MAX_PAGES} premières pages** demandées sont converties. "
            "Indiquez les pages suivantes pour convertir la suite."
        )
    if scanned:
        notes.append(
            f"{scanned} page(s) sont des images (PDF scanné) : l'outil lit le texte des PDF, "
            "pas les images. Ces pages sont ignorées."
        )
    if not tables:
        notes.append("Aucun tableau trouvé sur ces pages. Essayez un autre type de tableaux.")
        return None, None, "\n\n".join(notes)
    xlsx = build_workbook(tables, layout, header, convert, Path(path).name)
    return xlsx, preview_frame(tables[0]["rows"], header), "\n\n".join(notes)


# ---------------------------------------------------------------- interface

with gr.Blocks(title="PDF vers Excel — AwiiDev") as demo:
    gr.HTML(kit.header("PDF vers Excel"), elem_classes="aw-html")
    gr.HTML(
        elem_classes="aw-html",
        value=kit.hero(
            "Outil gratuit",
            "Vos tableaux PDF, dans Excel.",
            "Factures, relevés, rapports : les tableaux passent dans un classeur Excel propre, "
            "colonnes en place, nombres et dates reconnus, prêts pour vos formules.",
            "جداول ملفات PDF في Excel: الفواتير والكشوف والتقارير، مع الأعمدة والأرقام والتواريخ في مكانها.",
            pill="free",
        ),
    )

    with gr.Row(equal_height=False):
        with gr.Column(scale=2, min_width=300, elem_classes="aw-panel"):
            gr.HTML(kit.step(1, "Votre PDF", "ملف PDF"), elem_classes="aw-html")
            pdf = gr.File(file_types=[".pdf"], label=i18n("pdf"))
            pages = gr.Textbox(label=i18n("pages"), placeholder="1-3, 5")
            gr.HTML(kit.step(2, "Réglages", "الإعدادات"), elem_classes="aw-html")
            mode = gr.Radio(MODES, value=AUTO, label=i18n("mode"))
            layout = gr.Radio(LAYOUTS, value=LAYOUTS[0], label=i18n("layout"))
            header = gr.Checkbox(value=True, label=i18n("header"))
            convert = gr.Checkbox(value=True, label=i18n("numbers"))
            gr.HTML(kit.step(3, "Conversion", "التحويل"), elem_classes="aw-html")
            go = gr.Button(i18n("run"), variant="primary", size="lg")
        with gr.Column(scale=3, elem_classes="aw-panel"):
            gr.HTML(kit.step("→", "Résultat", "النتيجة"), elem_classes="aw-html")
            report = gr.Markdown(label=i18n("report"))
            xlsx = gr.File(label=i18n("xlsx"), interactive=False)
            preview = gr.Dataframe(label=i18n("preview"), interactive=False, wrap=True, max_height=420, elem_classes="aw-df")

    gr.HTML(kit.free_notice(SOURCE_URL), elem_classes="aw-html")
    gr.HTML(
        elem_classes="aw-html",
        value=kit.footer(
            [
                ("pdfplumber", "MIT", "https://github.com/jsvine/pdfplumber"),
                ("pdfminer.six", "MIT", "https://github.com/pdfminer/pdfminer.six"),
                ("openpyxl", "MIT", "https://foss.heptapod.net/openpyxl/openpyxl"),
                ("pandas", "BSD-3", "https://github.com/pandas-dev/pandas"),
                ("Gradio", "Apache 2.0", "https://github.com/gradio-app/gradio"),
            ]
        ),
    )

    go.click(run, [pdf, pages, mode, layout, header, convert], [xlsx, preview, report], concurrency_limit=2)


if __name__ == "__main__":
    kit.launch(demo, skin="registre", i18n=i18n)
