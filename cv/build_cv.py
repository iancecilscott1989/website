#!/usr/bin/env python3
"""Build Ian Cecil Scott's CV as a PDF from cv/cv.yaml.

    python3 cv/build_cv.py   -> files/Ian-Cecil-Scott-CV.pdf        (complete)
                             -> files/Ian-Cecil-Scott-CV-short.pdf  (short, same data)

The layout reproduces the original LaTeX CV (Cormorant Garamond, dates in the
left margin, small-caps section titles with a rule, running head and page
numbers). LaTeX is only used behind the scenes: the content lives in cv.yaml.

Needs: python3 + PyYAML, and XeLaTeX (TeX Live with fontspec, fancyhdr,
enumitem, needspace, hyperref, xcolor). The fonts are in cv/fonts.

The e-mail address is not stored in the repository. It is taken, in order, from
  1. the CV_EMAIL environment variable,
  2. the git-ignored file cv/.email,
  3. the previous PDF (files/Ian-Cecil-Scott-CV.pdf), if PyMuPDF is installed.
"""
import os, re, shutil, subprocess, sys, tempfile

import yaml

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "files", "Ian-Cecil-Scott-CV.pdf")
OUT_SHORT = os.path.join(ROOT, "files", "Ian-Cecil-Scott-CV-short.pdf")

SHORT = False   # True while building the short CV
SITE = ""       # person.site in cv.yaml, replaces {site}

def pick(d, key, default=None):
    """The short_<key> value in the short CV when there is one, else <key>."""
    if SHORT and isinstance(d, dict) and "short_" + key in d:
        return d["short_" + key]
    return d.get(key, default) if isinstance(d, dict) else default

def wanted(d, default=True):
    """In the short CV: short: false drops an item, short: true keeps it."""
    if not SHORT:
        return True
    return d.get("short", default) if isinstance(d, dict) else default

# ------------------------------------------------------------------ e-mail
def find_email():
    e = os.environ.get("CV_EMAIL", "").strip()
    if e:
        return e
    p = os.path.join(HERE, ".email")
    if os.path.exists(p):
        e = open(p, encoding="utf-8").read().strip()
        if e:
            return e
    try:
        import pymupdf
        if os.path.exists(OUT):
            txt = pymupdf.open(OUT)[0].get_text()
            m = re.search(r"[\w.+-]+@[\w-]+\.[\w.]+", txt)
            if m:
                return m.group(0)
    except Exception:
        pass
    return ""

# ------------------------------------------------------------------ text -> LaTeX
_ESC = {"\\": r"\textbackslash{}", "&": r"\&", "%": r"\%", "$": r"\$", "#": r"\#",
        "_": r"\_", "{": r"\{", "}": r"\}", "~": r"\textasciitilde{}", "^": r"\textasciicircum{}"}

def esc(s):
    return "".join(_ESC.get(c, c) for c in str(s))

def url(u):
    return u.replace("\\", "/").replace("#", r"\#").replace("%", r"\%")

def link(u, text):
    return r"\href{%s}{\textcolor{cvblue}{%s}}" % (url(u), text)

def md(s):
    """Inline markup: ***bold italic***, **bold**, *italic*, [text](url)."""
    s = " ".join(str(s).replace("{site}", SITE).split())
    links = []
    def keep(m):
        links.append((m.group(1), m.group(2)))
        return "\x00%d\x00" % (len(links) - 1)
    s = re.sub(r"\[([^\]]+)\]\((https?://[^)\s]+)\)", keep, s)
    s = esc(s)
    s = re.sub(r"\*\*\*(.+?)\*\*\*", r"\\textbf{\\textit{\1}}", s)
    s = re.sub(r"\*\*(.+?)\*\*", r"\\textbf{\1}", s)
    s = re.sub(r"\*(.+?)\*", r"\\textit{\1}", s)
    s = re.sub("\x00(\\d+)\x00", lambda m: link(links[int(m.group(1))][1], md(links[int(m.group(1))][0])), s)
    return s

# ------------------------------------------------------------------ pieces
ICONS = {  # Font Awesome 5: (family command, code point)
    "home": (r"\faSolid", "F015"), "email": (r"\faRegular", "F0E0"),
    "linkedin": (r"\faBrands", "F0E1"), "scholar": (r"\faSolid", "F19D"),
}

