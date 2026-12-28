// Relatório de Peritagem — service worker: guarda a app no aparelho para funcionar sem rede.
// Estratégia "rede primeiro": com rede, vai sempre buscar a versão mais recente; sem rede, usa a cópia guardada.
const CACHE = 'peritext-teste-v1';
const ASSETS = ['./', 'index.html', '../relat/lib/jszip.min.js', '../relat/lib/docx-preview.min.js', '../relat/lib/html2canvas.min.js', '../relat/lib/fontes-calibri.js', 'manifest.json', 'icon-180.png', 'icon-192.png', 'icon-512.png'];
self.addEventListener('install', e => {
  e.waitUntil(caches.open(CACHE).then(c => c.addAll(ASSETS)).then(() => self.skipWaiting()));
});
// só apaga versões antigas da PRÓPRIA app: as outras apps do mesmo endereço (github.io) têm as suas reservas
self.addEventListener('activate', e => {
  e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k !== CACHE && k.startsWith(CACHE.replace(/-v\d+$/, ''))).map(k => caches.delete(k)))).then(() => self.clients.claim()));
});
self.addEventListener('fetch', e => {
  const req = e.request;
  if (req.method !== 'GET' || new URL(req.url).origin !== location.origin) return; // mapas e outros sites: direto à rede
  e.respondWith(
    fetch(req, { cache: 'no-cache' }).then(res => { // confirma sempre no servidor (evita a cópia de 10 min do navegador)
      if (res && res.ok) { const copy = res.clone(); caches.open(CACHE).then(c => c.put(req, copy)); }
      return res;
    }).catch(() => caches.match(req).then(r => r || caches.match('index.html')))
  );
});
