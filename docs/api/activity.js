// Keep event labels in Vercel runtime logs. Do not store request bodies.
const labels = new Set([
  'film_start', 'film_complete', 'x_preview', 'x_poster', 'x_credit', 'github',
  'download_4k', 'download_hd', 'download_edit', 'download_pairs', 'download_blend',
  'compare', 'survey', 'archive', 'mesh'
]);
const hosts = new Set(['sagrada.krish.sh', 'sagrada-film.vercel.app']);

module.exports = function activity(req,res) {
  res.setHeader('Cache-Control','private, no-store');
  if (req.method !== 'POST') {
    res.setHeader('Allow','POST');
    return res.status(405).end();
  }
  const host=req.headers.host;
  if (!hosts.has(host) || req.headers.origin !== 'https://'+host ||
      (req.headers['sec-fetch-site'] && req.headers['sec-fetch-site'] !== 'same-origin')) {
    return res.status(403).end();
  }
  if ((req.headers['content-type'] || '').split(';')[0] !== 'application/json' ||
      Number(req.headers['content-length']) > 64 ||
      !labels.has(req.body?.event) || Object.keys(req.body).length !== 1) {
    return res.status(400).end();
  }
  console.log('sagrada.event ' + req.body.event);
  return res.status(204).end();
};
