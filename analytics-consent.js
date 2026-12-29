/* AllPassive GA4: opt-in measurement only; no ad personalization. */
(() => {
  'use strict';
  const id = 'G-3H5SNJDK1C', key = 'allpassive-analytics-v1';
  if (document.getElementById('ap-analytics-settings')) return;
  let choice = null, loaded = false;
  try { choice = localStorage.getItem(key); } catch (_) {}
  const gpc = navigator.globalPrivacyControl === true;
  if (gpc) choice = 'no';
  const remember = value => { choice = value; try { localStorage.setItem(key, value); } catch (_) {} };
  const cleanURL = (raw, campaign = false) => {
    if (!raw) return '';
    try {
      const u = new URL(raw); const clean = new URL(u.origin + u.pathname);
      if (campaign) for (const name of ['utm_source','utm_medium','utm_campaign','utm_content','utm_term']) {
        const value = u.searchParams.get(name);
        if (value && /^[a-z0-9_.~-]{1,100}$/i.test(value)) clean.searchParams.set(name, value);
      }
      return clean.href;
    } catch (_) { return ''; }
  };
  function start() {
    if (loaded || choice !== 'yes' || gpc || !['allpassive.online','www.allpassive.online'].includes(location.hostname)) return;
    loaded = true;
    window.dataLayer = window.dataLayer || [];
    window.gtag = function(){ window.dataLayer.push(arguments); };
    gtag('consent','default',{analytics_storage:'granted', ad_storage:'denied',ad_user_data:'denied',ad_personalization:'denied'});
    gtag('js', new Date());
    gtag('config', id, {allow_google_signals:false,allow_ad_personalization_signals:false, page_location:cleanURL(location.href,true),page_referrer:cleanURL(document.referrer)});
    const tag = document.createElement('script'); tag.async = true;
    tag.src = 'https://www.googletagmanager.com/gtag/js?id=' + id;
    document.head.append(tag);
  }
  function revoke() {
    if (!loaded) return;
    // Prevent future hits and remove first-party GA cookies on the host.
    window['ga-disable-' + id] = true;
    gtag('consent','update',{analytics_storage:'denied',ad_storage:'denied',ad_user_data:'denied',ad_personalization:'denied'});
    for (const part of document.cookie.split(';')) {
      const name = part.split('=')[0].trim();
      if (!/^_ga(?:_|$)/.test(name)) continue;
      for (const domain of ['', '; domain=' + location.hostname, '; domain=.allpassive.online']) {
        document.cookie = name + '=; Max-Age=0; path=/' + domain;
      }
    }
    location.reload();
  }
  const panel = document.createElement('section');
  panel.id = 'ap-analytics-notice'; panel.hidden = true;
  panel.setAttribute('role','region'); panel.setAttribute('aria-label','Optional website analytics');
  panel.innerHTML = '<div><strong>Help me understand what is useful.</strong><p>Optional analytics show which guides people read and which links they click. No advertising tracking. <a href="/privacy/">Privacy details</a>.</p><p class="ap-analytics-note" hidden></p></div><div class="ap-analytics-actions"><button type="button" data-choice="no">Decline</button><button type="button" data-choice="yes">Allow analytics</button></div>';
  const settings = document.createElement('button'); settings.id = 'ap-analytics-settings';
  settings.type = 'button'; settings.textContent = 'Privacy & analytics'; settings.setAttribute('aria-controls',panel.id);
  settings.setAttribute('aria-expanded','false');
  const footer = document.querySelector('footer') || document.body;
  const wrap = document.createElement('div'); wrap.className = 'ap-analytics-footer'; wrap.append(settings);
  footer.append(wrap); document.body.append(panel);
  function open() {
    const note = panel.querySelector('.ap-analytics-note');
    note.textContent = gpc ? 'Your browser privacy preference is respected. Analytics are disabled.' :
      choice === 'yes' ? 'Analytics are currently allowed.' : choice === 'no' ? 'Analytics are currently declined.' : '';
    note.hidden = !note.textContent;
    panel.querySelector('[data-choice="yes"]').disabled = gpc;
    panel.hidden = false; settings.setAttribute('aria-expanded','true');
  }
  function hide() { panel.hidden = true; settings.setAttribute('aria-expanded','false'); }
  settings.addEventListener('click', () => panel.hidden ? open() : hide());
  panel.addEventListener('click', ev => {
    const btn = ev.target.closest('button[data-choice]');
    if (!btn) return;
    const value = btn.dataset.choice;
    if (value === 'yes' && gpc) return;
    remember(value); hide();
    if (value === 'yes') start(); else revoke();
  });
  if (choice === 'yes') start(); else if (!choice) open();
  document.addEventListener('click', ev => {
    if (!loaded || choice !== 'yes' || gpc || typeof window.gtag !== 'function') return;
    const a = ev.target.closest && ev.target.closest('a[href]');
    if (!a) return;
    let target;
    try { target = new URL(a.href,location.origin); } catch (_) { return; }
    if (!/^https?:$/.test(target.protocol) || target.origin === location.origin) return;
    if (!a.relList.contains('sponsored')) return;
    gtag('event','referral_click',{link_domain:target.hostname,link_url:cleanURL(target.href),page_location:cleanURL(location.href,true)});
  }, true);
})();
