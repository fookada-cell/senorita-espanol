# HANDOFF: Señorita Christina Español website

> **Read this first.** This file is for any assistant (Claude, Grok or another) or person who takes over this site.
> **Primary maintainer:** Claude. **Backup:** Grok.
> **Rule:** only one assistant works on the site at a time. Before starting, read the **Current status** section. When you finish, update it.

---

## 1. What this site is
- Companion website for the YouTube channel **Señorita Christina Español** (youtube.com/@senioritachristina).
- Each drama episode becomes a **reading chapter** that viewers can interact with:
  - tap a word for meaning, IPA and audio at 1x / 0.7x
  - save words to a personal word bank
  - quiz, quick-fire game and a mistake notebook
- Levels: **A2 and B1** (DELE). Every word and grammar card carries an A2 or B1 badge.
- First series: ***Una novia por accidente*** (EP01–06).
- Business model: free EP01 chapter as a test → later a paid pack (*Volumen 1: A2 → B1*), sold through Payhip or Gumroad. **No payments or logins on this site.**

## 2. Where things live
| Thing | Location |
|---|---|
| Source code | GitHub repo `fookada-cell/senorita-espanol` |
| Hosting | Netlify, auto-deploys from the GitHub `main` branch |
| Live URL | https://senoritachristina.netlify.app (Netlify project `senoritachristina`, team `bible-site`, deploys from GitHub `main`) |
| Site sections | `/una-novia-por-accidente/`, `/small-story/`, `/grammar/`, `/slow/`. Rebuild with `tools/build_small_story.py`, `tools/build_grammar.py`, `tools/build_slow.py`. |
| Visit counting | GoatCounter, dashboard https://senoritachristina.goatcounter.com (owner's login). Set the code in `assets/stats.js` (`GOATCOUNTER_CODE`); empty = off. Events counted: `epN/word/<key>`, `epN/save/<key>`, `epN/audio/normal|slow`, `epN/quiz-done/X-of-3`, `epN/game-done/X-of-5`, `epN/watch-youtube` |
| YouTube links per episode | _TBD: `watch.url` in data.json currently points to the channel page_ |
| Drama videos | Google Drive folder `Una-novia-por-accidente` |
| Transcripts | Google Drive `Una-novia-por-accidente/Transcripts` (plain text, no timestamps) |

## 3. How the site is built (planned structure)
```
/index.html                  Channel home: list of series and chapters
/assets/app.js               Shared chapter engine (popups, audio, quiz, game, word bank)
/assets/style.css            Shared styles (light + dark)
/una-novia-por-accidente/
    ep01/index.html          Chapter page: loads the engine + data.json
    ep01/data.json           ALL episode content: chapter text, words, quiz
    ep02/ ...
/content/                    Locked chapter texts (the approved source for each data.json)
/netlify.toml                Netlify settings (no build step, publish the root)
/HANDOFF.md                  This file
/CHANGELOG.md                One line per change
```
- **Plain static HTML/CSS/JS.** No framework, no build step, no backend.
- Word bank and mistakes are stored in each viewer's browser (localStorage).

## 4. How to do common jobs
- **Add an episode:** copy the `ep01/` folder → rename it → replace `data.json` only. Don't change the engine for content. Then add a link on `/index.html`, and set `next.url` in the previous episode's data.json.
- **data.json format:** `blocks` hold the chapter (`t:"n"` = narration, `t:"d"` = dialogue with `who`/`es`/`en`). Tappable words are written `[[key|text shown]]`, and every key must exist in `words`. `target:true` marks the tested words; the others are bonus words. Levels: A1 / A2 / B1.
- **Fix a typo in a chapter:** edit that episode's `data.json`.
- **Drafts stay private:** build a new chapter on a branch named `epNN-draft`. Netlify only publishes `main`, so the branch isn't live. Show it to the owner with `tools/build_preview.py` (one chapter) or `tools/build_series_preview.py` (whole series), which make a single-file preview (published as a private claude.ai page). Merge to `main` only after the owner approves.
- **Deploy:** commit and push to `main`. Netlify publishes in 1–2 minutes. **Never drag and drop a folder into Netlify.** That would make the site differ from GitHub.

