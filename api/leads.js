// Lists saved enquiries for the sales team. Needs the LEADS_KEY environment variable,
// sent by the /leads page in the x-leads-key header. Without LEADS_KEY set, nothing is served.
import { list, get } from "@vercel/blob";
import { createHash, timingSafeEqual } from "node:crypto";

const json = (status, body) => new Response(JSON.stringify(body), {
  status, headers: { "Content-Type": "application/json", "Cache-Control": "no-store", "X-Robots-Tag": "noindex" } });
const digest = v => createHash("sha256").update(String(v)).digest();

export async function GET(request) {
  const key = process.env.LEADS_KEY;
  if (!key) return json(503, { ok: false, error: "The leads page isn't set up yet: add LEADS_KEY in Vercel." });
  const given = request.headers.get("x-leads-key") || "";
  if (!timingSafeEqual(digest(given), digest(key))) {
    await new Promise(r => setTimeout(r, 600));
    return json(401, { ok: false, error: "Wrong password." });
  }

  const blobs = [];
  let cursor;
  do {
    const page = await list({ prefix: "leads/", cursor, limit: 1000 });
    blobs.push(...page.blobs);
    cursor = page.hasMore ? page.cursor : undefined;
  } while (cursor && blobs.length < 5000);

  blobs.sort((a, b) => (a.pathname < b.pathname ? 1 : -1));
  const leads = [];
  for (let i = 0; i < blobs.length; i += 10) {
    const batch = await Promise.all(blobs.slice(i, i + 10).map(async b => {
      try {
        const r = await get(b.pathname, { access: "private" });
        if (!r || !r.stream) return null;
        return { id: b.pathname, ...JSON.parse(await new Response(r.stream).text()) };
      } catch { return null; }
    }));
    leads.push(...batch.filter(Boolean));
  }
  return json(200, { ok: true, count: leads.length, leads });
}
