// contact-message.js — the "Send a message" form on the home page (/#contact)
// Emails every message to Xenia (Resend), so a real one can't vanish into the Netlify Forms spam list.
//   real-looking message  -> subject "Website message from <name>", plus a phone push (ntfy)
//   likely sales or spam  -> same email, subject starts with "[Likely sales or spam]"
//   blatant bot junk      -> no email; the page saves it in Netlify Forms instead ({ store: true })
// If this function fails, the page falls back to Netlify Forms (src/partials/script.js).
//
// Environment variables (Netlify: Site configuration → Environment variables; never in code):
//   RESEND_API_KEY — required   ·   NTFY_TOPIC — private ntfy channel for the push; optional
// Endpoint: POST /.netlify/functions/contact-message  { first, last, email, phone, message, website (honeypot) }

const FROM = "Website messages <noreply@noreply.yourfunctional.health>";
const TO = "xenia@yourfunctionalmednp.com";

const line = (v, max) => String(v ?? "").replace(/[\u0000-\u001f\u007f]+/g, " ").trim().slice(0, max);

const BLATANT = [
  /\$\s?\d{1,3}(,\d{3}){2,}/,                 // "$50,000,000 per month"
  /\[url=|<a\s/i,                             // pasted link code
];
const LIKELY = [
  /https?:\/\/|www\./i,
  /\b(seo|backlinks?|guest post|press release|line of credit|lead gen(eration)?|white.?label|web ?design|ai (receptionist|agent|chatbot)|gpo)\b/i,
  /(through|using|via|from|used|in) your contact (form|page)|filled (in|out) your contact form/i,
  /if i were a (real )?customer|imagine i'?m a customer|picture i'?m a customer/i,
  /de-identified|business data|third-party directory|supplement brand|new website for your business/i,
  /\b(ceo|founder) of\b|\bwe (give|help|offer) (businesses|clinics|practices|companies)\b/i,
  /\b(your|my) (group|company|agency|team) backs\b|group backs\b/i,
];
// One-line "what is your price" bots, sent in dozens of languages. Labeled, never dropped: one could be real.
const PRICE_LINE = /(tu precio|su precio|o seu prezo|il tuo prezzo|kumukūʻai|цената ви|çmimin tuaj|do phraghas|vestri pretium|harga anda|el seu preu|giá của bạn|intengo yakho|თქვენი ფასი)/i;

export function classify(m) {
  const words = m.split(/\s+/).filter(Boolean);
  if (BLATANT.some((r) => r.test(m))) return "blatant";
  if (words.length > 2 && words.filter((w) => w.length > 9).length / words.length >= 0.7) return "likely"; // keyboard mash
  if (LIKELY.some((r) => r.test(m)) || (m.length < 90 && PRICE_LINE.test(m))) return "likely";
  return "real";
}

export default async (req) => {
  if (req.method !== "POST") return json({ error: "Method not allowed" }, 405);
  let b;
  try { b = await req.json(); } catch { return json({ error: "Bad request" }, 400); }
  if (!b || typeof b !== "object") return json({ error: "Bad request" }, 400);
  if (b.website) return json({ ok: true, store: true }); // honeypot

  const first = line(b.first, 60), last = line(b.last, 60), email = line(b.email, 254), phone = line(b.phone, 40);
  const message = String(b.message ?? "").trim().slice(0, 5000);
  if (!first || !last || !message) return json({ error: "Please fill in your name and message." }, 400);
  if (!/^[^\s@<>,;]+@[^\s@<>,;]+\.[^\s@<>,;]+$/.test(email)) return json({ error: "Please enter a valid email address." }, 400);

  const kind = classify(message);
  if (kind === "blatant") return json({ ok: true, store: true });

  try {
    const r = await fetch("https://api.resend.com/emails", {
      method: "POST",
      headers: { Authorization: `Bearer ${process.env.RESEND_API_KEY}`, "Content-Type": "application/json" },
      body: JSON.stringify({
        from: FROM, to: [TO], reply_to: email,
        subject: `${kind === "likely" ? "[Likely sales or spam] " : ""}Website message from ${first} ${last}`,
        text: `${message}\n\n---\nFrom: ${first} ${last}\nEmail: ${email}\nPhone: ${phone || "not given"}\n\nSent from the contact form on yourfunctionalmednp.com. Reply to this email to answer them.`,
      }),
      signal: AbortSignal.timeout(8000),
    });
    if (!r.ok) throw new Error("Resend answered " + r.status);
  } catch (e) {
    console.error("Contact email failed:", e.message);
    return json({ error: "send" }, 502);
  }

  // Phone push for real-looking messages only, with no names or message text
  if (kind === "real" && process.env.NTFY_TOPIC) {
    try {
      const r = await fetch(`https://ntfy.sh/${process.env.NTFY_TOPIC}`, {
        method: "POST",
        headers: { Title: "New website message", Tags: "envelope" },
        body: "Someone used the contact form. Check your email to read it and reply.",
        signal: AbortSignal.timeout(6000),
      });
      if (!r.ok) console.error("ntfy answered", r.status);
    } catch (e) { console.error("ntfy push failed:", e.message); }
  }
  return json({ ok: true });
};

const json = (obj, status = 200) => new Response(JSON.stringify(obj), { status, headers: { "Content-Type": "application/json" } });