## 5. Content rules (do not break)
1. **Spanish from Spain (es-ES) only:** móvil, ordenador, vale, vosotros. Never carro, computadora or celular.
2. **Dialogue is locked.** It must match the aired episode word for word. Narration may only describe what is on screen. No new plot.
3. **Level tags** (A2/B1) must be checked against the Instituto Cervantes Plan Curricular. Unchecked tags are marked "to verify".
4. Characters: **Emma Carter**, **Alejandro de Vargas**, **Valeria** (his ex-fiancée and secret wife), **Isabel** (Emma's late mother).
5. Known transcript errors (never copy them): "Sue, esposa" → "Su esposa"; junk lines such as "ご視聴ありがとうございました", "Terima kasih", "Bye".

## 6. Current status
_Update this section every time you finish work._

| Date | Who | State |
|---|---|---|
| 2026-11-18 | Claude | Step 1 done (A2 + B1 level map). Prototype exists as a private claude.ai page. GitHub repo + Netlify setup **not started**. Next: Step 2, the EP01 chapter text for the owner's approval. |
| 2026-11-18 | Claude | Step 2 draft written: `content/EP01_CHAPTER_DRAFT.md`. Narration checked against frames from the EP01 Mon/Wed/Fri videos.  Cast seen on screen: Emma (auburn hair, cream blazer), Alejandro (black hair, charcoal suit), an unnamed assistant (older man, greying hair, navy suit). |

| 2026-11-18 | Claude | EP01 chapter **APPROVED and LOCKED**: `content/EP01_CHAPTER_LOCKED.md`. Prototype page updated with the locked text. Next: GitHub repo + Netlify setup, then build `una-novia-por-accidente/ep01/` from the locked text. |
| 2026-11-18 | Claude | Site v1 built and tested in a phone-size browser: home page + EP01 chapter page (read, word sheet with audio, quiz, game, word bank, mistakes). Committed on `main`. **Netlify not connected yet.** |
| 2026-11-18 | Claude | Netlify connected: project `senoritachristina` publishes from GitHub `main`. It started as **Private** (Netlify access protection); the owner needs to tap **Make public** before sharing with viewers. Next: the owner tests EP01 on their phone. |
| 2026-11-18 | Claude | The owner tested EP01 on their phone: **passed**. Next: Step 3, the free launch test (pinned comment + description link on the EP01 videos, 1–2 weeks), with optional visit counting. |
| 2026-11-18 | Claude | Added GoatCounter counting (`assets/stats.js`), **switched off** until the owner creates an account and sends the code. |
| 2026-11-18 | Claude | GoatCounter **switched on** (code `senoritachristina`). |
| 2026-11-18 | Claude | **Launch test started.** The owner added the site link to the YouTube channel profile, pinned comments on the 4 EP01 Shorts (Shorts links aren't clickable, so the comments point to the profile link and ask for "CAPÍTULO 2"), and put the link in the EP01–06 long-form description. Review around 2026-12-02: GoatCounter week view + count of "CAPÍTULO 2" comments, then decide on EP02–06 and Volume 1. |
| 2026-11-18 | Claude | EP02 chapter drafted on branch `ep02-draft` (**not live**). Private preview sent to the owner. Waiting for approval; open questions are listed in content/EP02_NOTES.md. |
| 2026-11-18 | Claude | EP03–06 chapters drafted on branch `ep02-draft` (still **not live**). All 6 chapters are linked to each other in the branch. Whole-series private preview sent to the owner. Review notes: content/SERIES_DRAFT_NOTES.md. Merge to `main` only after the owner approves AND decides when to publish (the launch test runs until ~2026-12-02). |
| 2026-11-24 | Claude | **Small Story Español section** built on branch `sunday-draft` (not live): `/small-story/` index, 8 story pages (`/small-story/epNN/`) and 8 conversation pages (`/small-story/epNN/conversaciones/`) with the real ElevenLabs line audio. Generated by `tools/build_small_story.py` from `content/small-story/` (EP01–04 cleaned from the aired transcripts; EP05–08 and all spin-offs imported from the video-build chat's branch `claude/video-build-request-85al3n`). Engine now supports conversation headings, per-line ▶ audio, vocabulary chips and an embedded YouTube player (`watch.videoId`). Private preview sent to the owner. Waiting for approval before merging to `main`. |
| 2026-11-30 | Claude | Owner scoped the site to 4 playlists: Spanish Mini Drama, Easy Spanish Stories (Sunday), Spanish Grammar Stories, Slow Spanish Conversations (Life in Spain is excluded). Built on branch `sunday-draft` (not live): **`/grammar/`** (5 episodes, scored 10-gap "Desafío", from Content-workstation- branch `claude/elegant-lamport-t6uh1f` via `tools/import_grammar.py` → `tools/build_grammar.py`) and **`/slow/`** (playlist page listing all 25 videos, plus lesson pages for 4 mysteries: pavo, turrón, gordo, uvas, via `tools/build_slow.py`; translations for pavo/turrón/gordo written by Claude). Public YouTube videos now embedded on Una novia EP01–04 and Small Story weeks 1–3. Whole-site private preview: `tools/build_site_preview.py`. **The Netlify site is still Private (401): the owner must tap Make public.** |
| 2026-11-30 | Claude | **Landing page** at `/` (channel branding: logo in `assets/brand/`, red #B5121B + gold #D9A021, Abril Fatface + Montserrat like the thumbnails). The free episode is *Una novia* EP01 (it has a "Free episode" banner). The old series list moved to `/biblioteca/` (members' library). Membership is **not built yet**: `assets/access.js` has an empty `CHECKOUT_URL`, and `/.netlify/functions/unlock` doesn't exist. Waiting for the owner to choose a payment provider. Price shown: $1.99/month. |
| 2026-11-30 | Claude | **Paywall built** (draft branch, not live), for Lemon Squeezy license keys: `netlify/functions/unlock.mjs` (checks the key, sets a signed HttpOnly cookie), `netlify/edge-functions/gate.js` (guards every paid page and its data/audio; re-checks the key every 3 days so cancellations stop access), `netlify/shared/session.mjs`. Free: `/`, `/biblioteca/`, series index pages, *Una novia* EP01, `/legal/`. **Netlify environment variables the owner must set:** `SESSION_SECRET` (long random text), `OWNER_KEY` (owner's own access key), optional `LS_PRODUCT_ID` / `LS_STORE_ID`. Then put the Lemon Squeezy checkout URL in `CHECKOUT_URL` in `assets/access.js`. Without `SESSION_SECRET`, paid pages are locked for everyone. Draft legal page at `/legal/` (owner to review). Logic tested with mocked Lemon Squeezy answers; not yet tested on Netlify itself. |
| 2026-12-10 | Imperio de traición (Empire of Betrayal) EP01 drafted: empire-of-betrayal/ep01/, members-only (gate path added), listed in biblioteca. Private preview https://claude.ai/artifact/1Bjrdvdew54QLKVzVbxZdM. Notes: content/empire-of-betrayal/NOTES.md. tools/build_preview.py takes an optional series slug. |
| 2026-12-14 | PUBLIC SITE = Una novia por accidente EP01–06 only (owner's decision). No subscription/payment for now: Lemon Squeezy removed from the key check; the only key is OWNER_KEY. Private (owner only, edge gate): /biblioteca/, /small-story/, /grammar/, /slow/, /empire-of-betrayal/. Owner signs in at /entrar/. Needs Netlify env vars SESSION_SECRET + OWNER_KEY; without them private pages stay locked for everyone (fail closed). Landing page has no prices; /legal/ is now a privacy page. |

## 7. Decision log
- 2026-12-14: Publish only Una novia (6 chapters) publicly; everything else owner-only; payments postponed.
- 2026-11-17: Case 3 model chosen (drama = funnel, readable chapter pack = product).
- 2026-11-30: Membership $1.99/month via Lemon Squeezy (merchant of record, license keys). Videos stay free on YouTube; the site is the paid practice layer.
- 2026-11-24: Small Story Español lives on the same site (owner chose "same site"). The video-build chat and this site share the repo: never merge its working branch; import from it.
- 2026-11-18: Launch test runs 1–2 weeks before building EP02–06.
- 2026-11-18: EP01 chapter locked. The assistant character stays unnamed.
- 2026-11-18: Levels = A2 + B1. One Netlify site for this channel only. Claude maintains, Grok is backup. GitHub is the single source of truth.
