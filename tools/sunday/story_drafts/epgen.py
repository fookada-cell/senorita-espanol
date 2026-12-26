import json, os
R = "/home/user/senorita-espanol/content"
STYLE = "Style: Japanese retro travel-poster anime, warm detailed illustration, crisp linework, cel shading, soft golden light, rich warm colours, adult proportions, naturally sized eyes. Not 3D, not photorealistic, not pixel art."
FRAME = " One single full frame, 16:9."
END = "No text, letters, numbers, legible signs, logos, watermarks, grid, panels or split frames. Five fingers per hand."
SHEET_END = "No text, letters, numbers, labels, names, logos, watermarks, panels or grids."
LAY = "Layout, 16:9, plain warm cream background, no scenery: a large head-and-shoulders portrait on the left; in the middle full body front, three-quarter and back views; on the right three small head close-ups ({}). Same face, hair, clothes and colours in every view."


def build(s):
    EP = f"{R}/sunday/{s['ep']}"; SP = f"{R}/spinoffs/{s['week']}"
    os.makedirs(EP, exist_ok=True); os.makedirs(SP, exist_ok=True)
    L = {}; n = 0
    for sid, title, rows in s["scenes"]:
        assert len(rows) == 5, sid
        for es, en in rows:
            n += 1; L[f"F{n:03d}"] = {"voice": "es", "text": es}; L[f"M{n+10:03d}"] = {"voice": "en", "text": en}
    assert n == 60
    old = json.load(open(f"{R}/sunday/ep11/lines.json"))
    out = dict(L)
    for k in ["M001", "M002", "M003", "M004", "M005", "M006", "M008", "M009", "M010"]:
        out[k] = {"voice": "en", "text": s["host"][k]} if k in s["host"] else old[k]
    for i, (q, _) in enumerate(s["Q"]): out[f"Q{i+1}"] = {"voice": "es", "text": q}
    for i, (x, e, ln) in enumerate(s["S"]):
        out[f"S0{i+1}"] = {"voice": "es", "text": x}; out[f"S0{i+1}e"] = {"voice": "en", "text": e}
        out[f"S0{i+1}x"] = {"voice": "es", "text": L[f"F{ln:03d}"]["text"]}
    out["F-GB"] = {"voice": "es", "text": "¡Hasta pronto!"}
    for i, (v, e) in enumerate(s["V"]):
        out[f"V{i+1:02d}"] = {"voice": "es", "text": v}; out[f"V{i+1:02d}e"] = {"voice": "en", "text": e}
    assert len(out) == 174, len(out)
    json.dump(out, open(f"{EP}/lines.json", "w"), ensure_ascii=False, indent=1)
    cfg = json.load(open(f"{R}/sunday/{s['cfg_from']}/config.json"))
    cfg["slug"] = s["slug"]; cfg["scenes"] = {f"{i+1:02d}": [i*5+1, i*5+5] for i in range(12)}
    cfg["question_scene"] = "12"; cfg["slang_scenes"] = s["slang"]; cfg["v3"] = True; cfg["listen3_tempo"] = 0.85
    if "voice_names" in s: cfg["voice_names"] = s["voice_names"]
    json.dump(cfg, open(f"{EP}/config.json", "w"), ensure_ascii=False, indent=1)
    chars = sum(len(v["text"]) for v in out.values())
    spch = sum(len(t) for c in s["conv"] for _, t, _ in c[3])

    md = [s["approval_head"] + "\n"]
    for sid, title, rows in s["scenes"]:
        md.append(f"## Scene {sid} · {title}\n| # | Spanish | English |\n|---|---|---|")
        b = (int(sid) - 1) * 5
        for j, (es, en) in enumerate(rows): md.append(f"| {b+j+1} | {es} | {en} |")
        md.append("")
    md.append("## Questions (after the story)\n| # | Spanish | English |\n|---|---|---|")
    for i, (q, e) in enumerate(s["Q"]): md.append(f"| Q{i+1} | {q} | {e} |")
    md.append("\n## 16 words (DELE A2–B1)\n| # | Spanish | English |\n|---|---|---|")
    for i, (v, e) in enumerate(s["V"]): md.append(f"| {i+1} | {v} | {e} |")
    md.append("\n## 3 expressions from Spain\n| Expression | Explanation | Example from the story |\n|---|---|---|")
    for x, e, ln in s["S"]: md.append(f"| {x} | {e} | line {ln}: {L[f'F{ln:03d}']['text']} |")
    md.append("\n## Host lines (English)\n- **Opening:** " + s["host"]["M001"] + "\n- **Closing question:** " + s["host"]["M008"] + "\n- **Subscribe:** " + s["host"]["M009"])
    md.append("\n" + s["approval_spin"])
    md.append(f"\n**Recording:** about {chars:,} ElevenLabs characters (main) + about {spch:,} (spin-off).")
    open(f"{EP}/STORY_FOR_APPROVAL.md", "w").write("\n".join(md) + "\n")

    pk = [s["pack_head"] + "\n", "**Status:** DRAFT. Dialogues waiting for the owner's approval.\n", "Bold = words reused from the Sunday story.\n", "---\n"]
    for i, (es, en, other, rows, kp) in enumerate(s["conv"]):
        for w, _, _ in rows: assert w in (s["main"], other), (w, other)
        pk.append(f"## Conversation {i+1} · {es} ({en})\n| # | Who | Spanish | English |\n|---|---|---|---|")
        for j, (w, t, e) in enumerate(rows): pk.append(f"| {j+1} | {w} | {t} | {e} |")
        pk.append("\n**Key phrases:** " + " · ".join(k[0] for k in kp) + "\n")
    pk.append("**Thumbnail B bubbles (proposal):** " + " · ".join(f"«{b}»" for b in s["bubbles"]))
    open(f"{SP}/PRODUCTION_PACK.md", "w").write("\n".join(pk) + "\n")
    json.dump({"titles": [[c[0], c[1]] for c in s["conv"]], "key_phrases": [c[4] for c in s["conv"]], "others": [c[2] for c in s["conv"]]},
              open(f"{SP}/_draft_config_bits.json", "w"), ensure_ascii=False, indent=1)

    D = s["D"]; SN = s["sheetname"]
    def scene(num, name, chs, outfit, body):
        att = " + ".join(SN.get(c, "sheet-" + c) for c in chs) if chs else "(no attachment)"
        desc = (". ".join(D[c] for c in chs) + ". ") if chs else ""
        return f"### {num} · {name}\n📎 {att}\n```\n{desc}{outfit} {STYLE}{FRAME}\n\n{body}\n\n{END}\n```\n"
    gm = [s["prompts_head"], "## Character sheets\n"]
    gm += [f"### {i+1} · {nm}\n{att}\n```\n{body}\n\n{SHEET_END}\n```\n" for i, (nm, att, body) in enumerate(s["sheets"])]
    ns = len(s["sheets"])
    gm.append("## Scenes (story lines 1–5, 6–10 … 56–60)\n")
    for i, (nm, c, o, b) in enumerate(s["main_scenes"]): gm.append(scene(i + ns + 1, nm, c, o, b))
    hero = s["main"].lower()
    gm.append(f"### {ns+13} · thumb-art\n📎 {SN.get(hero, 'sheet-'+hero)}\n```\n{D[hero]}. {s['thumb_outfit']} {STYLE}{FRAME}\n\n{s['thumb_body']}\n\nNo text, letters, numbers, logos, watermarks, panels or grids in the image.\n```\n")
    open(f"{EP}/GEMINI_PROMPTS.md", "w").write("\n".join(gm))
    so = [s["spin_prompts_head"], "## Scenes\n"]
    for i, (code, nm, other, o, b) in enumerate(s["spin_scenes"]): so.append(scene(f"{i+1} · {code}", nm, [hero, other], o, b))
    open(f"{SP}/GEMINI_PROMPTS.md", "w").write("\n".join(so))
    print(s["ep"], "ok", chars, spch)
