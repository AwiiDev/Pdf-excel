"""Kit commun AwiiDev pour les outils Gradio : thème, en-tête, pied de page, mentions.

Chaque outil importe ce module. Pour un déploiement (Hugging Face Spaces),
copier ce fichier à côté de app.py (voir pack.py).
"""
from __future__ import annotations

import html

import gradio as gr

VIOLET = "#5E17EB"
PAPER = "#F3EEE4"
INK = "#141414"
NIGHT = "#121110"

SITE = "https://awiidev.site"
FACEBOOK = "https://facebook.com/awiidev"
GITHUB = "https://github.com/AwiiDev"
WHATSAPP = "https://wa.me/213660905135"

LOGO_SVG = (
    '<svg class="aw-logo" viewBox="99 146 316 220" aria-hidden="true">'
    '<g transform="translate(54.79,37.50)" fill="currentColor">'
    '<path d="M220.48,111.00L262.14,111.00L95.08,326.00L44.42,326.00L205.96,118.11Q211.48,111.00 220.48,111.00Z"/>'
    '<path d="M271.00,111.00L311.00,111.00L311.00,326.00L271.00,326.00L218.64,289.20A20.00 20.00 0 0 1 241.64,256.47L271.00,277.11L271.00,176.19L160.12,318.89Q154.60,326.00 145.60,326.00L103.94,326.00Z"/>'
    '<path d="M318.0,111.0H347.0A11 11 0 0 1 358.0,122.0V315.0A11 11 0 0 1 347.0,326.0H318.0Z"/>'
    "</g></svg>"
)

HEAD = (
    '<link rel="preconnect" href="https://fonts.googleapis.com">'
    '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
    '<link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,400..800'
    '&family=IBM+Plex+Sans+Arabic:wght@400;600&display=swap" rel="stylesheet">'
)


def theme() -> gr.themes.Base:
    violet = gr.themes.Color(
        c50="#F3EEFE", c100="#E6DCFD", c200="#CDB9FB", c300="#AE8DF7", c400="#8A57F1",
        c500=VIOLET, c600="#4F12C9", c700="#410FA6", c800="#330C82", c900="#26095F", c950="#1A0642",
    )
    font = [gr.themes.GoogleFont("Bricolage Grotesque"), "IBM Plex Sans Arabic", "system-ui", "sans-serif"]
    return gr.themes.Base(
        primary_hue=violet,
        secondary_hue=gr.themes.colors.stone,
        neutral_hue=gr.themes.colors.stone,
        font=font,
        font_mono=font,
        radius_size=gr.themes.sizes.radius_md,
        spacing_size=gr.themes.sizes.spacing_lg,
        text_size=gr.themes.sizes.text_md,
    ).set(
        body_background_fill=PAPER,
        body_background_fill_dark=NIGHT,
        body_text_color=INK,
        body_text_color_dark=PAPER,
        background_fill_primary="#FBF8F2",
        background_fill_primary_dark="#1A1917",
        background_fill_secondary=PAPER,
        background_fill_secondary_dark=NIGHT,
        block_background_fill="#FBF8F2",
        block_background_fill_dark="#1A1917",
        block_border_color="#DDD5C6",
        block_border_color_dark="#2E2C28",
        block_shadow="none",
        block_label_background_fill="transparent",
        block_label_text_color="#5C574F",
        block_title_text_weight="600",
        input_background_fill="#FFFFFF",
        input_background_fill_dark="#121110",
        input_border_color="#DDD5C6",
        input_border_color_dark="#2E2C28",
        input_shadow="none",
        input_shadow_focus="none",
        input_border_color_focus=INK,
        input_border_color_focus_dark=PAPER,
        button_primary_background_fill=INK,
        button_primary_background_fill_hover="#000000",
        button_primary_background_fill_dark=PAPER,
        button_primary_background_fill_hover_dark="#FFFFFF",
        button_primary_text_color=PAPER,
        button_primary_text_color_dark=INK,
        button_primary_border_color=INK,
        button_primary_border_color_dark=PAPER,
        button_secondary_background_fill="transparent",
        button_secondary_background_fill_hover=INK,
        button_secondary_text_color=INK,
        button_secondary_text_color_hover=PAPER,
        button_secondary_border_color=INK,
        button_secondary_background_fill_dark="transparent",
        button_secondary_background_fill_hover_dark=PAPER,
        button_secondary_text_color_dark=PAPER,
        button_secondary_text_color_hover_dark=INK,
        button_secondary_border_color_dark=PAPER,
        button_large_radius="999px",
        button_medium_radius="999px",
        button_small_radius="999px",
        button_large_text_weight="600",
        button_medium_text_weight="600",
        slider_color=VIOLET,
        checkbox_background_color_selected=VIOLET,
        checkbox_border_color_selected=VIOLET,
        color_accent_soft="#E6DCFD",
        color_accent_soft_dark="#26095F",
    )


