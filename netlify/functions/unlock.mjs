// POST /.netlify/functions/unlock  {key}  → checks the access key and sets the membership cookie.
// POST with {logout:true} clears it.
import { checkKey, sign, setCookie, COOKIE } from "../shared/session.mjs";

export default async (req) => {
  if (req.method !== "POST") return new Response("Method not allowed", { status: 405 });
  const env = { OWNER_KEY: process.env.OWNER_KEY, LS_PRODUCT_ID: process.env.LS_PRODUCT_ID, LS_STORE_ID: process.env.LS_STORE_ID };
  const secret = process.env.SESSION_SECRET;
  if (!secret) return Response.json({ ok: false, reason: "not-configured" }, { status: 503 });
  let body = {};
  try { body = await req.json(); } catch {}
  if (body.logout) return new Response(JSON.stringify({ ok: true }), { headers: { "Content-Type": "application/json", "Set-Cookie": `${COOKIE}=; Path=/; Max-Age=0; HttpOnly; Secure; SameSite=Lax` } });
  const res = await checkKey(body.key, env);
  if (!res.ok) return Response.json({ ok: false, reason: res.reason }, { status: 200 });
  const value = await sign({ k: String(body.key).trim(), v: Math.floor(Date.now() / 1000) }, secret);
  return new Response(JSON.stringify({ ok: true }), { headers: { "Content-Type": "application/json", "Set-Cookie": setCookie(value), "Cache-Control": "no-store" } });
};
