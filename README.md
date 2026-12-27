---
title: PDF to Excel — AwiiDev
emoji: 📊
colorFrom: purple
colorTo: gray
sdk: gradio
sdk_version: 6.34.0
app_file: app.py
pinned: false
license: other
short_description: The tables in your PDFs, in a clean Excel workbook.
---

# PDF to Excel — AwiiDev

This tool puts the tables from your PDF invoices, statements and reports into a clean Excel workbook. Columns stay in place, and numbers and dates are recognised, ready for your formulas.

![Converting a PDF of invoices](screenshots/01-conversion.webp)

| The resulting workbook | Mobile (Arabic, dark mode) |
|---|---|
| ![Excel workbook](screenshots/02-classeur.webp) | ![Mobile](screenshots/04-mobile.webp) |

## What it does

- **Automatic table detection**, with or without borders. For example, a bank statement without lines is read from the spacing between columns.
- **Algerian and French number formats**: `1 234,56`, `-4 500,00 DA` and `19 %` become real numbers, formatted as DA or %.
- **Dates like `25/12/2026`** are converted to Excel dates.
- **Codes kept as text**: `0012` and `REF-1040` are not turned into numbers.
- **A tidy workbook**: one sheet per table (or everything on one sheet), a styled and frozen header row, fitted column widths, and an "About" sheet with the source.
- **Page selection**, for example `1-3, 5`.
- **Interface in French and Arabic**, following your browser language.

## 100% free, not for resale

You can use it freely, for personal or professional purposes.
You may not resell it, or offer it as a paid product under another name.

## Run it on your computer

```bash
python -m venv .venv
.venv\Scripts\activate        # Windows  (Linux/macOS: source .venv/bin/activate)
pip install -r requirements.txt
python app.py
```

Then open http://127.0.0.1:7860. Everything runs on your computer: your PDFs are not sent anywhere.

The tool reads the text layer of PDFs. Scanned PDFs (pages that are only images) cannot be read: those pages are skipped and the tool tells you so.
For scans, use [Scan to Text (OCR)](https://github.com/AwiiDev/Ocr).

## Licences

Built on pdfplumber, pdfminer.six and openpyxl (MIT), pandas and pypdfium2 (BSD-3) and Gradio (Apache 2.0). Details are in the [LICENSES](LICENSES/README.md) folder. The AwiiDev layer follows [LICENSE.md](LICENSE.md): free to use, resale forbidden.

The data in the screenshots is fictitious.

## Contact

[awiidev.site](https://awiidev.site) · [Facebook](https://facebook.com/awiidev) · [GitHub](https://github.com/AwiiDev) · WhatsApp +213 660 90 51 35
