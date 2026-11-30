# Builds the "Spanish Grammar Stories (A2–B1)" section from content/grammar-stories/import/eNN.json.
# Each episode page: the story line by line, 5 grammar patterns, a scored 10-gap challenge,
# vocabulary and the video's questions. Usage: python3 tools/build_grammar.py
import json, re, os, glob, sys
sys.path.insert(0, os.path.dirname(__file__))
from build_small_story import tag, slug, core, make_quiz, page_html, write, norm

SERIES = "Spanish Grammar Stories"
PLAYLIST = "https://www.youtube.com/playlist?list=PLNCi_yLri5a0"
VIDEOS = {}   # episode number -> YouTube video ID, filled in once the videos are public

def b(t): return re.sub(r"\*([^*]+)\*", r"<b>\1</b>", t.replace("&", "&amp;").replace("<", "&lt;"))
def plain(t): return t.replace("*", "")

def gap(prompt, answer):
    """The text the learner must type: answer minus the prompt's text before and after the gap."""
    a = plain(answer); m = re.search(r"_{3}(?:\s*_{3})*", prompt)
    pre, post = prompt[:m.start()], prompt[m.end():]
    if a.startswith(pre) and a.endswith(post):
        return a[len(pre):len(a) - len(post)].strip()
    hl = re.findall(r"\*([^*]+)\*", answer)
    return " ".join(hl) if hl else a

def build(e):
    n = e["episode"]; words = {}
    for v in e["vocab"]:
        k = slug(core(v["es"]))
        words[k] = {"target": True, "lvl": "B1", "w": v["es"], "en": v["en"], "say": v["es"], "src": v["es"]}
    L = [{"es": l["es"], "en": l["en"], "who": l["who"]} for l in e["lines"]]
    tag(L, words)
    for w in words.values(): w.pop("src", None)
    blocks = [{"t": "d", **l} for l in L] + [{"t": "v", "es": "Vocabulario del episodio"}]
    grammar = []
    for g in e["grammar"]:
        body = b(g.get("ex", "")) + (" <span class='pair'>" + g["ex_en"] + "</span>" if g.get("ex_en") else "")
        for es, en in g.get("pair", []): body += "<br>" + b(es) + "<span class='pair'>" + en + "</span>"
        grammar.append({"lvl": "Gramática", "title": g["title"], "body": body})
    qs = [q for q in e["questions"]]
    grammar.append({"lvl": "Preguntas", "title": "Preguntas del vídeo", "body": "<br>".join(
        q["es"] + " <span class='pair'>" + q["en"] + (" · Answer: " + q["answer"] if q.get("answer") else " · Answer in the YouTube comments.") + "</span>" for q in qs)})
    challenge = [{"prompt": p["prompt"], "hint": p["hint"], "answer": gap(p["prompt"], p["answer"]), "full": plain(p["answer"]), "en": p["en"]} for p in e["practice"]]
    nxt = f"import/e{n+1:02d}.json"
    has_next = os.path.exists("content/grammar-stories/" + nxt)
    data = {
      "series": SERIES, "seriesSlug": "grammar", "trackPrefix": "gs-", "episode": n,
      "pageTitle": e["title"], "chapterTitle": e["title"], "chipLabel": f"Grammar Story · {n}",
      "levels": "A2–B1", "wordLabel": "palabras", "lineAudio": True, "lineLabel": "En la historia",
      "quizLabel": "Desafío", "challengeTitle": "🏆 ¿Puedes sacar un 10/10?",
      "challengeIntro": "Can you get a perfect score? Type the missing word or words in each sentence, then check. Use the hint in grey.",
      "watch": {"label": "Ver el vídeo en YouTube" if n in VIDEOS else "Ver la serie en YouTube",
                "url": ("https://youtu.be/" + VIDEOS[n]) if n in VIDEOS else PLAYLIST, "videoId": VIDEOS.get(n, "")},
      "extraLinks": [{"label": "🏆 Ir directamente al desafío", "url": "#desafio"}],
      "blocks": blocks, "words": words, "grammar": grammar, "challenge": challenge,
      "quiz": make_quiz(words, 3, 200 + n),
      "next": ({"title": "Siguiente historia →", "teaser": "Lucía and Marta's story continues.", "url": f"../e{n+1:02d}/"} if has_next
               else {"title": "Próxima historia: el miércoles", "teaser": "A new story every week on YouTube.", "url": PLAYLIST}),
    }
    write(f"grammar/e{n:02d}/data.json", data)
    write(f"grammar/e{n:02d}/index.html", page_html(2, e["title"] + " · " + SERIES))
    return data

def index(eps):
    tpl = open("small-story/index.html", encoding="utf-8").read()
    head = tpl[:tpl.index("<body>")].replace("<title>Small Story Español · Señorita Christina Español</title>", "<title>Spanish Grammar Stories · Señorita Christina Español</title>")
    rows = "".join(f'''<div class="wk"><div class="wk-h"><span class="chip">Historia {e["episode"]}</span><span class="chip t">A2–B1</span><span class="who">Lucía y Marta</span></div>
<b>{e["title"]}</b><small>{" · ".join(g["title"] for g in e["grammar"][:3])}</small>
<div class="wk-l"><a href="e{e["episode"]:02d}/">📖 Historia y gramática</a><a href="e{e["episode"]:02d}/#desafio">🏆 Desafío</a></div></div>''' for e in eps)
    body = f'''<body>
<div class="wrap">
  <div class="brand"><a href="../">Señorita Christina Español</a><span>Spanish Grammar Stories</span></div>
  <header style="display:grid;gap:10px">
    <span class="chip" style="justify-self:start">A2–B1 · DELE · Español de España</span>
    <h1>Spanish Grammar Stories</h1>
    <p class="lede">Two best friends, ten years apart, one trip to Rome. Every episode teaches real B1 grammar through Lucía and Marta's story. Read along, then take the challenge: can you get a perfect score?</p>
    <a class="watch" href="{PLAYLIST}" target="_blank" rel="noopener">▶ The series on YouTube</a>
  </header>
  <section style="display:grid;gap:10px">{rows}</section>
  <footer>Señorita Christina Español · Your saved words stay on your device.</footer>
</div>
</body>
</html>
'''
    write("grammar/index.html", head + body)

if __name__ == "__main__":
    eps = [json.load(open(p, encoding="utf-8")) for p in sorted(glob.glob("content/grammar-stories/import/e*.json"))]
    for e in eps:
        d = build(e)
        bad = [c for c in d["challenge"] if not c["answer"] or c["answer"] == c["full"]]
        print(f"E{e['episode']:02d} {e['title']}: {len(d['blocks'])} blocks, words tagged {sum('line' in w for w in d['words'].values())}/{len(d['words'])}, challenge {len(d['challenge'])} (gap not isolated: {len(bad)})")
        for c in d["challenge"]: print("    ", c["prompt"], "=>", c["answer"])
    index(eps)
