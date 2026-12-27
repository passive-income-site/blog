"""Apply reviewed titles and social metadata without changing homepage layout or canonical routes."""
from pathlib import Path
import json,re,html,sys
R=Path(__file__).resolve().parents[1]
rows=json.loads((R/'_data/review/editorial-page-titles.json').read_text());M={x['route']:x for x in rows};BASE='https://allpassive.online'
def e(x):return html.escape(str(x),quote=True)
def repl(s,key,val,prop='name'):
 pattern=r'<meta\s+'+prop+r'="'+re.escape(key)+r'"\s+content="[^"]*"\s*/?>'
 tag=f'<meta {prop}="{key}" content="{e(val)}">'
 if re.search(pattern,s):return re.sub(pattern,lambda x:tag,s,count=1)
 return s.replace('</head>',tag+'</head>',1)
def title(s,label,desc):
 s=re.sub(r'<title>.*?</title>',lambda m:f'<title>{e(label)} | AllPassive</title>',s,count=1,flags=re.S)
 s=repl(s,'description',desc);s=repl(s,'theme-color','#0c1017')
 return s
def social(s,url,seo,desc,image=None):
 s=title(s,seo,desc)
 for k,v in [('og:type','website' if url=='/' or url.endswith('/') or url in ['/field-notes.html','/platforms.html','/earning-guides.html'] else 'article'),('og:site_name','AllPassive'),('og:title',seo),('og:description',desc),('og:url',BASE+url)]:
  s=repl(s,k,v,'property')
 for k,v in [('twitter:card','summary_large_image'),('twitter:title',seo),('twitter:description',desc)]:s=repl(s,k,v)
 if image:
  s=repl(s,'og:image',BASE+image,'property');s=repl(s,'og:image:alt',seo,'property');s=repl(s,'twitter:image',BASE+image);s=repl(s,'twitter:image:alt',seo)
 return s
def figure(path,cap,alt=None):
 return f'<figure class="ae-inline-proof"><a href="{path}"><img src="{path}" alt="{e(alt or cap)}" loading="lazy" decoding="async"></a><figcaption>{e(cap)} <a href="{path}">Open full screen ↗</a></figcaption></figure>'
