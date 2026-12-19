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
