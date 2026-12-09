# Señorita Christina Español: project notes for Claude

- **Image prompts:** always use the locked style in `content/IMAGE-STYLE-LOCK.md`, word for word. **Every episode: give a character-sheet prompt for every character, even re-used ones** (Gemini forgets). Sheets first, then scenes with 📎 attach notes.
- Sunday main videos: `tools/sunday/`. Structure = EP05–EP08 (format 1: 3 listens, 3 questions, 16 words, 3 expressions); format 2 was tried on EP09 and dropped by the owner. Mateo episodes: El Faraon reads Spanish, Cristina is the English host. Marina episodes: Cristina reads, Daniel hosts.
- **v3 test (EP10):** `"v3": true` in an episode's config turns on the changes from the ListenES / Daily Spanish Talks studies (3-step opening, listen 3 at 0.85 (owner: 1.0 was too fast), subscribe pop-ups, split es/en captions, bilingual spin-off titles, A2–B1 labels, thumbnail B). See `content/sunday/ep10/V3-TEST-PLAN.md`. Older episodes stay as they are. **From EP09 onward every main and spin-off config gets `"v3": true`** (owner, 8 Dec 2026; EP09 main re-rendered as v3 from its saved recordings), which also adds the "STEP n OF 3" banner during the three listens and the bigger centred subscribe pop-up.
- Spin-offs: `content/spinoffs/WORKFLOW.md`. Misterios de cada día: `tools/misterios/build.py`.
- **Level:** from now on aim A2–B1 (DELE A2→B1): see `content/LEVEL-A2-B1.md` for vocabulary and grammar targets per episode.
- Handoff and history: `HANDOFF.md`.