def apply():
 covers=json.loads((R/'_data/review/card-copy.json').read_text())
 covers={x['path']:'/assets/card-art/'+x['id']+'.webp' for x in covers['stories']}
 socialmap={'/':'/assets/card-art/story-passive.webp','/field-notes.html':'/assets/card-art/story-miner-decision.webp','/platforms.html':'/assets/platform-covers/rollercoin.webp','/passive-loops.html':'/assets/card-art/story-two-loops.webp','/growth-blog.html':'/assets/card-art/story-video.webp','/earning-guides.html':'/assets/card-art/story-two-loops.webp','/guide-rollercoin-rlt.html':'/assets/card-art/story-burning.webp','/guide-check-a-withdrawal.html':'/assets/card-art/story-wallet.webp','/guide-measure-traffic-test.html':'/assets/card-art/story-leadsleap.webp','/growth-voice-before-music.html':'/assets/article-graphics/growth-voice-before-music-graphic.webp','/growth-learn-one-tool.html':'/assets/article-graphics/growth-learn-one-tool-graphic.webp','/rollercoin/one-miner-too-many.html':'/assets/card-art/story-miner-decision.webp'}
 for u,x in M.items():
  if u.startswith('/platform-') or u.endswith('/') and u!='/':continue
  p=R/('index.html' if u=='/' else u.lstrip('/'))
  if not p.is_file():continue
  s=p.read_text()
  if s.startswith('---') and re.search(r'^layout: default$',s[:400],re.M):
   head,sep,body=s[4:].partition('\n---\n')
   if not sep:continue
   def put(k,v):
    nonlocal head
    v=json.dumps(v,ensure_ascii=False)
    if re.search('^'+k+r':.*$',head,re.M):head=re.sub('^'+k+r':.*$',lambda t:k+': '+v,head,flags=re.M)
    else:head+='\n'+k+': '+v
   put('title',x['presentation_title']);put('search_title',x['search_title']);put('description',x['meta_description'])
   if u in covers:put('poster_image',covers[u]);put('social_image',covers[u])
   p.write_text('---\n'+head+'\n---\n'+body)
   continue
  if '<head>' not in s:continue
  t=x['presentation_title'];seo=x['search_title'];desc=x['meta_description']
  if u=='/field-notes.html':seo='AllPassive field notes: online earning experiments';desc='Read my mining, wallet, traffic and publishing experiments with dated source screenshots, platform explanations and actual decisions.'
  # Homepage remains visually identical. Metadata only.
  s=social(s,u,seo,desc,socialmap.get(u))
  if u=='/':p.write_text(s);continue
  if u=='/rollercoin/one-miner-too-many.html':
   # Keep original video cover in player; change editorial/OG/frontmatter only, preserve six anchors.
   s=s.replace('<h1>Why I’m skipping a <em>200 EH/s</em> miner in RollerCoin</h1>','<h1>Why more mining power may not mean <em>more income.</em></h1>')
   s=s.replace('title: "Why I’m skipping a 200 EH/s miner in RollerCoin"','title: '+json.dumps(t,ensure_ascii=False));s=s.replace('poster_image: "/assets/miner-field-note/cover.webp"','poster_image: "/assets/card-art/story-miner-decision.webp"')
   s=s.replace('description: "My Diamond II meter had 41.247 EH/s left. Here are the prize, the pool estimates, my two Doomsicles and what I did instead."','description: '+json.dumps(desc,ensure_ascii=False))
   s=s.replace('width" content="1280"','width" content="960"').replace('height" content="720"','height" content="720"')
   s=s.replace('<p class="intro">Normally I’d go straight for a miner this big.','<p class="intro">RollerCoin is a virtual mining game where miners share pool rewards in a league. Normally I’d go straight for a miner this big.')
   s=s.replace('The prize I was offered. The item panel also says it can’t be sold.','Blacklist prize · 200 EH/s · Can’t be sold.').replace('Shares of my in-game mining power, not shares of a cash payout.','My mining-power allocation · USDT 11%, BNB 89%.').replace('25 ZH/s scenario. The difference is not a guaranteed return from adding 5 ZH/s.','25 ZH/s scenario · changed input and network power.').replace('What the upgrade offered, not what I bought.','Load Efficiency preview · 25 RLT.').replace('One offer bundled 15,000 Freon with miners and other items. It was marked sold out; this is a listing, not a receipt for all my buys.','Store listing · 15,000 Freon with miner and materials · sold out.')
   s=s.replace('<p class="return">','<p class="earlier">New to RollerCoin? <a href="/platform-rollercoin.html">Start with the arcade games, mining pool and withdrawal guide.</a> <a href="https://rollercoin.com/?r=lr91xa72" rel="sponsored nofollow">Open RollerCoin ↗</a> <small>I may benefit if you join through my referral.</small></p><p class="return">')
   p.write_text(s);continue
  if u=='/field-notes.html':
   # Field notes label and layout remain unchanged until chosen homepage redesign. Cards updated by their exact data URLs.
   for card in json.loads((R/'_data/review/card-copy.json').read_text())['stories']:
    z=M.get(card['path']);path=card['path']
    if not z:continue
    pattern=r'(<a[^>]*href="'+re.escape(path)+r'"[^>]*>.*?<h2>)(.*?)(</h2>)'
    s=re.sub(pattern,lambda m:m[1]+e(z['presentation_title'])+m[3],s,count=1,flags=re.S)
   p.write_text(s);continue
  # Static content support pages: title/lead, useful first answer and real evidence, preserving existing IDs and source body.
  s=re.sub(r'<h1(?:\s[^>]*)?>.*?</h1>',lambda m:'<h1>'+e(t)+'</h1>',s,count=1,flags=re.S)
  if 'ap-editorial-guide.css' not in s:s=s.replace('</head>','<link rel="stylesheet" href="/ap-editorial-guide.css?v=20261227"></head>',1)
  s=s.replace('class="ap-edition poster-secondary"','class="ap-edition poster-secondary ae-support"')
  s=s.replace('AllPassive is a record of my own tests. Results are not promised earnings.','AllPassive: practical earning guides and my experiments.').replace('AllPassive collects my own experiments and what I learn from them. The results shown are snapshots, not promised earnings.','AllPassive: practical earning guides and my experiments.')
  if u=='/guide-check-a-withdrawal.html':
   s=s.replace('Keep the dashboard balance, withdrawal request, and wallet receipt separate.','Use three records: the sending request, the coin/network and fees, and the receiving-wallet amount.')
   s=s.replace('I show receiving records from MiningBlocks and a PPC site.','I show a receiving record identifying Mein.PPC. My related MiningBlocks route is separate.')
   s=s.replace('Keep any account or transaction identifiers in your private log.</p>','Keep any account or transaction identifiers in your private log.</p>'+figure('/assets/evidence/incoming-detail.webp','Historic receiving record · Mein.PPC · +0.2844 USDT.'))
  if u=='/guide-measure-traffic-test.html':
   s=s.replace('Give one ad one job, then separate credits, visits, signups, and results.','If you are doing a PTC task, the eligible view and verification are the work. If you are buying ads, first choose the result your own campaign should deliver, then compare delivery with the destination report.')
   s=s.replace('Make sure both sites allow that placement.</p>','Make sure both sites allow the placement. PTC pays the viewer for a qualifying action; PTP credits a link owner for a qualifying visit; in PPC the advertiser pays for valid clicks. A signup is a separate conversion.</p>'+figure('/assets/evidence/ad.webp','My earlier MiningBlocks ad report · 6,692 reported views.'))
   s=s.replace('Otherwise leave the signup source unknown.</p>','Otherwise leave the signup source unknown.</p>'+figure('/assets/evidence/credits.webp','Historical LeadsLeap Credit Ads · account and individual ad visit counters.'))
  if u=='/guide-rollercoin-rlt.html':
   s=s.replace('</section><section class="guide-step">',figure('/assets/evidence/review-rollercoin-miner-card.webp','Official Radiant Core shop example · miner power, bonus, asking price.')+'</section><section class="guide-step">',1)
  if u=='/growth-blog.html':
   s=s.replace('</header>','<p><a href="/rollercoin/one-miner-too-many.html">Read my most recent RollerCoin case</a> and <a href="https://www.youtube.com/watch?v=ZK4ypfYBSHc">watch the actual four-minute walkthrough</a>. For daily creative work, editing and building on Linux, read <a href="https://betweenthetabsjournal.substack.com/">Between the Tabs</a>.</p></header>',1)
  if u=='/passive-loops.html':
   s=s.replace('</header>','<p>An internal game balance can pay for gear or an ad. Supported crypto goes through its own withdrawal and receiving record. A paid-to-click viewer earns for an eligible view under the task rules; the advertiser measures destination outcomes separately.</p></header>',1)
  p.write_text(s)
if __name__=='__main__':apply()