CSS = """
.gradio-container { width: 100% !important; max-width: min(1180px, 100vw) !important; margin: 0 auto !important; padding: 0 28px !important; box-sizing: border-box; }
.gradio-container .column, .gradio-container .row > * { min-width: 0; }
.aw-df { min-width: 0; max-width: 100%; overflow-x: auto; }
footer { display: none !important; }
.aw-html, .aw-html > .html-container, .aw-html .prose { padding: 0 !important; }
html[dir="rtl"] .gradio-container, .aw-ar { font-family: "IBM Plex Sans Arabic", "Bricolage Grotesque", sans-serif; }

.aw-head { display: flex; align-items: center; justify-content: space-between; gap: 24px;
  padding: 26px 0 22px; border-bottom: 1px solid #DDD5C6; }
.dark .aw-head { border-color: #2E2C28; }
.aw-brand { display: flex; align-items: center; gap: 12px; color: inherit !important; text-decoration: none !important; }
.aw-logo { width: 38px; height: auto; color: #5E17EB; }
.aw-brand b { font-size: 19px; font-weight: 700; letter-spacing: -0.01em; }
.aw-nav { display: flex; gap: 18px; font-size: 15px; }
.aw-nav a { color: inherit !important; text-decoration: none !important; opacity: .72; }
.aw-nav a:hover { opacity: 1; text-decoration: underline !important; text-underline-offset: 4px; }

.aw-hero { padding: 46px 0 26px; }
.aw-kicker { display: inline-flex; align-items: center; gap: 10px; font-size: 13px; font-weight: 600;
  letter-spacing: .08em; text-transform: uppercase; margin: 0 0 16px; }
.aw-kicker i { width: 28px; height: 2px; background: #5E17EB; display: inline-block; }
.aw-hero h1 { font-size: clamp(38px, 5.4vw, 68px); line-height: 1.0; letter-spacing: -0.035em;
  font-weight: 750; margin: 0 0 16px; max-width: 14ch; }
.aw-hero p { font-size: 18px; line-height: 1.55; max-width: 58ch; margin: 0; opacity: .8; }
.aw-hero .aw-ar { margin-top: 10px; font-size: 17px; }

.aw-pill { display: inline-block; padding: 5px 12px; border-radius: 999px; font-size: 13px; font-weight: 600;
  border: 1.5px solid currentColor; }
.aw-pill--free { color: #1F6B3A; }
.dark .aw-pill--free { color: #8FD3A6; }
.aw-pill--pro { color: #5E17EB; }
.dark .aw-pill--pro { color: #B9A6FF; }

.aw-notice { margin: 8px 0 4px; padding: 16px 20px; border-inline-start: 3px solid #5E17EB;
  background: #FBF8F2; font-size: 15px; line-height: 1.55; }
.dark .aw-notice { background: #1A1917; }
.aw-notice b { display: block; margin-bottom: 2px; }

.aw-foot { margin-top: 48px; padding: 26px 0 34px; border-top: 1px solid #DDD5C6; display: grid;
  grid-template-columns: 1.4fr 1fr; gap: 28px; font-size: 14px; line-height: 1.6; }
.dark .aw-foot { border-color: #2E2C28; }
.aw-foot a { color: inherit !important; }
.aw-foot h4 { margin: 0 0 6px; font-size: 13px; letter-spacing: .08em; text-transform: uppercase; }
.aw-foot p { margin: 0; opacity: .75; }

@media (max-width: 720px) {
  .gradio-container { padding: 0 16px !important; }
  .aw-nav { display: none; }
  .aw-foot { grid-template-columns: 1fr; }
}
"""


