// submission-created.js — runs by itself each time someone submits a form on the site (Netlify event function).
// Sends Xenia a phone push through ntfy (https://ntfy.sh) for same-day visit requests only.
// The push carries no names, numbers or other patient details: those stay in the form email.
//
// Environment variable (Netlify: Site configuration → Environment variables):
//   NTFY_TOPIC — the private ntfy channel name. If it isn't set, nothing is sent.

export const handler = async (event) => {
  let data = {};
  try { data = JSON.parse(event.body || "{}").payload?.data || {}; } catch { /* not a form event */ }
  if (!String(data.message || "").startsWith("SAME-DAY REQUEST")) return { statusCode: 200, body: "ignored" };

  const topic = process.env.NTFY_TOPIC;
  if (!topic) { console.error("NTFY_TOPIC is not set"); return { statusCode: 200, body: "no topic" }; }

  try {
    const r = await fetch(`https://ntfy.sh/${topic}`, {
      method: "POST",
      headers: { Title: "New same-day visit request", Priority: "high", Tags: "calendar" },
      body: "Someone wants to be seen today. Check your email for their name and number.",
      signal: AbortSignal.timeout(8000),
    });
    if (!r.ok) console.error("ntfy answered", r.status);
  } catch (e) { console.error("ntfy push failed:", e.message); }
  return { statusCode: 200, body: "ok" };
};
