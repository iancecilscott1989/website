#!/usr/bin/env python3
"""Build Ian Cecil Scott's CVs from cv/data.yaml (EB Garamond family).

    python3 cv/make_cv.py [outdir]

writes three PDFs:
    Ian-Cecil-Scott-CV.pdf           complete CV, every work and credit
    Ian-Cecil-Scott-CV-academic.pdf  3 pages, universities and research funding
    Ian-Cecil-Scott-CV-media.pdf     2 pages, producers, agencies and directors

Layout: one column, real text (no tables, no text boxes), standard section
titles in capitals, so that application portals and AI screeners read it in
the right order. The only two-column block is the list of TV spots in the
complete CV.

Needs PyYAML and XeLaTeX. Fonts in cv/fonts (EB Garamond, SIL OFL).
The e-mail is read from CV_EMAIL, then cv/.email (git-ignored), then the
previous complete PDF.
"""
import os, re, shutil, subprocess, sys, tempfile

import yaml

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
NAMES = {"full": "Ian-Cecil-Scott-CV.pdf", "academic": "Ian-Cecil-Scott-CV-academic.pdf", "media": "Ian-Cecil-Scott-CV-media.pdf"}

def find_email():
    e = os.environ.get("CV_EMAIL", "").strip()
    if e:
        return e
    p = os.path.join(HERE, ".email")
    if os.path.exists(p) and open(p).read().strip():
        return open(p).read().strip()
    try:
        import pymupdf
        txt = pymupdf.open(os.path.join(ROOT, "files", NAMES["full"]))[0].get_text()
        m = re.search(r"[\w.+-]+@[\w-]+\.[\w.]+", txt)
        return m.group(0) if m else ""
    except Exception:
        return ""

# ------------------------------------------------------------------ text
_ESC = {"\\": r"\textbackslash{}", "&": r"\&", "%": r"\%", "$": r"\$", "#": r"\#", "_": r"\_",
        "{": r"\{", "}": r"\}", "~": r"\textasciitilde{}", "^": r"\textasciicircum{}"}

def esc(s):
    return "".join(_ESC.get(c, c) for c in str(s))

def href(u, text):
    return r"\href{%s}{%s}" % (u.replace("#", r"\#").replace("%", r"\%"), text)

def md(s):
    """**bold**, *italic*, ***bold italic***, [text](url)"""
    s = " ".join(str(s or "").split())
    links = []
    def keep(m):
        links.append((m.group(1), m.group(2))); return "\x00%d\x00" % (len(links) - 1)
    s = re.sub(r"\[([^\]]+)\]\((https?://[^)\s]+)\)", keep, s)
    s = esc(s)
    s = re.sub(r"\*\*\*(.+?)\*\*\*", r"\\textbf{\\textit{\1}}", s)
    s = re.sub(r"\*\*(.+?)\*\*", r"\\textbf{\1}", s)
    s = re.sub(r"\*(.+?)\*", r"\\textit{\1}", s)
    s = re.sub("\x00(\\d+)\x00", lambda m: href(links[int(m.group(1))][1], md(links[int(m.group(1))][0])), s)
    return s

# ------------------------------------------------------------------ pieces
def item(date, body):
    return r"\cvitem{%s}{%s}" % (esc(date or ""), body)

def detail(text):
    return r"\detail{%s}" % md(text) if text else ""

def header(p, email, doc):
    role = p["media_role"] if doc == "media" else p["role"]
    bits = [esc(p["location"])]
    if email:
        bits.append(href("mailto:" + email, esc(email)))
    bits.append(href(p["website_url"], esc(p["website"])))
    if doc == "media":
        bits.append(href(p["linkedin"], "LinkedIn"))
    else:
        bits.append("ORCID " + href("https://orcid.org/" + p["orcid"], esc(p["orcid"])))
    out = [r"{\fontsize{22}{26}\selectfont %s}\par\vspace{3pt}" % esc(p["name"]),
           r"{\large %s}\par\vspace{6pt}" % esc(role),
           r"{\small\color{meta}%s}\par\vspace{14pt}" % r" \enspace\textperiodcentered\enspace ".join(bits)]
    if doc == "media":
        out.append(md(p["media_profile"]) + r"\par")
    else:
        out.append(md(p["profile"]) + r"\par\vspace{6pt}")
        out.append(r"{\small\color{meta}\textit{Research interests:} %s}\par" % md(p["interests"]))
    return "\n".join(out)

def wanted(x, doc, default):
    return doc in x.get("in", default)

def body_for(it, doc):
    """Full CV: the long text. Short CVs: the short text, or nothing."""
    if doc == "full":
        return it.get("detail") or it.get("short")
    if "short" in it:
        return it["short"]
    return None if "text" in it else it.get("detail")

