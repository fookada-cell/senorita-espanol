// Signed membership cookie shared by the unlock function and the edge gate.
// Cookie value: base64url(JSON payload) + "." + base64url(HMAC-SHA256(payload, SESSION_SECRET))
// payload = { k: license key, v: unix seconds when the key was last checked with Lemon Squeezy }
export const COOKIE = "sce_member";
export const RECHECK_SECONDS = 3 * 24 * 3600;      // re-check the subscription every 3 days
export const MAX_AGE = 400 * 24 * 3600;            // cookie lifetime (browser limit)

const enc = new TextEncoder();
const b64u = (buf) => btoa(String.fromCharCode(...new Uint8Array(buf))).replace(/\+/g, "-").replace(/\//g, "_").replace(/=+$/, "");
const fromB64u = (s) => Uint8Array.from(atob(s.replace(/-/g, "+").replace(/_/g, "/")), (c) => c.charCodeAt(0));

async function hmac(secret, data) {
  const key = await crypto.subtle.importKey("raw", enc.encode(secret), { name: "HMAC", hash: "SHA-256" }, false, ["sign"]);
  return b64u(await crypto.subtle.sign("HMAC", key, enc.encode(data)));
}
export async function sign(payload, secret) {
  const body = b64u(enc.encode(JSON.stringify(payload)));
  return body + "." + (await hmac(secret, body));
}
export async function verify(value, secret) {
  if (!value || !secret) return null;
  const [body, sig] = value.split(".");
  if (!body || !sig || (await hmac(secret, body)) !== sig) return null;
  try { return JSON.parse(new TextDecoder().decode(fromB64u(body))); } catch { return null; }
}
export function readCookie(header, name = COOKIE) {
  const m = (header || "").match(new RegExp("(?:^|;\\s*)" + name + "=([^;]+)"));
  return m ? decodeURIComponent(m[1]) : null;
}
export function setCookie(value, maxAge = MAX_AGE) {
  return `${COOKIE}=${encodeURIComponent(value)}; Path=/; Max-Age=${maxAge}; HttpOnly; Secure; SameSite=Lax`;
}

// Is this key a paid, active membership? The owner's own key (OWNER_KEY) always works.
export async function checkKey(key, env) {
  key = String(key || "").trim();
  if (!key) return { ok: false, reason: "empty" };
  if (env.OWNER_KEY && key === env.OWNER_KEY) return { ok: true, owner: true };
  const r = await fetch("https://api.lemonsqueezy.com/v1/licenses/validate", {
    method: "POST", headers: { Accept: "application/json", "Content-Type": "application/x-www-form-urlencoded" },
    body: new URLSearchParams({ license_key: key }),
  });
  const d = await r.json().catch(() => ({}));
  if (!d.valid) return { ok: false, reason: "invalid" };
  const status = d.license_key && d.license_key.status;            // active | inactive | expired | disabled
  if (status !== "active") return { ok: false, reason: status || "inactive" };
  if (env.LS_PRODUCT_ID && String(d.meta && d.meta.product_id) !== String(env.LS_PRODUCT_ID)) return { ok: false, reason: "other-product" };
  if (env.LS_STORE_ID && String(d.meta && d.meta.store_id) !== String(env.LS_STORE_ID)) return { ok: false, reason: "other-store" };
  return { ok: true };
}
