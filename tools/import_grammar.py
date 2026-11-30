# Copies the Spanish Grammar Stories data out of the video-build repo (Content-workstation-, series/S1)
# into content/grammar-stories/import/eNN.json, so the website can be rebuilt without that repo.
# Usage: python3 tools/import_grammar.py /path/to/Content-workstation-/series/S1
import ast, json, re, sys, os
S1 = sys.argv[1]
def lit(node):
    if isinstance(node, ast.Call) and getattr(node.func, "id", "") == "dict":
        return {k.arg: lit(k.value) for k in node.keywords}
    if isinstance(node, ast.Dict):
        return {lit(k): lit(v) for k, v in zip(node.keys, node.values)}
    if isinstance(node, (ast.List, ast.Tuple)):
        return [lit(e) for e in node.elts]
    return ast.literal_eval(node)
SPK = {"N": "", "L": "Lucía", "M": "Marta", "U": "Luca", "I": "Iker", "W": "Señora", "C": "Carmen", "P": "Pilar", "R": "Nuria"}
for ep in sorted(d for d in os.listdir(S1) if re.fullmatch(r"E\d\d", d)):
    bp = os.path.join(S1, ep, "build_episode.py")
    if not os.path.exists(bp): print(ep, "no build file (not produced yet), skipped"); continue
    tree = ast.parse(open(bp, encoding="utf-8").read()); data = {}
    for n in tree.body:
        if isinstance(n, ast.Assign) and isinstance(n.targets[0], ast.Name) and n.targets[0].id in ("GRAM", "QUEST", "PRACTICE", "VOCAB"):
            data[n.targets[0].id] = lit(n.value)
    md = open(os.path.join(S1, ep, "story.md"), encoding="utf-8").read()
    title = re.search(r"^# S1 · E\d\d · (.+?)(?: · Series finale)? \(", md, re.M).group(1)
    level = (re.search(r"\*\*Level:\*\* ([^·*]+)", md) or [None, "B1"])[1].strip()
    # speaker key from the file itself, e.g. "U = Luca (new voice)"
    key = dict(SPK)
    for m in re.finditer(r"\b([A-Z]) = ([A-ZÁÉÍÓÚ][a-záéíóúñ]+(?: [A-ZÁÉÍÓÚ][a-záéíóúñ]+)?)", md):
        if m.group(2) not in ("Daniel", "Cristina", "Lydia", "Marco"): key[m.group(1)] = m.group(2)
    key["N"] = ""
    lines = []
    for row in re.finditer(r"^\| (\d+) \| [^|]* \| ([A-Z]) \| (.+?) \| (.+?) \|$", md, re.M):
        lines.append({"n": int(row.group(1)), "who": key.get(row.group(2), row.group(2)), "es": row.group(3).strip(), "en": row.group(4).strip()})
    out = {"episode": int(ep[1:]), "title": title, "level": level, "lines": lines,
           "grammar": [dict(n=k, **v) for k, v in sorted(data["GRAM"].items(), key=lambda kv: str(kv[0]))],
           "practice": [dict(zip(("clip", "prompt", "hint", "answer", "en", "bg"), p)) for p in data["PRACTICE"]],
           "questions": [dict(zip(("es", "en", "answer"), v)) for k, v in sorted(data["QUEST"].items(), key=lambda kv: str(kv[0]))],
           "vocab": [dict(zip(("id", "es", "en", "bg"), v)) for v in data["VOCAB"]]}
    json.dump(out, open(f"content/grammar-stories/import/e{ep[1:]}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(ep, title, "|", len(lines), "lines,", len(out["grammar"]), "patterns,", len(out["practice"]), "practice,", len(out["questions"]), "questions,", len(out["vocab"]), "vocab | speakers:", sorted(set(l["who"] for l in lines)))