def header(person, email):
    out = [r"\begin{center}",
           r"{\namesize %s}\par\vspace{2.6pt}" % esc(person["name"])]
    tag = [r"$\cdot$ ".join(r"\textsc{%s} " % esc(w) for w in row).rstrip() for row in person["tagline"]]
    out.append(r"{\fontsize{8}{8.8}\selectfont\color{cvnavy}%s\par}\vspace{11.5pt}" % r"\\".join(tag))
    rows = []
    for row in person["contacts"]:
        cells = []
        for c in row:
            fam, cp = ICONS[c["icon"]]
            icon = r'{\tiny%s\symbol{"%s}}\,\,' % (fam, cp)
            if c["icon"] == "email":
                if not email:
                    continue
                cells.append(icon + link("mailto:" + email, esc(email)))
            else:
                cells.append(icon + link(c["url"], esc(c["text"])))
        rows.append(r"\hspace{11pt}".join(cells))
    out.append(r"{\footnotesize %s\par}" % r"\\".join(rows))
    out.append(r"\end{center}\vspace{3.2pt}")
    return "\n".join(out)

def section(title):
    return r"\cvsection{%s}" % esc(title)

def entry(e, small):
    date = esc(e.get("date", ""))
    title = md(pick(e, "title"))
    if e.get("link"):
        title += r" \hspace{2pt}" + link(e["link"], "(link)")
    where = esc(e.get("where", ""))
    out = [r"\cventry{%s}{%s}{%s}" % (date, title, where)]
    lines = []
    for l in pick(e, "lines", []) or []:
        if isinstance(l, dict):
            lines.append(r"%s: \textcolor{cvblue}{\textbf{\textit{%s}}}" % (esc(l["label"]), esc(l["value"])))
        else:
            lines.append(md(l))
    body = r"\cvsmall" if small else r"\cvnormal"
    if lines:
        out.append(r"{\cvsmalllines %s\par}" % r"\\".join(lines))
    if pick(e, "text"):
        out.append(r"{%s %s\par}" % (body, md(pick(e, "text"))))
    out.append(r"\cvendentry")
    return "\n".join(out)

def item(n, text, place=None, lines=(), inline=False):
    if place and inline:
        text, place = text + r" (%s)" % esc(place), None
    out = [r"\item[%s.] %s\par" % (n, text)]
    for l in lines:
        out.append(r"\cvsubline %s\par" % md(l))
    if place:
        out.append(r"\cvplace{(%s)}" % esc(place))
    return "\n".join(out)

def numbered(items, start=1):
    out = [r"\begin{cvlist}"]
    n = start
    opt_in = any(isinstance(i, dict) and i.get("short") is True for i in items)
    for it in items:
        if not wanted(it, not opt_in):
            continue
        if isinstance(it, str):
            out.append(item(n, md(it)))
        else:
            out.append(item(n, md(pick(it, "text")), it.get("place"), pick(it, "lines", ()) or (), inline=SHORT))
        n += 1
    out.append(r"\end{cvlist}")
    return "\n".join(out), n

def works(sec):
    author = esc(sec.get("author", ""))
    out, n = [], 1
    def work(t, text):
        return r"%s \textbf{\textit{“%s”}}. %s" % (author, esc(t), text)
    first = True
    for g in sec["groups"]:
        if SHORT:
            chosen = [it for it in g.get("items", []) if it.get("short") is True]
            if not chosen and not g.get("short_summary"):
                continue
        out.append(r"\cvgroup%s{%s}" % ("[0.8pt]" if first else "", esc(g["heading"])))
        first = False
        if SHORT:
            if chosen:
                out.append(r"\begin{cvlist}")
                for it in chosen:
                    out.append(item(n, work(it["title"], md(pick(it, "text", ""))), it.get("place"), inline=True))
                    n += 1
                out.append(r"\end{cvlist}")
            if g.get("short_summary"):
                out.append(r"\cvsummary{%s}" % md(g["short_summary"]))
            continue
        out.append(r"\begin{cvlist}")
        if "items" in g:
            for it in g["items"]:
                out.append(item(n, work(it["title"], md(it.get("text", ""))), it.get("place")))
                n += 1
        if "ads" in g:
            a = g["ads"]
            for row in a["items"]:
                title, brand, langs = row[0], row[1], row[2]
                role = row[3] if len(row) > 3 else a["role"]
                text = r"Commercial, Brand \textbf{%s}, Produced by \textit{%s}. %s" % (esc(brand), esc(a["producer"]), esc(role))
                out.append(item(n, work(title, text), langs))
                n += 1
        out.append(r"\end{cvlist}")
    return "\n".join(out)

