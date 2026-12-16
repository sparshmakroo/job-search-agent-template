"""Build a one-page CV (DOCX + PDF) from a private profile.json.

Usage: python tools/build_cv.py data/profile.json "Role Name"
Output goes to data/cvs/<Role Name>/Name_Role.docx and .pdf
"""
import json, os, subprocess, sys
from docx import Document
from docx.shared import Pt, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH


def para(doc, text, size=10.5, bold=False, align=None, space_after=2):
    p = doc.add_paragraph()
    r = p.add_run(text)
    r.font.name = "Calibri"
    r.font.size = Pt(size)
    r.bold = bold
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.space_before = Pt(0)
    if align:
        p.alignment = align
    return p


def heading(doc, text):
    para(doc, text.upper(), size=10.5, bold=True, space_after=2)


def main():
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    profile = json.load(open(sys.argv[1], encoding="utf-8"))
    role = sys.argv[2]
    doc = Document()
    sec = doc.sections[0]
    sec.top_margin = sec.bottom_margin = Cm(1.2)
    sec.left_margin = sec.right_margin = Cm(1.5)
    center = WD_ALIGN_PARAGRAPH.CENTER
    para(doc, profile["name"].upper(), 16, True, center)
    para(doc, profile["headline"], 10.5, False, center)
    para(doc, profile["contact"], 9.5, False, center, 6)
    heading(doc, "Summary")
    para(doc, profile["summary"], space_after=6)
    heading(doc, "Core skills")
    para(doc, " · ".join(profile["skills"]), space_after=6)
    heading(doc, "Work experience")
    for job in profile["experience"]:
        para(doc, f'{job["company"]} | {job["title"]}   {job["dates"]}', bold=True)
        for b in job["bullets"]:
            p = para(doc, "• " + b)
            p.paragraph_format.left_indent = Cm(0.4)
    heading(doc, "Education")
    for e in profile["education"]:
        para(doc, e)
    safe = "".join(c for c in role if c.isalnum() or c in " -_").strip()
    out = os.path.join("data", "cvs", safe)
    os.makedirs(out, exist_ok=True)
    base = os.path.join(out, f'{profile["name"].replace(" ", "_")}_{safe}')
    doc.save(base + ".docx")
    subprocess.run(["soffice", "--headless", "--convert-to", "pdf", "--outdir", out, base + ".docx"],
                   check=False, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    print("Wrote", base + ".docx", "and .pdf (check it is one page)")


if __name__ == "__main__":
    main()
