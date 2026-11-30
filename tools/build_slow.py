# Builds the "Slow Spanish Conversations (A1–A2)" section.
# Lesson pages for the Misterios de cada día episodes whose scripts we have
# (content/slow-conversations/import), plus a playlist page listing every video.
# Usage: python3 tools/build_slow.py
import json, re, os, ast, sys
sys.path.insert(0, os.path.dirname(__file__))
from build_small_story import tag, slug, core, make_quiz, page_html, write

SERIES = "Slow Spanish Conversations"
PLAYLIST = "https://www.youtube.com/playlist?list=PLbhVPkTarQ7g"
IMP = "content/slow-conversations/import/"
# lesson pages: slug -> (script source, YouTube ID, title, English title)
LESSONS = {
  "pavo":   ("pavo",   "lThuGhT4-1w", "El pavo desaparecido", "Where's the Turkey? · Thanksgiving"),
  "turron": ("turron", "teSJO4mDoZg", "El turrón desaparecido", "Who Ate the Nougat? · Christmas"),
  "gordo":  ("gordo",  "E_Ik7W67fwE", "¿Dónde está mi décimo?", "Where's My Lottery Ticket? · El Gordo"),
  "uvas":   ("uvas",   "g0ZmY9r0hwU", "¿Y las uvas?", "Where Are the Grapes? · New Year's Eve"),
}
SYLL = re.compile(r"\w-\w|…\s*\w+…")

def load(src):
    if src == "uvas":
        tree = ast.parse(open(IMP + "uvas_script.py", encoding="utf-8").read())
        env = {"L": "Lucía", "M": "Marcos", "A": "Abuela Carmen"}
        for n in tree.body:
            if isinstance(n, ast.Assign) and getattr(n.targets[0], "id", "") == "S": S = n.value
        out, sec = [], ""
        for e in S.elts:
            first = e.elts[0]
            if isinstance(first, ast.Constant):
                if first.value == "sec": sec = e.elts[1].value
                if first.value == "rep": out.append({"sec": sec, "who": "Lucía", "es": e.elts[1].value, "en": e.elts[2].value})
                continue
            who = env.get(first.id, first.id)
            out.append({"sec": sec, "who": who, "es": e.elts[1].value, "en": e.elts[2].value})
        return out
    d = json.load(open(IMP + src + ".json", encoding="utf-8")); en = json.load(open(IMP + src + ".en.json", encoding="utf-8"))
    for x, t in zip(d, en):
        if not x["en"]: x["en"] = t
    return d

def nice_sec(s):
    s = re.sub(r"^\d+[a-z]?\.\s*", "", s).strip()
    s = re.sub(r"\s*–\s*alrededor.*$", "", s)
    return s[:1].upper() + s[1:].lower() if s.isupper() else s

