# One private, single-file preview of every lesson page on the site, grouped by series.
# Usage: python3 tools/build_site_preview.py <output.html>
import json, re, sys, glob, os, posixpath
out = sys.argv[1]
GROUPS = [("Una novia por accidente", "una-novia-por-accidente/ep*/data.json"),
          ("Small Story Español", "small-story/ep*/data.json"),
          ("Small Story · Conversaciones", "small-story/ep*/conversaciones/data.json"),
          ("Spanish Grammar Stories", "grammar/e*/data.json"),
          ("Slow Spanish Conversations", "slow/*/data.json")]
pages, keys, nav = {}, {}, []
for g, pat in GROUPS:
    opts = []
    for p in sorted(glob.glob(pat)):
        d = os.path.dirname(p); k = re.sub(r"[^a-z0-9]+", "-", d.lower()).strip("-")
        keys[d] = k; pages[k] = json.load(open(p, encoding="utf-8"))
        opts.append(f'<option value="{k}">{pages[k].get("pageTitle") or pages[k]["chapterTitle"]}</option>')
    nav.append(f'<optgroup label="{g}">{"".join(opts)}</optgroup>')
def remap(base, url):
    if not url or url.startswith(("http", "#")): return None if url.startswith("#") else url
    tgt = posixpath.normpath(posixpath.join(base, url)).rstrip("/")
    return "#" + keys[tgt] if tgt in keys else None
for d, k in keys.items():
    P = pages[k]
    P["next"]["url"] = remap(d, P["next"].get("url", "")) or ""
    P["extraLinks"] = [dict(l, url=remap(d, l["url"])) for l in P.get("extraLinks", []) if remap(d, l["url"])]
    P["watch"]["videoId"] = ""
    for b in P["blocks"]: b.pop("audio", None)
css = open("assets/style.css", encoding="utf-8").read()
js = open("assets/app.js", encoding="utf-8").read().replace('fetch("data.json", {cache:"no-cache"}).then(r => { if(!r.ok) throw new Error(r.status); return r.json(); })', 'Promise.resolve(window.SCE_DATA)')
dark = re.search(r'@media \(prefers-color-scheme:dark\)\{:root\{(.*?)\}\}', css, re.S).group(1)
css = css.replace('@media (prefers-color-scheme:dark){:root{', '@media (prefers-color-scheme:dark){:root:not([data-theme="light"]){', 1) + '\n:root[data-theme="dark"]{' + dark + '}\nbody{background:var(--bg)}\n'
shell = open("una-novia-por-accidente/ep01/index.html", encoding="utf-8").read()
body = shell[shell.index("<body>") + 6: shell.index('<script src="../../assets/app.js"></script>')].replace('href="../../"', 'href="https://senoritachristina.netlify.app/"')
page = f'''<title>Senorita Site Preview</title>
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,600;12..96,800&family=Source+Serif+4:opsz,wght@8..60,400;8..60,600&family=Inter:wght@400;500;600;700&display=swap">
<style>{css}
.pv{{max-width:640px;margin:0 auto;padding-block:12px 0;padding-left:max(16px,env(safe-area-inset-left,0px));padding-right:max(16px,env(safe-area-inset-right,0px));display:grid;gap:8px}}
.pv p{{background:var(--amber-soft);color:var(--ink);border-radius:10px;padding:10px 12px;font-size:13.5px}}
.pv select{{font:600 15px var(--ui);padding:10px;border-radius:10px;border:1px solid var(--line);background:var(--surface);color:var(--ink);width:100%}}
</style>
<div class="pv"><p><b>Private preview · whole site.</b> Only you can open this. Pick any page below. In this preview ▶ uses your browser's Spanish voice and videos open on YouTube; the website plays them on the page.</p>
<label for="pg" style="font-size:13px;color:var(--muted)">Page</label><select id="pg">{"".join(nav)}</select></div>
{body}
<script>
window.SCE_ALL={json.dumps(pages, ensure_ascii=False)};
(function(){{var k=(location.hash||"").slice(1);if(!window.SCE_ALL[k])k=Object.keys(window.SCE_ALL)[0];window.SCE_DATA=window.SCE_ALL[k];
var s=document.getElementById("pg");s.value=k;s.addEventListener("change",function(){{location.hash=s.value;}});
window.addEventListener("hashchange",function(){{location.reload();}});}})();
</script>
<script>{js}</script>
'''
open(out, "w", encoding="utf-8").write(page)
print("ok", len(pages), "pages", round(len(page) / 1024), "KB")
