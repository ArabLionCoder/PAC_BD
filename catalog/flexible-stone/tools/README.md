# Rebuild tools

Run in order, with PyMuPDF, Pillow and python-pptx installed:

1. `python strip.py "TANASUQ CATALOG.pdf" notext`: removes the live text from the supplier PDF and renders each page at 144 dpi.
2. `python prep.py notext build`: paints out the supplier logo on page 1 and makes the white and green logo files. It needs `logo_1_3.png`, the white PLASTBAU logo taken from PAC-CAT-001.
3. `python build.py build PAC_Travertine_Flexible_Stone_Catalogue_R0.pptx`: builds the deck.