def header() -> str:
    return (
        '<header class="aw-head">'
        f'<a class="aw-brand" href="{SITE}" target="_blank" rel="noopener">{LOGO_SVG}<b>AwiiDev</b></a>'
        '<nav class="aw-nav">'
        f'<a href="{SITE}/#work" target="_blank" rel="noopener">Réalisations</a>'
        f'<a href="{SITE}/#outils" target="_blank" rel="noopener">Outils</a>'
        f'<a href="{WHATSAPP}" target="_blank" rel="noopener">WhatsApp</a>'
        "</nav></header>"
    )


def hero(kicker: str, title: str, text: str, text_ar: str = "", pill: str = "free") -> str:
    label = {"free": "100 % gratuit", "pro": "Version complète sur devis", "full": "Version complète"}.get(pill, "")
    pill = "free" if pill == "free" else "pro"
    ar = f'<p class="aw-ar" dir="rtl" lang="ar">{html.escape(text_ar)}</p>' if text_ar else ""
    return (
        '<section class="aw-hero">'
        f'<p class="aw-kicker"><i></i>{html.escape(kicker)}</p>'
        f"<h1>{html.escape(title)}</h1>"
        f"<p>{html.escape(text)}</p>{ar}"
        f'<p style="margin-top:18px"><span class="aw-pill aw-pill--{pill}">{label}</span></p>'
        "</section>"
    )


def free_notice(source_url: str) -> str:
    return (
        '<div class="aw-notice">'
        "<b>Outil 100 % gratuit — il ne peut pas être revendu.</b>"
        "Utilisation libre pour vos photos, personnelles ou professionnelles. "
        "Revendre cet outil, ou le proposer payant sous un autre nom, est interdit. "
        f'<a href="{html.escape(source_url)}" target="_blank" rel="noopener">Code et licences</a>.'
        '<div class="aw-ar" dir="rtl" lang="ar" style="margin-top:6px">'
        "أداة مجانية 100٪ — يُمنع بيعها أو إعادة بيعها تحت اسم آخر."
        "</div></div>"
    )


def pro_notice(limit_text: str) -> str:
    return (
        '<div class="aw-notice">'
        "<b>Démo limitée.</b>"
        f"{html.escape(limit_text)} "
        f'Pour la version complète, installée chez vous : <a href="{WHATSAPP}" target="_blank" rel="noopener">'
        "écrivez-nous sur WhatsApp</a>."
        "</div>"
    )


def footer(credits: list[tuple[str, str, str]]) -> str:
    """credits : liste de (nom, licence, url) des projets open source utilisés."""
    items = "; ".join(
        f'<a href="{html.escape(u)}" target="_blank" rel="noopener">{html.escape(n)}</a> ({html.escape(l)})'
        for n, l, u in credits
    )
    return (
        '<div class="aw-foot" role="contentinfo">'
        "<div><h4>AwiiDev</h4>"
        "<p>Logiciels et outils sur mesure — 3, rue du Djurdjura, Ben Aknoun, Alger.<br>"
        f'<a href="{SITE}" target="_blank" rel="noopener">awiidev.site</a> · '
        f'<a href="{FACEBOOK}" target="_blank" rel="noopener">Facebook</a> · '
        f'<a href="{GITHUB}" target="_blank" rel="noopener">GitHub</a> · '
        f'<a href="{WHATSAPP}" target="_blank" rel="noopener">WhatsApp +213 660 90 51 35</a></p></div>'
        f"<div><h4>Licences</h4><p>Construit avec des projets open source : {items}. "
        "Leurs licences sont livrées avec l'outil (dossier LICENSES).</p></div>"
        "</div>"
    )


def launch(demo: gr.Blocks, **kwargs) -> None:
    kwargs.setdefault("footer_links", [])
    demo.launch(theme=theme(), css=CSS, head=HEAD, **kwargs)