def entries(items, doc, default):
    out = []
    for it in items:
        if not wanted(it, doc, default):
            continue
        b = body_for(it, doc)
        if "title" in it:
            head = r"\textbf{%s}" % md(it["title"])
            if it.get("where"):
                head += r"\where{%s}" % esc(it["where"])
        else:
            head = md(it["text"])
        extra = ""
        if doc == "full" and it.get("lines"):
            extra = "".join(r"\\{\small %s}" % md(l) for l in it["lines"])
        out.append(item(it.get("date"), head + detail(b) + extra))
    return out

def inline(items, doc, default):
    out = []
    for it in items:
        if not wanted(it, doc, default):
            continue
        head = r"\textbf{%s}" % esc(it["title"])
        if doc == "full":
            if it.get("link"):
                head += r" \enspace{\small %s}" % href(it["link"], "link")
            out.append(item(it["date"], head + detail(it["detail"])))
        else:
            out.append(item(it["date"], head + r" \enspace " + md(it["short"])))
    return out

def work_line(w):
    head = r"\textit{\textbf{%s}}" % esc(w["title"])
    spec = " \\textperiodcentered\\ ".join(esc(x) for x in (w.get("instr"), w.get("dur")) if x)
    return head + (r" \enspace " + spec if spec else "")

def works(sec, doc):
    default = sec.get("in", ["full"])
    out = []
    for w in sorted(sec["items"], key=lambda w: w["date"], reverse=True):  # newest first
        if doc == "full":
            out.append(item(w["date"], work_line(w) + detail(w["detail"])))
        elif doc in w.get("in", ["full"]):
            out.append(item(w["date"], work_line(w) + detail(w.get("short"))))
    after = sec.get("after", {}).get(doc)
    if after:
        out.append(item(after["date"], md(after["text"])))
    return out

def media_section(sec, doc):
    lead = sec["lead"]
    out = [item(lead["date"], r"\textbf{%s}\where{%s}" % (esc(lead["title"]), esc(lead["where"]))
                + detail(lead["short"] if doc != "full" else lead["detail"]))]
    if doc == "academic":
        out += [item(x["date"], md(x["text"])) for x in sec["academic_items"]]
        return out
    for g in sec["groups"]:
        out.append(r"\cvsub{%s}" % esc(g["heading"]))
        if "spots" in g:
            lines = [r"\textit{%s} — %s {\color{meta}(%s)}\par" % (esc(s["title"]), esc(s["brand"]), esc(s["lang"]).replace(" - ", "/"))
                     for s in g["spots"]]
            out.append(r"{\small\begin{multicols}{2}\raggedright" + "\n".join(lines) + r"\end{multicols}}")
            continue
        for it in g["items"]:
            if "title" in it:
                out.append(item(it["date"], r"\textit{\textbf{%s}}" % esc(it["title"]) + detail(it.get("detail"))))
            else:
                out.append(item(it["date"], md(it["text"])))
    return out

def skills(rows):
    return [item(k, md(v)) for k, v in rows]

def section(title):
    return r"\cvsection{%s}" % esc(title)

# ------------------------------------------------------------------ documents
def build_doc(data, doc, email):
    body = [header(data["person"], email, doc)]
    secs = {s["title"]: s for s in data["sections"]}
    if doc == "media":
        m = data["media"]
        body.append(section("Selected credits"))
        body += [item(x["date"], md(x["text"])) for x in m["credits"]]
        body.append(section("TV spots and formats"))
        body += [item("2013 – 2023", md(m["spots"])), item("2015 – 2019", md(m["formats"]))]
        body.append(section("Concert and theatre"))
        body.append(item("2018 – 2024", md(m["concert"])))
        body.append(section("Records and podcast"))
        body += [item("2010 – 2017", md(m["records"])), item("2021 –", md(m["podcast"]))]
        body.append(section("Tools and languages"))
        body += [item(k, md(v)) for k, v in m["tools"]]
        body.append(section("Education"))
        body += [item(d, md(t)) for d, t in m["education"]]
        return "\n".join(body)
    for s in data["sections"]:
        default = s.get("in", ["full"])
        if doc not in default:
            continue
        body.append(section(s.get("titles", {}).get(doc, s["title"])))
        k = s["kind"]
        if k == "entries" and "groups" in s:
            for g in s["groups"]:
                body.append(r"\cvsub{%s}" % esc(g["heading"]))
                body += entries(g["items"], doc, default)
        elif k == "entries":
            body += entries(s["items"], doc, default)
        elif k == "inline":
            body += inline(s["items"], doc, default)
        elif k == "works":
            body += works(s, doc)
        elif k == "media":
            body += media_section(s, doc)
        elif k == "skills":
            body += skills(s["items"])
    note = "Complete list of works and credits" if doc == "academic" else "Scores, recordings and videos"
    body.append(r"\vspace{10pt}{\small\color{meta}%s: %s\hfill December 2026}\par"
                % (note, href(data["person"]["website_url"], esc(data["person"]["website"]))))
    return "\n".join(body)