def build(key):
    src, vid, title, en_title = LESSONS[key]
    lines = load(src)
    # drop the syllable-by-syllable repeat lines; keep the model line
    lines = [l for l in lines if not SYLL.search(l["es"])]
    # key phrases = the "repite conmigo" model lines
    rep = [l for l in lines if re.search(r"repit|repite", l["sec"], re.I) and l["en"] and not re.search(r"repet|repite conmigo|despacio", l["es"], re.I)]
    words = {}
    for l in rep:
        p = l["es"].strip("«»")
        words[slug(core(p))] = {"target": True, "lvl": "A1–A2", "w": p, "en": l["en"], "say": p, "src": p}
    body = [{"es": l["es"], "en": l["en"], "who": l["who"], "sec": l["sec"]} for l in lines]
    tag([b for b in body if not re.search(r"repit|repite", b["sec"], re.I)], words)
    for w in words.values(): w.pop("src", None)
    blocks, last = [], None
    for b in body:
        if b["sec"] != last:
            last = b["sec"]
            if last: blocks.append({"t": "h", "es": nice_sec(last), "en": ""})
        blocks.append({"t": "d", "who": b["who"], "es": b["es"], "en": b["en"]})
    blocks.append({"t": "v", "es": "Frases clave"})
    quiz_lines = [l for l in lines if re.search(r"quiz|pregunta", l["sec"], re.I)]
    grammar = [{"lvl": "Misterio", "title": "Opción A u opción B", "body": "Before the answer, the video asks: who did it? Read Part 1, make your guess, then read on."}]
    if quiz_lines:
        grammar.append({"lvl": "Mini quiz", "title": "Las preguntas del vídeo", "body": "<br>".join(l["es"] + " <span class='pair'>" + l["en"] + "</span>" for l in quiz_lines)})
    data = {
      "series": SERIES, "seriesSlug": "slow", "trackPrefix": "slow-" + key + "-", "episode": 1,
      "pageTitle": title, "chapterTitle": title, "chipLabel": "Misterios de cada día", "levels": "A1–A2",
      "wordLabel": "frases clave", "lineAudio": True, "lineLabel": "En el vídeo",
      "watch": {"label": "Ver el vídeo en YouTube", "url": "https://youtu.be/" + vid, "videoId": vid},
      "blocks": blocks, "words": words, "grammar": grammar, "quiz": make_quiz(words, 3, len(key)),
      "next": {"title": "Más conversaciones", "teaser": "All the videos in this series.", "url": "../"},
    }
    write(f"slow/{key}/data.json", data)
    write(f"slow/{key}/index.html", page_html(2, title + " · " + SERIES))
    return data, en_title

def index(built):
    pl = json.load(open(IMP + "playlist.json", encoding="utf-8"))
    by_vid = {LESSONS[k][1]: k for k in LESSONS}
    rows = []
    for v in pl["videos"]:
        if not v.get("title"): continue
        k = by_vid.get(v["id"])
        links = (f'<a href="{k}/">📖 Lección y práctica</a>' if k else "") + f'<a href="https://youtu.be/{v["id"]}" target="_blank" rel="noopener">▶ Ver en YouTube</a>'
        rows.append(f'''<div class="wk"><div class="wk-h"><span class="chip">{"Misterio" if k else "Conversación"}</span><span class="chip t">A1–A2</span></div>
<b>{v["title"].split("|")[0].strip()}</b><div class="wk-l">{links}</div></div>''')
    tpl = open("small-story/index.html", encoding="utf-8").read()
    head = tpl[:tpl.index("<body>")].replace("<title>Small Story Español · Señorita Christina Español</title>", "<title>Slow Spanish Conversations · Señorita Christina Español</title>")
    body = f'''<body>
<div class="wrap">
  <div class="brand"><a href="../">Señorita Christina Español</a><span>Slow Spanish Conversations</span></div>
  <header style="display:grid;gap:10px">
    <span class="chip" style="justify-self:start">A1–A2 · Español de España</span>
    <h1>Slow Spanish Conversations</h1>
    <p class="lede">Slow, clear conversations about everyday life in Spain, and the <em>Misterios de cada día</em> with Lucía, Marcos and Abuela Carmen. Mysteries marked 📖 have a full lesson: read along, tap the key phrases, and test yourself.</p>
    <a class="watch" href="{PLAYLIST}" target="_blank" rel="noopener">▶ The playlist on YouTube</a>
  </header>
  <section style="display:grid;gap:10px">{"".join(rows)}</section>
  <footer>Señorita Christina Español · Your saved words stay on your device.</footer>
</div>
</body>
</html>
'''
    write("slow/index.html", head + body)
    return len(rows)

if __name__ == "__main__":
    built = {}
    for k in LESSONS:
        d, t = build(k); built[k] = t
        print(k, len(d["blocks"]), "blocks,", len(d["words"]), "key phrases,", sum("line" in w for w in d["words"].values()), "tagged, quiz", len(d["quiz"]))
    print("playlist rows:", index(built))
