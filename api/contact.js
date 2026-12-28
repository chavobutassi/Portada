// Envío del formulario de contacto mediante Resend (https://resend.com).
// NO ACTIVO hasta definir la variable de entorno RESEND_API_KEY en Vercel.
// Opcionales: CONTACT_TO (destino) y CONTACT_FROM (remitente de un dominio verificado).
const REASONS = { job: 'Job opportunity', project: 'Data or BI project', collaboration: 'Collaboration', other: 'Other' };
const hits = new Map(); // límite básico por instancia; no reemplaza un rate limit de plataforma

const clean = (v, max) => String(v ?? '').trim().slice(0, max);

export default async function handler(req, res) {
  res.setHeader('Cache-Control', 'no-store');
  const key = process.env.RESEND_API_KEY;
  if (req.method === 'GET') return res.status(200).json({ configured: Boolean(key) });
  if (req.method !== 'POST') { res.setHeader('Allow', 'GET, POST'); return res.status(405).json({ ok: false, error: 'method' }); }
  if (!String(req.headers['content-type'] || '').startsWith('application/json')) return res.status(415).json({ ok: false, error: 'type' });

  const origin = req.headers.origin;
  if (origin) {
    let host = ''; try { host = new URL(origin).host; } catch { /* origen inválido */ }
    if (host !== req.headers.host) return res.status(403).json({ ok: false, error: 'origin' });
  }

  let b;
  try { b = typeof req.body === 'string' ? JSON.parse(req.body) : req.body || {}; } catch { return res.status(400).json({ ok: false, error: 'json' }); }
  if (clean(b.website, 200)) return res.status(400).json({ ok: false, error: 'rejected' }); // campo trampa

  const name = clean(b.name, 80).replace(/[\r\n]+/g, ' '), email = clean(b.email, 120),
    company = clean(b.company, 100), message = clean(b.message, 3000), reason = REASONS[b.reason];
  if (name.length < 2 || !/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(email) || !reason || message.length < 20)
    return res.status(422).json({ ok: false, error: 'validation' });

  if (!key) return res.status(503).json({ ok: false, error: 'not_configured' });

  const ip = String(req.headers['x-forwarded-for'] || '').split(',')[0].trim() || 'unknown';
  const now = Date.now(), recent = (hits.get(ip) || []).filter(t => now - t < 600000);
  if (recent.length >= 5) return res.status(429).json({ ok: false, error: 'rate' });
  recent.push(now); hits.set(ip, recent);

  try {
    const r = await fetch('https://api.resend.com/emails', {
      method: 'POST',
      headers: { Authorization: `Bearer ${key}`, 'Content-Type': 'application/json' },
      body: JSON.stringify({
        from: process.env.CONTACT_FROM || 'Portfolio <onboarding@resend.dev>',
        to: [process.env.CONTACT_TO || 'claudio.butassi@gmail.com'],
        reply_to: email,
        subject: `Portfolio · ${reason} · ${name}`,
        text: `Name: ${name}\nEmail: ${email}\nCompany: ${company || '-'}\nReason: ${reason}\n\n${message}`,
      }),
    });
    if (!r.ok) return res.status(502).json({ ok: false, error: 'provider' });
    return res.status(200).json({ ok: true });
  } catch {
    return res.status(502).json({ ok: false, error: 'provider' });
  }
}
