// Runs before every PRIVATE page and its files (owner only, for now).
// A valid signed cookie (set by /entrar/ with OWNER_KEY) passes; everyone else is sent to /entrar/.
// Una novia por accidente and the landing page are public and never pass through here.
import { verify, readCookie, sign, setCookie, checkKey, RECHECK_SECONDS } from "../shared/session.mjs";

export default async (request, context) => {
  const secret = Netlify.env.get("SESSION_SECRET");
  const env = { OWNER_KEY: Netlify.env.get("OWNER_KEY"), LS_PRODUCT_ID: Netlify.env.get("LS_PRODUCT_ID"), LS_STORE_ID: Netlify.env.get("LS_STORE_ID") };
  const deny = () => {
    const url = new URL(request.url);
    const isPage = url.pathname.endsWith("/") || url.pathname.endsWith(".html");
    return isPage ? Response.redirect(new URL("/entrar/?locked=1", url), 302)
                  : new Response("Private", { status: 403, headers: { "Cache-Control": "no-store" } });
  };
  if (!secret) return deny();
  const data = await verify(readCookie(request.headers.get("cookie")), secret);
  if (!data || !data.k) return deny();
  const now = Math.floor(Date.now() / 1000);
  if (now - (data.v || 0) < RECHECK_SECONDS) {
    const res = await context.next(); res.headers.set("Cache-Control", "private, no-store"); return res;
  }
  let check;
  try { check = await checkKey(data.k, env); } catch { check = { ok: true, offline: true }; }
  if (!check.ok) return deny();
  const res = await context.next();
  res.headers.set("Cache-Control", "private, no-store");
  if (!check.offline) res.headers.append("Set-Cookie", setCookie(await sign({ k: data.k, v: now }, secret)));
  return res;
};

// Private areas (owner only). Public: landing page, /entrar/, /legal/ and all of Una novia por accidente.
export const config = {
  path: ["/biblioteca", "/biblioteca/*", "/small-story", "/small-story/*", "/grammar", "/grammar/*",
         "/slow", "/slow/*", "/empire-of-betrayal", "/empire-of-betrayal/*"],
};
