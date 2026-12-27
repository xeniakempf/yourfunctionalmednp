// same-day-request.js — the "Request a same-day visit" form on /online-urgent-care-texas
// Goes straight to Xenia, NOT through Netlify Forms: its spam filter silently hid a test request.
// 1) emails the request (Resend)  2) sends a phone push (ntfy) with no patient details
//
// Environment variables (Netlify: Site configuration → Environment variables). Never put these in code:
//   RESEND_API_KEY — required
//   NTFY_TOPIC     — private ntfy channel for the phone push; if missing, only the email is sent
// Endpoint: POST /.netlify/functions/same-day-request  { first, last, phone, visit, when, ok, website (honeypot) }

const FROM = "Same-day requests <noreply@noreply.yourfunctional.health>";
const TO = "xenia@yourfunctionalmednp.com";
const VISITS = ["Sick visit, $59", "30-day refill, $39", "Lab visit, $59"];

const clean = (v, max) => String(v ?? "").replace(/[\u0000-\u001f\u007f]+/g, " ").trim().slice(0, max);

export default async (req) => {
  if (req.method !== "POST") return json({ error: "Method not allowed" }, 405);
  let b;
  try { b = await req.json(); } catch { return json({ error: "Bad request" }, 400); }
  if (!b || typeof b !== "object") return json({ error: "Bad request" }, 400);
  if (b.website) return json({ ok: true }); // honeypot

  const first = clean(b.first, 60), last = clean(b.last, 60), when = clean(b.when, 120), visit = clean(b.visit, 40);
  let phone = String(b.phone ?? "").replace(/\D/g, "");
  if (phone.length === 11 && phone[0] === "1") phone = phone.slice(1);
  if (!first || !last || !when || !VISITS.includes(visit) || b.ok !== true) return json({ error: "Please fill in every field." }, 400);
  if (phone.length !== 10) return json({ error: "Please enter a 10-digit mobile number." }, 400);
  const nice = `${phone.slice(0, 3)}-${phone.slice(3, 6)}-${phone.slice(6)}`;

  // The email carries the name and number, so the request only counts as sent if the email went out.
  try {
    const r = await fetch("https://api.resend.com/emails", {
      method: "POST",
      headers: { Authorization: `Bearer ${process.env.RESEND_API_KEY}`, "Content-Type": "application/json" },
      body: JSON.stringify({
        from: FROM, to: [TO], subject: "SAME-DAY REQUEST: new visit request",
        text: `${first} ${last} would like to be seen today.\n\nMobile: ${nice} (OK to text)\nVisit: ${visit}\nFree: ${when}\n\nSent from yourfunctionalmednp.com/online-urgent-care-texas`,
      }),
      signal: AbortSignal.timeout(8000),
    });
    if (!r.ok) throw new Error("Resend answered " + r.status);
  } catch (e) {
    console.error("Same-day email failed:", e.message);
    return json({ error: "send" }, 502);
  }

  if (process.env.NTFY_TOPIC) {
    try {
      const r = await fetch(`https://ntfy.sh/${process.env.NTFY_TOPIC}`, {
        method: "POST",
        headers: { Title: "New same-day visit request", Priority: "high", Tags: "calendar" },
        body: "Someone wants to be seen today. Check your email for their name and number.",
        signal: AbortSignal.timeout(6000),
      });
      if (!r.ok) console.error("ntfy answered", r.status);
    } catch (e) { console.error("ntfy push failed:", e.message); }
  } else console.error("NTFY_TOPIC is not set");
  return json({ ok: true });
};

const json = (obj, status = 200) => new Response(JSON.stringify(obj), { status, headers: { "Content-Type": "application/json" } });