def skills(rows):
    return "\n".join(r"\cvskill{%s}{%s}" % (esc(k), md(v)) for k, v in rows)

# ------------------------------------------------------------------ document
PREAMBLE = r"""
\documentclass[10pt,a4paper]{article}
\usepackage[a4paper,hmargin=106.84bp,top=56.9pt,bottom=56pt,headheight=12pt,headsep=25pt,footskip=20.6pt]{geometry}
\usepackage{fontspec}
\defaultfontfeatures{Path=fonts/,Extension=.ttf,Ligatures=TeX}
\setmainfont{CormorantGaramond}[UprightFont=*-Regular,BoldFont=*-Bold,ItalicFont=*-Italic,BoldItalicFont=*-BoldItalic]
\newfontfamily\lightsc{CormorantGaramond-Light}[Letters=SmallCaps]
\newfontfamily\faSolid{FA5-Solid}[Path=fonts/,Extension=.otf]
\newfontfamily\faRegular{FA5-Regular}[Path=fonts/,Extension=.otf]
\newfontfamily\faBrands{FA5-Brands}[Path=fonts/,Extension=.otf]
\usepackage{xcolor}
\definecolor{cvblue}{HTML}{283559}
\definecolor{cvnavy}{HTML}{1A2640}
\usepackage{fancyhdr,enumitem}
\newcommand{\needspace}[1]{\par\penalty0\ifdim\dimexpr\pagegoal-\pagetotal\relax<#1\relax\newpage\fi}
\usepackage[hidelinks,pdftitle={Ian Cecil Scott -- Curriculum Vitae},pdfauthor={Ian Cecil Scott}]{hyperref}
\pagestyle{fancy}\fancyhf{}
\fancyhead[L]{Ian Cecil Scott}\fancyhead[R]{Curriculum Vit\ae}
\fancyfoot[R]{Page \thepage}
\renewcommand{\headrulewidth}{0.4pt}
\setlength{\parindent}{0pt}\setlength{\parskip}{0pt}
\raggedbottom
\clubpenalty=10000 \widowpenalty=10000
\newcommand{\namesize}{\fontsize{14.4}{17}\selectfont}
\newcommand{\cvsection}[1]{\par\needspace{6\baselineskip}\vspace{13.2pt}{\large\scshape #1\par}\vspace{1.3pt}\hrule height 0.4pt\vspace{13.8pt}\nopagebreak}
\newcommand{\cvgroup}[2][12pt]{\par\needspace{5\baselineskip}\vspace{#1}{\bfseries\scshape #2\par}\vspace{8pt}\nopagebreak}
\newcommand{\cventrykeep}[3]{\cventryi{#1}{#2}{#3}}
\newcommand{\cventry}[3]{\par\needspace{4\baselineskip}\cventryi{#1}{#2}{#3}}
\newcommand{\cventryi}[3]{\interlinepenalty=10000\leavevmode\llap{\makebox[85bp][l]{\footnotesize #1}}#2{\unskip\nobreak\hfil\penalty50\hskip2em\hbox{}\nobreak\hfill{\small\lightsc #3}\parfillskip=0pt\finalhyphendemerits=0\par}\nopagebreak\vspace{2.4pt}}
\newcommand{\cvsmalllines}{\small\fontsize{9}{10.95}\selectfont\nopagebreak}
\newcommand{\cvsmall}{\small\fontsize{9}{12}\selectfont\nopagebreak}
\newcommand{\cvnormal}{\normalsize\nopagebreak}
\newcommand{\cvendentry}{\par\vspace{13.2pt}}
\newcommand{\cvplace}[1]{\nopagebreak\vspace{3.9pt}#1\par}
\newcommand{\cvsubline}{\vspace{3.9pt}}
\newcommand{\cvsummary}[1]{\par{\leftskip=24.9bp #1\par}\vspace{3pt}}
\newcommand{\cvnote}[1]{{\small\itshape #1\par}\nopagebreak\vspace{9pt}\nopagebreak}
\newcommand{\cvskill}[2]{\par\textbf{#1} -- #2\par\vspace{10pt}}
\newenvironment{cvlist}{\begin{list}{}{\setlength{\leftmargin}{24.9bp}\setlength{\labelsep}{4.9bp}\setlength{\labelwidth}{20pt}\setlength{\itemsep}{7.6pt}\setlength{\parsep}{0pt}\setlength{\topsep}{0pt}\setlength{\partopsep}{0pt}}\vspace{-1.2pt}\raggedright\interlinepenalty=10000}{\end{list}\vspace{1.8pt}}
"""

