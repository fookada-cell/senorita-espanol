// Runs before every paid page and its files. Members (valid signed cookie) pass through;
// everyone else is sent to the landing page's price section. Every few days the key is
// re-checked with Lemon Squeezy, so cancelled subscriptions stop working.
import { verify, readCookie, sign, setCookie, checkKey, RECHECK_SECONDS } from "../shared/session.mjs";

export default async (request, context) => {
  const secret = Netlify.env.get("SESSION_SECRET");
  const env = { OWNER_KEY: Netlify.env.get("OWNER_KEY"), LS_PRODUCT_ID: Netlify.env.get("LS_PRODUCT_ID"), LS_STORE_ID: Netlify.env.get("LS_STORE_ID") };
  const deny = () => {
    const url = new URL(request.url);
    const isPage = url.pathname.endsWith("/") || url.pathname.endsWith(".html");
    return isPage ? Response.redirect(new URL("/?locked=1#precio", url), 302)
                  : new Response("Members only", { status: 403, headers: { "Cache-Control": "no-store" } });
  };
  if (!secret) return deny();
  const data = await verify(readCookie(request.headers.get("cookie")), secret);
  if (!data || !data.k) return deny();
  const now = Math.floor(Date.now() / 1000);
  if (now - (data.v || 0) < RECHECK_SECONDS) {
    const res = await context.next(); res.headers.set("Cache-Control", "private, no-store"); return res;
  }
  let check;
  try { check = await checkKey(data.k, env); } catch { check = { ok: true, offline: true }; }   // Lemon Squeezy down: don't lock members out
  if (!check.ok) return deny();
  const res = await context.next();
  res.headers.set("Cache-Control", "private, no-store");
  if (!check.offline) res.headers.append("Set-Cookie", setCookie(await sign({ k: data.k, v: now }, secret)));
  return res;
};

// Paid areas. Free: the landing page, /biblioteca/, series index pages and Una novia chapter 1.
export const config = {
  path: ["/una-novia-por-accidente/ep*/*", "/small-story/ep*/*", "/grammar/e*/*", "/slow/*/*", "/empire-of-betrayal/ep*/*"],
  excludedPath: ["/una-novia-por-accidente/ep01/*"],
};
