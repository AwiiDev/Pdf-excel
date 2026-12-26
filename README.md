---
title: PDF vers Excel — AwiiDev
emoji: 📊
colorFrom: purple
colorTo: gray
sdk: gradio
sdk_version: 6.34.0
app_file: app.py
pinned: false
license: other
short_description: Les tableaux de vos PDF dans un classeur Excel propre.
---

# PDF vers Excel — AwiiDev

Cet outil met les tableaux de vos factures, relevés et rapports PDF dans un classeur Excel propre. Les colonnes restent en place, et les nombres et les dates sont reconnus, prêts pour vos formules.

![Conversion d'un PDF de factures](screenshots/01-conversion.webp)

| Le classeur obtenu | Version mobile (arabe, mode sombre) |
|---|---|
| ![Classeur Excel](screenshots/02-classeur.webp) | ![Mobile](screenshots/04-mobile.webp) |

## Ce que fait l'outil

- **Détection automatique** des tableaux, avec ou sans bordures. Par exemple, un relevé bancaire sans traits est lu à partir des espaces entre les colonnes.
- **Nombres au format algérien et français** : `1 234,56`, `-4 500,00 DA` et `19 %` deviennent de vrais nombres, avec le format DA ou %.
- **Dates `25/12/2026`** converties en dates Excel.
- **Codes gardés en texte** : `0012` et `REF-1040` ne sont pas transformés en nombres.
- **Classeur soigné** : une feuille par tableau (ou tout sur une seule feuille), en-tête mis en forme et figé, largeur des colonnes ajustée, et une feuille « À propos » avec la source.
- **Choix des pages** à convertir, par exemple `1-3, 5`.
- **Interface en français et en arabe**, selon la langue du navigateur.

## Outil 100 % gratuit — non revendable

Vous pouvez l'utiliser librement, à titre personnel ou professionnel.
Il est interdit de le revendre, ou de le proposer payant sous un autre nom.

## Lancer sur votre PC

```bash
python -m venv .venv
.venv\Scripts\activate        # Windows  (Linux/Mac : source .venv/bin/activate)
pip install -r requirements.txt
python app.py
```

Ouvrez ensuite http://127.0.0.1:7860. Tout se passe sur votre ordinateur : vos PDF ne sont envoyés nulle part.

L'outil lit le texte des PDF. Les PDF scannés (des pages qui ne sont que des images) ne sont pas lus. Les pages de ce type sont ignorées, et l'outil le signale.

## Licences

Construit sur pdfplumber, pdfminer.six et openpyxl (MIT), pandas et pypdfium2 (BSD-3) et Gradio (Apache 2.0). Le détail est dans le dossier [LICENSES](LICENSES/README.md). La couche AwiiDev suit [LICENSE.md](LICENSE.md) : usage gratuit, revente interdite.

Les données des captures sont fictives.

## Contact

[awiidev.site](https://awiidev.site) · [Facebook](https://facebook.com/awiidev) · [GitHub](https://github.com/AwiiDev) · WhatsApp +213 660 90 51 35