def build(short=False):
    global SHORT, SITE
    SHORT = short
    data = yaml.safe_load(open(os.path.join(HERE, "cv.yaml"), encoding="utf-8"))
    SITE = data["person"].get("site", "")
    out_pdf = OUT_SHORT if short else OUT
    email = find_email()
    if not email:
        print("warning: no e-mail found (set CV_EMAIL); the header will not show it", file=sys.stderr)
    body = [header(data["person"], email)]
    sections = data["sections"]
    if short and data.get("short_order"):
        order = data["short_order"]
        sections = sorted(sections, key=lambda x: order.index(x["title"]) if x["title"] in order else len(order))
    for i, sec in enumerate(sections):
        if not wanted(sec):
            continue
        if "groups" in sec:  # never strand a list title at the foot of a page
            body.append(r"\needspace{150pt}")
        body.append(section(pick(sec, "title")))
        if SHORT and sec.get("short_note"):
            body.append(r"\cvnote{%s}" % md(sec["short_note"]))
        if "entries" in sec:
            es = [entry(e, sec.get("size") == "small") for e in sec["entries"] if wanted(e)]
            if sec.get("keep_together"):  # short sections: never leave one entry alone on a page
                es = [x.replace(r"\cvendentry", r"\par\nopagebreak\vspace{13.2pt}\nopagebreak") for x in es[:-1]] + es[-1:]
                es = es[:1] + [x.replace(r"\cventry{", r"\cventrykeep{", 1) for x in es[1:]]
                body[-1] = r"\needspace{%dpt}" % (60 + 45 * len(es)) + "\n" + body[-1]
            body.append("\n".join(es))
        elif "list" in sec:
            body.append(numbered(sec["list"])[0])
        elif "groups" in sec:
            body.append(works(sec))
        elif "skills" in sec:
            body.append(skills(sec["skills"]))
    pre = PREAMBLE.replace("Curriculum Vitae}", "Curriculum Vitae (short)}") if short else PREAMBLE
    tex = pre + "\\begin{document}\n\\thispagestyle{empty}\n\\raggedright\n\\vspace*{-39.4pt}\n" + "\n\n".join(body) + "\n\\end{document}\n"

    with tempfile.TemporaryDirectory() as tmp:
        shutil.copytree(os.path.join(HERE, "fonts"), os.path.join(tmp, "fonts"))
        with open(os.path.join(tmp, "cv.tex"), "w", encoding="utf-8") as f:
            f.write(tex)
        if os.environ.get("CV_KEEP_TEX"):
            shutil.copy(os.path.join(tmp, "cv.tex"), os.path.join(HERE, "cv.tex"))
        for _ in range(2):
            r = subprocess.run(["xelatex", "-interaction=nonstopmode", "-halt-on-error", "cv.tex"],
                               cwd=tmp, capture_output=True, text=True)
            if r.returncode != 0:
                print(r.stdout[-4000:])
                sys.exit("xelatex failed")
        log = open(os.path.join(tmp, "cv.log"), encoding="utf-8", errors="replace").read()
        warn = [l for l in log.splitlines() if "Missing character" in l or "Overfull" in l]
        for w in warn[:20]:
            print("note:", w)
        os.makedirs(os.path.dirname(out_pdf), exist_ok=True)
        shutil.copy(os.path.join(tmp, "cv.pdf"), out_pdf)
    print("wrote", os.path.relpath(out_pdf, ROOT))

if __name__ == "__main__":
    build(short=False)   # the complete CV first: the short one reads the e-mail from it if needed
    build(short=True)
