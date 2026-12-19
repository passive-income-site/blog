(() => {
  'use strict';
  const groups = new Map();
  const thumbBucket = Math.floor(Date.now() / 1_800_000);
  for (const node of document.querySelectorAll('[data-youtube-title], [data-youtube-thumb]')) {
    const id = node.dataset.youtubeTitle || node.dataset.youtubeThumb;
    if (!/^[A-Za-z0-9_-]{11}$/.test(id)) continue;
    if (node instanceof HTMLImageElement) {
      const image = new URL('https://i.ytimg.com/vi/' + id + '/maxresdefault.jpg');
      image.searchParams.set('v', String(thumbBucket));
      if (node.hasAttribute('data-youtube-local') || node.hasAttribute('data-youtube-optional')) {
        const remote = new Image();
        remote.onload = () => {
          // maxres can return a low-resolution stock placeholder instead of HTTP 404.
          if (remote.naturalWidth < 320) {
            remote.onerror();
            return;
          }
          node.src = remote.src;
          if (node.hasAttribute('data-youtube-optional')) node.parentElement.hidden = false;
        };
        remote.onerror = () => {
          if (remote.src.includes('/maxresdefault.jpg')) {
            remote.src = 'https://i.ytimg.com/vi/' + id + '/hqdefault.jpg';
          }
        };
        remote.src = image.href;
        continue;
      }
      node.addEventListener('error', () => {
        if (!node.dataset.youtubeFallbackUsed) {
          node.dataset.youtubeFallbackUsed = 'true';
          node.src = 'https://i.ytimg.com/vi/' + id + '/hqdefault.jpg';
        }
      }, { once: true });
      // Rotate the thumbnail cache key without changing the video ID.
      node.src = image.href;
    } else {
      if (!groups.has(id)) groups.set(id, []);
      groups.get(id).push(node);
    }
  }
  for (const [id, nodes] of groups) {
    const endpoint = new URL('https://www.youtube.com/oembed');
    endpoint.searchParams.set('url', 'https://www.youtube.com/watch?v=' + id);
    endpoint.searchParams.set('format', 'json');
    fetch(endpoint, { mode: 'cors', credentials: 'omit', cache: 'no-cache' })
      .then(response => response.ok ? response.json() : null)
      .then(metadata => {
        if (typeof metadata?.title !== 'string' || !metadata.title.trim() || metadata.title.length > 180) return;
        for (const node of nodes) {
          node.textContent = metadata.title;
          if (node.hasAttribute('data-youtube-page-title')) document.title = metadata.title + ' | AllPassive';
        }
      })
      .catch(() => { /* Keep the last known title rendered in the page. */ });
  }
})();

// Keep a local rendered cover for browsing without JavaScript or YouTube access.
// Refresh only visible cards. YouTube's public image host permits canvas reads via CORS.
(() => {
  'use strict';
  const ramp = ' .:-=+*#%@';
  const inks = ['#eee3cf', '#ddede3', '#f4d9c5'];
  const pending = new Map();
  const bucket = Math.floor(Date.now() / 1_800_000);
  function getImage(id, size) {
    return new Promise((resolve, reject) => {
      const img = new Image();
      img.crossOrigin = 'anonymous';
      img.onload = () => img.naturalWidth >= 320 ? resolve(img) : reject(new Error('placeholder'));
      img.onerror = reject;
      img.src = 'https://i.ytimg.com/vi/' + id + '/' + size + '.jpg?v=' + bucket;
    });
  }
  async function make(id) {
    const img = await getImage(id, 'maxresdefault').catch(() => getImage(id, 'hqdefault'));
    const cols = 84, rows = 32, w = 840, h = 480;
    const sampler = document.createElement('canvas');
    sampler.width = cols; sampler.height = rows;
    const px = sampler.getContext('2d', { willReadFrequently: true });
    if (!px) return null;
    const scale = Math.max(w / img.naturalWidth, h / img.naturalHeight);
    const cropW = w / scale, cropH = h / scale;
    px.imageSmoothingQuality = 'high';
    px.drawImage(img, (img.naturalWidth-cropW)/2, (img.naturalHeight-cropH)/2,
      cropW, cropH, 0, 0, cols, rows);
    const bits = px.getImageData(0, 0, cols, rows).data;
    const canvas = document.createElement('canvas');
    canvas.width = w; canvas.height = h;
    const ctx = canvas.getContext('2d');
    if (!ctx) return null;
    ctx.fillStyle = '#10100f'; ctx.fillRect(0, 0, w, h);
    ctx.font = 'bold 16px "DejaVu Sans Mono", monospace'; ctx.textAlign = 'center';
    ctx.fillStyle = inks[id.charCodeAt(0) % inks.length];
    for (let i = 0; i < cols*rows; i++) {
      const j = i * 4;
      const lum = (bits[j]*.299 + bits[j+1]*.587 + bits[j+2]*.114) / 255;
      const v = Math.pow(Math.max(0, Math.min(1, (lum - .045)*1.18)), .74);
      const ch = ramp[Math.round(v*9)];
      if (ch === ' ') continue;
      if (v >= .55) {
        ctx.globalAlpha = (v-.44)*.32;
        ctx.fillRect((i%cols)*10, Math.floor(i/cols)*15, 10, 15);
      }
      ctx.globalAlpha = .65 + v*.35;
      ctx.fillText(ch, (i % cols)*10+5, Math.floor(i/cols)*15+12);
    }
    return canvas.toDataURL('image/webp', .87);
  }
  function refresh(img) {
    const id = img.dataset.asciiYoutube;
    if (!/^[A-Za-z0-9_-]{11}$/.test(id)) return;
    if (!pending.has(id)) pending.set(id, make(id).catch(() => null));
    pending.get(id).then(src => {
      if (src) { img.src = src; img.dataset.asciiRefreshed = 'true'; }
    });
  }
  const covers = document.querySelectorAll('img[data-ascii-youtube]');
  if (!('IntersectionObserver' in window)) { covers.forEach(refresh); return; }
  const observer = new IntersectionObserver(entries => {
    for (const {target, isIntersecting} of entries) if (isIntersecting) {
      observer.unobserve(target); refresh(target);
    }
  }, {rootMargin: '240px'});
  covers.forEach(img => observer.observe(img));
})();
