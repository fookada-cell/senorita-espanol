# EP10 · v3 TEST: *Mi primer mercadillo* (Marina) · main + spin-off

**Why:** the owner approved testing the recommended changes from the ListenES and Daily Spanish Talks studies on one episode (EP10) before deciding to keep them.
**Switch:** `"v3": true` in `content/sunday/ep10/config.json` and `content/spinoffs/semana-10/config.json`. EP05–EP09 have no switch and render exactly as before.

## What changes (source → why)
| Video | Change | Source | Where it lives |
|---|---|---|---|
| Main | Host opening names the 3 steps | ListenES | `lines.json` M001 (+ M002 "Step two", M003 "Step three") |
| Main | Listen 3 at natural speed | ListenES (faster / advanced) | `listen3_tempo: 1.0` → `voices.py` writes `audio-fast/` from the same recording (0 extra credits) |
| Main | Subscribe pop-up after listen 1 and at "Subscribe…" | Daily Spanish Talks | `tools/spinoff/subscribe.py` |
| Main | Separate Spanish / English caption files | Daily Spanish Talks | `out/<slug>.es.srt`, `out/<slug>.en.srt` |
| Main | Thumbnail banner "Historia lenta · A2–B1" | Level plan + ListenES | `tmb/config.json` |
| Main | A2–B1 story: futuro, *quiero que / espero que / ojalá* + subjuntivo, pretérito perfecto; usted (*¿En qué puedo ayudarla?*, *Póngame*) | Level plan | `lines.json` |
| Spin-off | Bilingual task titles: "En el ayuntamiento / At the town hall: asking for a permit" | Daily Spanish Talks | `config.json → titles` |
| Spin-off | Conversation 1 in *usted* | Daily Spanish Talks + Level plan | `PRODUCTION_PACK.md` |
| Spin-off | Subscribe pop-up after conversations 1 and 3 | Daily Spanish Talks | `build_week.py` |
| Spin-off | Separate es / en captions | Daily Spanish Talks | `out/…es.srt`, `out/…en.srt` |
| Spin-off | Banner "Conversación real · A2–B1" + count in title | Level plan + DST | `config.json → thumbnail` |
| Spin-off | 🧪 Thumbnail B: two speech bubbles (¿Quiere probar? / ¡Madre mía!) | Daily Spanish Talks | `thumbnail.py semana-10 B` → `thumbnail-B.jpg` |

Unchanged: the format 1 order, 3 questions, 16 words, 3 expressions, the repeat round, the key-phrases card, voices (Cristina reads Marina, Daniel hosts).

## Titles
- Main: **Learn Spanish with an Easy Story (My First Market Stall) | A2–B1 · DELE**
- Spin-off: **Speak Spanish with 4 Real Conversations (My First Market Stall) | A2–B1**

## How we judge the test (YouTube Studio, 7 and 28 days, compare with EP09 / EP06)
1. **Retention** in the first 30 s (the new opening) and through listen 3 (natural speed): does the curve drop more or less than EP09?
2. **Subscribers gained per 1,000 views** (the pop-ups).
3. **Caption use**: Studio → Reach/Engagement doesn't show tracks directly; check comments and the auto-translated languages in Audience.
4. **Spin-off Test & Compare** (thumbnail A vs B): YouTube picks the winner by watch time.
5. **Comments** about the speed of listen 3 (too fast / good challenge).
Keep each change that doesn't hurt; drop the ones that do.

## Production order
1. ✋ Owner approves the story (`lines.json`, 60 lines) and the 4 dialogues (`semana-10/PRODUCTION_PACK.md`).
2. Owner makes images: `GEMINI_PROMPTS.md` in both folders (5 sheets → 12 scenes → thumb-art; spin-off 8 scenes, re-use thumb-art).
3. Record after the ElevenLabs reset (**18 Dec**): main ≈ 9,000 characters, spin-off ≈ 2,650.
4. Render, check, YouTube posts. Scheduled slot: the week after EP08's new date.

## Adjustments approved 8 Dec 2026 (from EP09 onward; EP09 Mateo main + spin-off also switched to v3)
- Story and the 4 spin-off conversations approved as written.
- Subscribe pop-up: 1.6x bigger and centred (main: 60 % down the screen, between the face and the subtitles; spin-off: 80 % down, under the conversation title card).
- Main: red "STEP 1 OF 3 · Spanish subtitles" / "STEP 2 OF 3 · English translation" / "STEP 3 OF 3 · Natural speed, no subtitles" banner, top-left, during each listen.
- All future episodes set `"v3": true` in config.json.
- EP09 main: re-rendered as `...-1080p-v3` from the cached recordings (0 credits). Its spoken opening (M001) was recorded before v3, so it keeps the old wording; the Step banners make the 3 steps visible anyway. Level label stays A1–A2 (the EP09 script was written for A1–A2).
- EP09 spin-off: `"v3": true`, bilingual titles, thumbnail B (¡Buen Camino! / ¡Estoy hecho polvo!). No usted conversation (dialogues already approved).
- Listen 3 tempo changed from 1.0 to 0.85 on 9 Dec 2026 (owner: natural speed was too fast, not a storytelling pace). EP09 v3 is 25:00.
