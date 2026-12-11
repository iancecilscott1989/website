"""Add new ScientificHi-Fi episodes from the Scientificast feed to podcast.json.

Run by the GitHub Action in .github/workflows/podcast.yml once a day. It only adds
episodes whose show notes mention ScientificHi-Fi and that are not already listed;
it never changes episodes already in the file, so hand edits (English titles,
summaries, the "start" second of the segment) are kept.

New episodes get the Italian episode title and notes as placeholders and
"auto": true, so they can be polished by hand later.
"""
import email.utils, html, json, os, pathlib, re, sys, urllib.request
import xml.etree.ElementTree as ET

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA = ROOT / "podcast.json"
IT = "{http://www.itunes.com/dtds/podcast-1.0.dtd}"
MARK = re.compile(r"scientific\s*[-‐]?\s*hi\s*[-‐]?\s*fi", re.I)
SINCE = "2026-05-01"


def text(html_s):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", html_s or ""))).strip()


def main():
    data = json.loads(DATA.read_text())
    known = {e["link"] for e in data["episodes"]} | {e["mp3"] for e in data["episodes"]}
    if os.environ.get("PODCAST_FEED_FILE"):  # for testing without the network
        raw = pathlib.Path(os.environ["PODCAST_FEED_FILE"]).read_bytes()
    else:
        req = urllib.request.Request(data["show"]["feed"], headers={"User-Agent": "iancecilscott.com podcast updater"})
        raw = urllib.request.urlopen(req, timeout=60).read()
    root = ET.fromstring(raw)
    new = []
    for it in root.iter("item"):
        desc_html = it.findtext("description") or ""
        desc = text(desc_html)
        date = email.utils.parsedate_to_datetime(it.findtext("pubDate")).date().isoformat()
        link = (it.findtext("link") or "").strip()
        enc = it.find("enclosure")
        mp3 = enc.get("url") if enc is not None else ""
        if date < SINCE or not MARK.search(desc) or link in known or mp3 in known:
            continue
        m = MARK.search(desc)
        seg = desc[m.start():]
        # the segment usually ends when the hosts go back to the studio
        seg = re.split(r"Tornati in studio|Dopo (?:la|una|non)[^.]{0,30}barza|Diventa un supporter", seg)[0]
        sents = re.split(r"(?<=[.!?])\s+", seg)
        summary = " ".join(sents[:2])[:420].strip()
        mh = MARK.search(desc_html)
        urls = re.findall(r'https?://[^\s"<>]+', desc_html[mh.start():]) if mh else []
        refs = []
        for u in urls:
            u = html.unescape(u).rstrip(".,;)")
            if "spreaker.com" in u or u in [r[1] for r in refs]:
                continue
            refs.append([u.split("//", 1)[1][:80], u])
        num = it.findtext(IT + "episode") or ""
        if not num:
            mm = re.search(r"(?:puntata|episodio)\s+(\d{3})", desc, re.I)
            num = mm.group(1) if mm else "0"
        new.append(dict(n=0, ep=int(num), date=date, ep_title=(it.findtext("title") or "").strip(),
                        topic=(it.findtext("title") or "").strip(), summary=summary, with_="",
                        link=link, mp3=mp3, dur=int(float(it.findtext(IT + "duration") or 0)),
                        start=None, refs=refs, auto=True))
    if not new:
        print("No new episodes.")
        return 0
    n = max((e["n"] for e in data["episodes"]), default=0)
    for e in sorted(new, key=lambda e: e["date"]):
        n += 1
        e["n"] = n
        e["with"] = e.pop("with_")
        data["episodes"].append(e)
        print(f"Added ScientificHi-Fi {n:02d}: {e['ep_title']} ({e['date']})")
    DATA.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
