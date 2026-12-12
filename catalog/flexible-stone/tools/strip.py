import sys, json, pymupdf as fitz
src, outdir = sys.argv[1], sys.argv[2]
doc = fitz.open(src)
spans = []
for i, page in enumerate(doc):
    d = page.get_text("dict")
    for b in d["blocks"]:
        for l in b.get("lines", []):
            for s in l["spans"]:
                if s["text"].strip():
                    spans.append(dict(page=i+1, text=s["text"], bbox=s["bbox"], size=s["size"], font=s["font"], color="%06X" % s["color"]))
                    page.add_redact_annot(fitz.Rect(s["bbox"]), fill=False)
    page.apply_redactions(images=fitz.PDF_REDACT_IMAGE_NONE, graphics=fitz.PDF_REDACT_LINE_ART_NONE, text=fitz.PDF_REDACT_TEXT_REMOVE)
    page.get_pixmap(dpi=144).save(f"{outdir}/p-{i+1:02d}.png")
json.dump(spans, open(f"{outdir}/spans.json", "w"), indent=1)
print(doc[0].rect, len(spans))
