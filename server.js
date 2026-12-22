// Serveur NARRIX (aucune dépendance). Sert le studio et expose l'état de la version déployée.
const http = require('http'), fs = require('fs'), path = require('path');
const commit = process.env.RENDER_GIT_COMMIT || 'local';
const channel = process.env.NARRIX_CHANNEL || 'preview';
http.createServer((req, res) => {
  const url = req.url.split('?')[0];
  const send = (code, type, body) => {
    res.writeHead(code, { 'Content-Type': type, 'Cache-Control': 'no-store', 'X-Content-Type-Options': 'nosniff' });
    res.end(req.method === 'HEAD' ? undefined : body);
  };
  if (req.method !== 'GET' && req.method !== 'HEAD') return send(405, 'text/plain', 'Method not allowed');
  if (url === '/api/health') return send(200, 'application/json', JSON.stringify({ ok: true, channel, commit }));
  if (url !== '/' && url !== '/index.html') return send(404, 'text/plain', 'Not found');
  let html = fs.readFileSync(path.join(__dirname, 'index.html'), 'utf8');
  if (channel === 'preview') html = html.replace('MANGA CREATION STUDIO</div>', `MANGA CREATION STUDIO · APERÇU ${commit.slice(0, 7)}</div>`);
  send(200, 'text/html; charset=utf-8', html);
}).listen(process.env.PORT || 3000);
