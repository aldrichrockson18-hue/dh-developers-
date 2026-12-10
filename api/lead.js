// Saves an enquiry from a development landing page.
// Each lead is one private JSON file in the project's Vercel Blob store (leads/YYYY-MM/...).
import { put } from "@vercel/blob";
import { randomBytes } from "node:crypto";

const PROJECTS = new Set(["Keelson Court", "Highbury", "Casa Viva"]);
const FIELDS = { name: 120, email: 160, home: 80, budget: 60, reason: 80, when: 40, intent: 80, msg: 2000,
  project: 40, audience: 40, page: 120, source: 60, medium: 60, campaign: 60, content: 60 };

const json = (status, body) => new Response(JSON.stringify(body), {
  status, headers: { "Content-Type": "application/json", "Cache-Control": "no-store" } });

export async function POST(request) {
  let d;
  try {
    if (Number(request.headers.get("content-length") || 0) > 20000) return json(413, { ok: false, error: "That message is too long." });
    d = await request.json();
  } catch {
    return json(400, { ok: false, error: "We couldn't read the form." });
  }
  if (!d || typeof d !== "object") return json(400, { ok: false, error: "We couldn't read the form." });

  // Hidden field that people never fill in: quietly accept and drop bot submissions.
  if (typeof d.website === "string" && d.website.trim()) return json(200, { ok: true });

  const phone = String(d.phone || "").trim();
  if (!/^[0-9 +()\-]{9,25}$/.test(phone) || (phone.match(/\d/g) || []).length < 9) {
    return json(400, { ok: false, error: "Please check your phone number." });
  }
  if (d.consent !== true) return json(400, { ok: false, error: "Please tick the consent box." });
  if (!PROJECTS.has(d.project)) return json(400, { ok: false, error: "Unknown development." });

  const lead = { received_at: new Date().toISOString(), phone };
  for (const [k, max] of Object.entries(FIELDS)) lead[k] = String(d[k] ?? "").trim().slice(0, max);
  lead.consent = true;
  lead.country = request.headers.get("x-vercel-ip-country") || "";
  lead.user_agent = (request.headers.get("user-agent") || "").slice(0, 200);

  const id = `${lead.received_at.replace(/[:.]/g, "-")}-${randomBytes(4).toString("hex")}`;
  try {
    await put(`leads/${lead.received_at.slice(0, 7)}/${id}.json`, JSON.stringify(lead), {
      access: "private", contentType: "application/json", addRandomSuffix: false });
  } catch (err) {
    console.error("lead save failed", err);
    return json(500, { ok: false, error: "We couldn't save your details just now." });
  }
  return json(200, { ok: true });
}

export function GET() {
  return json(405, { ok: false, error: "Use POST." });
}
