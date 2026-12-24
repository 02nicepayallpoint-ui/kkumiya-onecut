// Service Worker: app shell + image caching so a brief server hiccup doesn't show a blank screen.
const SHELL_CACHE = 'kkumiya-shell-v3';
const IMG_CACHE = 'kkumiya-img-v4';
const SHELL = ['./', './index.html', './style.css', './shared.js', './cloud.js', './student-cloud.js', './site.webmanifest'];

self.addEventListener('install', e => {
  self.skipWaiting();
  e.waitUntil(caches.open(SHELL_CACHE).then(c => c.addAll(SHELL).catch(() => {})));
});

self.addEventListener('activate', e => {
  e.waitUntil(
    caches.keys().then(keys => Promise.all(
      keys.filter(k => k !== SHELL_CACHE && k !== IMG_CACHE).map(k => caches.delete(k))
    )).then(() => self.clients.claim())
  );
});

self.addEventListener('fetch', e => {
  const req = e.request;
  if (req.method !== 'GET') return;
  const url = new URL(req.url);

  // 이미지: cache-first. 캐시 미스일 때는 HTTP 캐시의 오래된 404/오류를 재사용하지 않도록
  // no-cache로 재검증하고, 실제 이미지 응답(content-type image/*)만 캐시에 저장한다.
  if (/\.(webp|png|jpe?g|gif|svg|ico)$/i.test(url.pathname)) {
    e.respondWith(
      caches.open(IMG_CACHE).then(cache =>
        cache.match(req).then(hit =>
          hit || fetch(req, { cache: 'no-cache' }).then(res => {
            const type = (res && res.headers.get('content-type')) || '';
            if (res && res.ok && type.toLowerCase().startsWith('image/')) {
              cache.put(req, res.clone()).catch(() => {});
            }
            return res;
          }).catch(() => hit)
        )
      )
    );
    return;
  }

  // API: 항상 네트워크, 실패 시 캐시 없이 통과 (앱이 localStorage로 폴백)
  if (url.pathname.startsWith('/api/')) return;

  // HTML 문서: 네트워크 우선(배포 직후 최신 화면), 오프라인 시 캐시 폴백
  if (req.mode === 'navigate' || (req.headers.get('accept') || '').includes('text/html')) {
    e.respondWith(
      fetch(req).then(res => {
        if (res && res.ok) {
          const copy = res.clone();
          caches.open(SHELL_CACHE).then(c => c.put(req, copy)).catch(() => {});
        }
        return res;
      }).catch(() => caches.match(req).then(cached => cached || caches.match('./index.html')))
    );
    return;
  }

  // 그 외 정적 자원: stale-while-revalidate
  e.respondWith(
    caches.match(req).then(cached => {
      const network = fetch(req).then(res => {
        if (res && res.ok) {
          const copy = res.clone();
          caches.open(SHELL_CACHE).then(c => c.put(req, copy)).catch(() => {});
        }
        return res;
      }).catch(() => cached);
      return cached || network;
    })
  );
});