PREAMBLE = r"""
\documentclass[11pt,a4paper]{article}
\usepackage[a4paper,left=22mm,right=22mm,top=20mm,bottom=22mm,footskip=10mm]{geometry}
\usepackage{fontspec}
\setmainfont{EBGaramond}[Path=fonts/,Extension=.ttf,UprightFont=*-Regular,BoldFont=*-Medium,ItalicFont=*-Italic,BoldItalicFont=*-MediumItalic,Numbers={Lining,Proportional},Ligatures=TeX]
\newfontfamily\tabnum{EBGaramond}[Path=fonts/,Extension=.ttf,UprightFont=*-Regular,Numbers={Lining,Monospaced}]
\usepackage{xcolor,multicol}
\definecolor{meta}{HTML}{5A5A5A}
\definecolor{rule}{HTML}{9A9A9A}
\usepackage{fancyhdr,lastpage}
\usepackage[hidelinks,pdftitle={@TITLE@},pdfauthor={Ian Cecil Scott}]{hyperref}
\pagestyle{fancy}\fancyhf{}
\renewcommand{\headrulewidth}{0pt}
\fancyfoot[L]{\small\color{meta}Ian Cecil Scott \textperiodcentered\ @FOOT@}
\fancyfoot[R]{\small\color{meta}\thepage\ / \pageref{LastPage}}
\setlength{\parindent}{0pt}\setlength{\parskip}{0pt}
\setlength{\columnsep}{8mm}
\raggedbottom
\clubpenalty=10000 \widowpenalty=10000
\newlength{\datew}\setlength{\datew}{26mm}
\newcommand{\needspace}[1]{\par\penalty0\ifdim\dimexpr\pagegoal-\pagetotal\relax<#1\relax\newpage\fi}
\newcommand{\cvsection}[1]{\needspace{90pt}\vspace{11pt}{\small\bfseries\MakeUppercase{#1}\par}\vspace{2pt}{\color{rule}\hrule height .4pt}\vspace{8pt}\nopagebreak}
\newcommand{\cvsub}[1]{\needspace{60pt}\vspace{4pt}{\itshape #1\par}\vspace{4pt}\nopagebreak}
\newcommand{\cvitem}[2]{\par\noindent\makebox[\datew][l]{\color{meta}\tabnum #1}\parbox[t]{\dimexpr\linewidth-\datew\relax}{\raggedright #2}\par\vspace{5pt}}
\newcommand{\where}[1]{\hfill{\itshape #1}}
\newcommand{\detail}[1]{\\{\small\color{meta}#1}}
"""

TITLES = {"full": ("Ian Cecil Scott -- Curriculum Vitae (complete)", "Curriculum Vitae"),
          "academic": ("Ian Cecil Scott -- Curriculum Vitae (academic)", "Curriculum Vitae"),
          "media": ("Ian Cecil Scott -- CV (film, TV and media)", "CV, film, TV and media")}

def compile_doc(tex, out_pdf):
    with tempfile.TemporaryDirectory() as tmp:
        shutil.copytree(os.path.join(HERE, "fonts"), os.path.join(tmp, "fonts"))
        open(os.path.join(tmp, "cv.tex"), "w", encoding="utf-8").write(tex)
        for _ in range(2):
            r = subprocess.run(["xelatex", "-interaction=nonstopmode", "-halt-on-error", "cv.tex"],
                               cwd=tmp, capture_output=True, text=True)
            if r.returncode:
                print(r.stdout[-3000:]); sys.exit("xelatex failed")
        log = open(os.path.join(tmp, "cv.log"), errors="replace").read()
        for l in log.splitlines():
            if "Missing character" in l:
                print("note:", l)
        shutil.copy(os.path.join(tmp, "cv.pdf"), out_pdf)

def main():
    outdir = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, "files")
    os.makedirs(outdir, exist_ok=True)
    data = yaml.safe_load(open(os.path.join(HERE, "data.yaml"), encoding="utf-8"))
    email = find_email()
    if not email:
        print("warning: no e-mail found; set CV_EMAIL", file=sys.stderr)
    for doc in ("full", "academic", "media"):
        title, foot = TITLES[doc]
        pre = PREAMBLE.replace("@TITLE@", title).replace("@FOOT@", foot)
        if doc == "full":  # long first items: ask for more room before a section title
            pre = pre.replace(r"\cvsection}[1]{\needspace{90pt}", r"\cvsection}[1]{\needspace{170pt}")
        if doc == "media":  # one page: slightly tighter margins
            pre = pre.replace("top=20mm,bottom=22mm", "top=15mm,bottom=19mm").replace(
                r"\cvsection}[1]{\needspace{90pt}\vspace{11pt}", r"\cvsection}[1]{\needspace{50pt}\vspace{8pt}")
        tex = pre + "\\begin{document}\n\\raggedright\n" + build_doc(data, doc, email) + "\n\\end{document}\n"
        out = os.path.join(outdir, NAMES[doc])
        compile_doc(tex, out)
        print("wrote", out)

if __name__ == "__main__":
    main()
