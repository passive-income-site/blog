"""Generate tracked, Jekyll-native pages from reviewed content. No network, no account access."""
from pathlib import Path
import json,re,html,sys,struct,subprocess,os
PAGES_ONLY = "--pages-only" in sys.argv
if not PAGES_ONLY:
 from PIL import Image,ImageOps,ImageFont,ImageDraw
R=Path(__file__).resolve().parents[1]
BASE='https://allpassive.online'
data=json.loads((R/'_data/review/guides.json').read_text())
D={g['id']:g for g in data}
def e(s):return html.escape(str(s),quote=True)
def asset(v):
 if not v:return None
 return v if v.startswith('/') else '/assets/evidence/'+v
def url(id):return '/platform-'+id+'.html'
def h(s):return e(s)
def meta(path,title,desc,kind='Article',image=None):
 schema={"@context":"https://schema.org","@type":kind,"headline" if kind=='Article' else "name":title,"description":desc,"url":BASE+path,"inLanguage":"en","dateModified":"2026-12-25","publisher":{"@type":"Organization","name":"AllPassive","url":BASE+"/"}}
 if image:schema['image']=BASE+image
 return f'''<head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{e(title)} | AllPassive</title><meta name="description" content="{e(desc)}"><link rel="canonical" href="{BASE+path}"><meta name="theme-color" content="#0c1017"><link rel="icon" href="/favicon.png" type="image/png" sizes="96x96"><link rel="apple-touch-icon" href="/apple-touch-icon.png"><meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}">{f'<meta property="og:image" content="{BASE+image}">' if image else ''}<script type="application/ld+json" id="allpassive-structured-data">{json.dumps(schema,ensure_ascii=False).replace("</","<\\/")}</script><link rel="stylesheet" href="/atlas-shell.css?v=20261225"><link rel="stylesheet" href="/ap-dark-review.css?v=20261225">{'<script defer src="/ap-review.js?v=20261225"></script>' if path=='/' else ''}</head>'''
nav="{% include atlas-shell.html part='head' %}"
foot="{% include atlas-shell.html part='foot' %}"
def front(path,title):
 return f"---\nlayout: null\npermalink: {path}\nsitemap: true\ntitle: {json.dumps(title,ensure_ascii=False)}\ndate: 2026-12-25\n---\n"
def card(g):
 mark=f'<img src="{e(g["mark"])}" width="38" height="30" alt="" loading="lazy">' if g.get('mark') else ''
 path='/assets/platform-covers/'+g['id']+'.webp'
 return f'''<a class="r-card" data-card data-group="{e(g['group'])}" data-search="{e(' '.join([g['name'],g['type'],g['intro'],g['earned']]))}" style="--card-accent:{e(g['accent'])}" href="{url(g['id'])}"><img src="{path}" width="960" height="540" alt="{e(g['name']+' — '+g['type']+' — '+g['hook']+'; editorial guide cover')}" loading="lazy"><div class="r-card-body"><span class="r-card-type">{e(g['type'])}</span><div class="r-card-name">{mark}{e(g['name'])}</div><p>{e(g.get('card_intro',g['intro'].split('. ')[0])+('.' if not g.get('card_intro') else ''))}</p><div class="r-card-result">{e(g.get('card_reward',g['earned']))}</div></div></a>'''
def wrap_words(draw,txt,fo,width,max_lines=4):
 out=[];cur=''
 for word in txt.split():
  trial=(cur+' '+word).strip()
  if draw.textlength(trial,font=fo)<=width:cur=trial
  else:out.append(cur);cur=word
 if cur:out.append(cur)
 if len(out)>max_lines:raise ValueError(('cover hook exceeds max lines',txt,out))
 return out
fdir=Path(os.environ.get('AP_COVER_FONT_DIR','/usr/share/fonts/truetype/artifacts'))
def font(name,size):return ImageFont.truetype(str(fdir/name),size)
bold='space-grotesk/SpaceGrotesk_700Bold.ttf';mono='dm-mono/DMMono_400Regular.ttf';display='barlow-condensed/BarlowCondensed_700Bold.ttf'
if not PAGES_ONLY:
 for g in data:
  if g.get('custom_cover'):continue
  ac=g['accent'];kind=g['group']; name=g['name']; hook=g['hook'];im=Image.new('RGB',(960,540),'#101721');d=ImageDraw.Draw(im)
  src=Image.open(R/asset(g['cover']).lstrip('/')).convert('RGB')
  # Tailor artwork to the kind of platform rather than forcing every UI into the same crop.
  if kind=='games':
   # Game visuals fill the right 56%, preserving source pixels behind the typed title block.
   p=ImageOps.fit(src,(570,486),Image.Resampling.LANCZOS,centering=(.52,.48))
   im.paste(p,(390,15))
   for x in range(390,550):
    alpha=(550-x)/160
    for y in range(15,501):
     rgb=im.getpixel((x,y));im.putpixel((x,y),tuple(int(v*(1-alpha)+b*alpha) for v,b in zip(rgb,(16,23,33))))
   d=ImageDraw.Draw(im);d.rectangle((0,0,960,8),fill=ac)
   d.text((34,45),g['type'].upper(),font=font(mono,20),fill=ac)
   d.text((34,94),name,font=font(bold,43),fill='#f6f8fe')
   yy=172
   for line in wrap_words(d,hook,font(display,57),385,5):d.text((34,yy),line,font=font(display,57),fill=ac);yy+=62
   d.rounded_rectangle((34,418,306,463),radius=8,fill='#222d3c');d.text((48,431),'GAME GUIDE • GET STARTED',font=font(mono,15),fill='#e0e9f0')
  elif kind=='traffic':
   # Traffic is a process. Show the actual report as a horizontal excerpt beneath the question.
   d.rectangle((0,0,8,540),fill=ac);d.text((32,26),g['type'].upper(),font=font(mono,19),fill=ac)
   d.text((32,72),name,font=font(bold,42),fill='#f6f8fe')
   yy=133
   for line in wrap_words(d,hook,font(display,52),880,3):d.text((32,yy),line,font=font(display,52),fill=ac);yy+=55
   if g['id']=='ptp-history':
    # Labelled original diagram instead of an unrelated screenshot as a hero.
    for n,(label,sub) in enumerate([('DISPLAY','Impression'),('ARRIVAL','Valid visit'),('REWARD','Eligible credit')]):
     x=34+n*302;d.rounded_rectangle((x,288,x+273,423),radius=7,fill='#192b3a',outline='#536477',width=2);d.text((x+18,309),label,font=font(mono,20),fill=ac);d.text((x+18,350),sub,font=font(bold,28),fill='#f0f5ff')
     if n<2:d.text((x+279,338),'→',font=font(bold,28),fill=ac)
    d.text((34,456),'MODEL OF A PTP ROUTE • EACH SERVICE HAS RULES',font=font(mono,16),fill='#c6d4df')
   else:
    maxw,maxh=892,max(155,480-yy-10);p=ImageOps.contain(src,(maxw,maxh),Image.Resampling.LANCZOS)
    d.rounded_rectangle((33,yy+7,925,480),radius=7,fill='#263244',outline='#344255',width=2);im.paste(p,(33+(892-p.width)//2,yy+7+(480-yy-7-p.height)//2));d=ImageDraw.Draw(im)
  elif kind=='writing':
   # Publications look like publications: a source article/tip excerpt on a bright paper window.
   d.rectangle((25,28,370,480),fill='#192334');d.rectangle((25,28,370,36),fill=ac)
   d.text((47,59),g['type'].upper(),font=font(mono,16),fill=ac)
   y=115
   for line in wrap_words(d,name,font(bold,37),300,2):d.text((47,y),line,font=font(bold,37),fill='#f6f8fe');y+=48
   y+=22
   for line in wrap_words(d,hook,font(display,50),300,5):d.text((47,y),line,font=font(display,50),fill=ac);y+=51
   d.rounded_rectangle((392,56,940,462),radius=8,fill='#edf2f7')
   d.rectangle((392,56,940,89),fill='#243747');d.text((410,65),'ARTICLE / TIP / COMMUNITY',font=font(mono,15),fill='#edf2f7')
   p=ImageOps.contain(src,(516,344),Image.Resampling.LANCZOS);im.paste(p,(408+(516-p.width)//2,103+(344-p.height)//2))
   d=ImageDraw.Draw(im)
  else:
   # Task and wallet cards are evidence led: highlight the true interface and a memorable question.
   d.rectangle((0,0,960,10),fill=ac);d.text((34,30),g['type'].upper(),font=font(mono,19),fill=ac)
   d.text((34,77),name,font=font(bold,46),fill='#f6f8fe')
   yy=147
   for line in wrap_words(d,hook,font(display,58),410,5):d.text((34,yy),line,font=font(display,58),fill=ac);yy+=61
   d.rounded_rectangle((464,30,938,481),radius=8,fill='#1c2a3a',outline=ac,width=2)
   d.text((482,52),'THIS IS THE ACTUAL SCREEN',font=font(mono,15),fill=ac)
   p=ImageOps.contain(src,(446,364),Image.Resampling.LANCZOS);im.paste(p,(478+(446-p.width)//2,92+(364-p.height)//2))
   d=ImageDraw.Draw(im)
  d.rectangle((0,503,960,540),fill='#0b1119')
  d.text((30,513),'ALLPASSIVE  /  PLATFORM GUIDE',font=font(mono,16),fill='#e1e8f1')
  d.polygon([(900,514),(923,514),(914,506),(920,500),(937,516),(920,533),(914,527),(923,520),(900,520)],fill=ac)
  im.save(R/'assets/platform-covers'/f"{g['id']}.webp",quality=91,method=6)
# Recover original referal URLs and existing IDs directly from baseline snapshot.
old=json.loads((R/'_data/review/legacy.json').read_text())
def dimensions(path):
 b=path.read_bytes()
 if b.startswith(b"\x89PNG\r\n\x1a\n"):return struct.unpack(">II",b[16:24])
 if b[:4]==b"RIFF" and b[8:12]==b"WEBP":
  pos=12
  while pos+8<len(b):
   typ=b[pos:pos+4];length=int.from_bytes(b[pos+4:pos+8],"little");x=b[pos+8:pos+8+length]
   if typ==b"VP8X":return (int.from_bytes(x[4:7],"little")+1,int.from_bytes(x[7:10],"little")+1)
   if typ==b"VP8L" and x[0]==47:
    bits=int.from_bytes(x[1:5],"little");return ((bits&16383)+1,((bits>>14)&16383)+1)
   if typ==b"VP8 " and x[3:6]==b"\x9d\x01\x2a":
    w,h=struct.unpack("<HH",x[6:10]);return (w&16383,h&16383)
   pos+=8+length+(length%2)
 if b.startswith(b"\xff\xd8"):
  pos=2
  while pos+4<len(b):
   if b[pos]!=255:pos+=1;continue
   while pos<len(b) and b[pos]==255:pos+=1
   m=b[pos];pos+=1
   if m in (0xD8,0xD9):continue
   length=int.from_bytes(b[pos:pos+2],"big")
   if m in (0xC0,0xC1,0xC2,0xC3,0xC5,0xC6,0xC7,0xC9,0xCA,0xCB,0xCD,0xCE,0xCF):
    h,w=struct.unpack(">HH",b[pos+3:pos+7]);return w,h
   if length<2:break
   pos+=length
 if not PAGES_ONLY:return Image.open(path).size
 return (1,1)
def wide_image(img):
 if not img:return False
 w,h=dimensions(R/asset(img).lstrip("/"));return bool(h and w/h>2.4)
colors=['#69e9d9','#f9db38','#ff92aa','#9cbbff']
dest_labels={'satoflow':'Visit my SatoFlow PTP link','publish0x':'Open my Publish0x article','leadsleap':'Open LeadsLeap','binance':'Open Binance with my referral'}
for g in data:
 id=g['id'];title=g['title'];path=url(id);cover='/assets/platform-covers/'+id+'.webp';desc=g['intro'][:230];s=front(path,title)+'<!doctype html><html lang="en">'+meta(path,title,desc,image=cover)+f'<body class="ap-edition r-edition"><a class="ap-skip" href="#ap-main">Skip to guide</a>{nav}<main class="ap-review r-guide" id="ap-main" style="--rv-accent:{e(g["accent"])}">'
 s+=f'<nav class="r-breadcrumb" aria-label="Breadcrumb"><a href="/">Home</a><span>/</span><a href="/#map">{e(g["type"])}</a><span>/</span><span>{e(g["name"])}</span></nav>'
 # Anchor aliases preserve old deep links.
 alias=[v for v in old[id]['ids'] if v not in ['allpassive-structured-data','guide','main','hero-title','ap-article-title','payout','sources','links','referral','earlier-reading','next-reading']]
 hero_url=asset(g.get('hero_image',g['cover']));hero_cap=g.get('hero_caption',g['story'][0][3]);main_title=e(title);parts=title.split(': ',1);main_title=(f'<span class="bright">{e(parts[0])}:</span> {e(parts[1])}') if len(parts)==2 else main_title
 s+=f'<header class="r-guide-hero" id="guide"><div><p class="r-guide-brand">{f"<img src={json.dumps(g['mark'])} alt=\"\">" if g.get("mark") else ""}{e(g["name"])} / {e(g["type"])}</p><h1 id="ap-article-title">{main_title}</h1><p>{e(g["intro"])}</p></div><figure><a class="image-wrap" href="{e(hero_url)}" aria-label="Open the source image full size"><img src="{e(hero_url)}" alt="{e(hero_cap)}" decoding="async"></a><figcaption>{e(hero_cap)} • Open full size ↗</figcaption></figure></header>'
 s+=f'<section class="r-fact-overview" aria-label="Start here"><div><h2>What you need</h2><p>{e(g["start"])}</p></div><div><h2>What you get</h2><p>{e(g["earned"])}</p></div></section>'
 s+=f'<div class="r-section-title"><h2>How the <span class="bright">system works.</span></h2></div><div class="r-routeflow" aria-label="The path from activity to reward">'+''.join(f'<div><span>{n:02d}</span><b>{e(step)}</b></div>' for n,step in enumerate(g['route'],1))+'</div>'
 s+='<nav class="r-steps-nav" aria-label="Guide sections">'+''.join(f'<a href="#step-{n}"><span>{n:02d}</span>{e(step[0])}</a>' for n,step in enumerate(g['story'],1))+'<a href="#payout"><span>↳</span>Payment options</a></nav>'
 for n,step in enumerate(g['story'],1):
  heading,body,img,caption,callouts,*box=step
  old_alias=[]
  # Translate old anchor names close to the corresponding new step.
  old_alias=alias[(n-1)::len(g['story'])]
  s+=''.join(f'<span class="r-anchor" id="{e(v)}"></span>' for v in old_alias)
  wide=wide_image(img)
  s+=f'<section class="r-step" id="step-{n}" aria-labelledby="step-heading-{n}"><div class="r-step-heading"><span>{n:02d}</span><h2 id="step-heading-{n}">{e(heading)}</h2></div><div class="r-step-grid{" wide-shot" if wide else "" if img else " no-shot"}">'
  if img:
   u=asset(img)
   s+=f'<figure class="r-shot"><a class="image-wrap" href="{e(u)}" aria-label="Open full-size {e(caption)}"><img src="{e(u)}" alt="{e(caption)}" loading="lazy" decoding="async">'
   for i,b in enumerate(box[0] if box else []):
    num,x,y,w,ht=b;s+=f'<span class="r-annotation" style="--marker:{colors[i%4]};left:{x}%;top:{y}%;width:{w}%;height:{ht}%"><b>{num}</b></span>'
   s+=f'</a><figcaption class="r-shot-caption">{e(caption)} <span>Open full screen ↗</span></figcaption></figure>'
  s+=f'<div class="r-step-text"><p>{e(body)}</p>'
  if callouts:
   s+='<ol class="r-callouts">'+''.join(f'<li><b style="--marker:{colors[i%4]}">{i+1}</b><span>{e(x)}</span></li>' for i,x in enumerate(callouts))+'</ol>'
  if not img:s+=f'<div class="r-unavailable">Evidence: {e(caption)}</div>'
  s+='</div></div></section>'
 s+=f'<section class="r-payment" id="payout"><h2>Payment options &amp; limits</h2><dl>'+''.join(f'<div><dt>{e(k)}</dt><dd>{e(v)}</dd></div>' for k,v in g['facts'])+'</dl></section>'
 refs=old[id]['refs']
 if refs:
  s+='<section class="r-ref" id="referral" aria-label="Optional links"><h2>Try the platform</h2>'
  for j,(href,oldlabel) in enumerate(refs.items()):
   name=dest_labels.get(id,'Open '+g['name']) if not j else oldlabel
   if id=='satoflow':name='Visit the sponsored SatoFlow surf link'
   s+=f'<a class="r-btn" href="{e(href)}" rel="sponsored nofollow noopener">{e(name)} ↗</a>'
   if id=='satoflow':s+='<small>This is a paid-to-promote visit link, not a registration link. An eligible visit can credit my account, even if you do not sign up. Use the neutral homepage in the sources if you only want to read about SatoFlow.</small>'
  if id!='satoflow':s+='<small>Some links are referrals. I may get a reward if you join through them.</small>'
  s+='</section>'
 else:s+='<span class="r-anchor" id="referral"></span>'
 s+=f'<section class="r-sources" id="sources"><span class="r-anchor" id="links"></span><span class="r-anchor" id="earlier-reading"></span><h2>Read the sources</h2><ul>'+''.join(f'<li><a href="{e(x)}">{e(k)} ↗</a></li>' for k,x in g['links'])+'</ul></section>'
 s+=f'<section class="r-related" id="next-reading"><h2>Try the next step:</h2><a href="{e(g["next"][0])}">{e(g["next"][1])} →</a><a href="/#map">Explore more platforms</a></section></main>{foot}</body></html>'
 (R/path.lstrip('/')).write_text(s)
# Homepage. All cards are standard hrefs and remain visible without JS.
title='AllPassive: practical guides to earning online'
desc='Explore real examples of crypto games, paid tasks, traffic, publishing and small-payment wallets. Find the platform and earning route that fits what you want to do.'
s=front('/',title)+'<!doctype html><html lang="en">'+meta('/',title,desc,'WebSite','/assets/platform-covers/subterra.webp')+f'<body class="ap-edition r-edition"><a class="ap-skip" href="#ap-main">Skip to content</a>{nav}<main class="ap-review" id="ap-main">'
s+='''<header class="r-home-hero"><div><p class="r-kicker">Explore by activity</p><h1>Where can you<br><span class="bright">earn online?</span></h1><p class="deck">Play a mining game, complete paid tasks, send traffic or publish a useful article. Pick something you want to try and see what it takes to earn.</p><div class="r-btn-row"><a class="r-btn" href="#map">Explore platforms →</a><a class="r-btn secondary" href="#systems">See how they connect</a></div></div><a class="r-showcase" href="/platform-subterra.html"><img src="/assets/evidence/field-5a9ba48e5fddb64a.jpg" alt="Subterra official public mine with quests, play and season pass signs" width="643" height="359"><div class="r-showcase-caption"><img class="mark" src="/assets/evidence/field-8d4ea041f9fe81cc.jpg" alt=""><div><h2>Subterra</h2><p>Get a Copper Miner. Choose what it mines.</p></div><span class="jump">Game guide →</span></div></a></header>
<nav class="r-modes" aria-label="Explore mode"><a href="#map" data-mode="beginner" aria-current="true">Beginner guide</a><a href="#systems" data-mode="advanced" aria-current="false">Advanced systems</a></nav>
<section id="map" data-panel="beginner"><div class="r-section-title"><h2>Platforms <span class="bright">by activity.</span></h2><a href="/platforms.html">Directory →</a></div><div class="r-filter" aria-label="Filter platforms"><button type="button" data-filter="all" aria-pressed="true">All platforms</button><button type="button" data-filter="games" aria-pressed="false">Mining games</button><button type="button" data-filter="tasks" aria-pressed="false">Paid tasks</button><button type="button" data-filter="traffic" aria-pressed="false">Traffic</button><button type="button" data-filter="writing" aria-pressed="false">Blogging</button><button type="button" data-filter="wallets" aria-pressed="false">Wallets</button><label for="platform-search" class="ap-skip">Search platforms</label><input id="platform-search" placeholder="Search platforms…" type="search"></div><p id="filter-status" role="status" class="r-status">15 guides</p><div class="r-grid" id="guides">'''
for g in sorted(data,key=lambda g: ['miningblocks','rollercoin','subterra','beefarm','faucetpay','dutchycorp','mein-ppc','publish0x','satoflow','zerads','leadsleap','binance','hive','steem','ptp-history'].index(g['id'])):
 s+=card(g)
s+='''</div></section><div class="r-anchor" id="beginner-panel"></div>
<section id="systems" data-panel="advanced"><span class="r-anchor" id="advanced-panel"></span><div class="r-section-title"><h2>How the platforms <span class="bright">connect.</span></h2><a href="/passive-loops.html">Read both loops →</a></div><p class="r-status">Game currencies, crypto payments, ad delivery and human readers go to different places. Open any labeled node for the relevant guide.</p><div class="r-system">'''
def lane(label,c,nodes,ident):
 return f'<div class="r-lane" id="{ident}" style="--path:{c}"><p class="r-lane-title">{e(label)}</p>'+('<span class="connector" aria-hidden="true">→</span>'.join(f'<a class="r-node" href="{e(u)}"><strong>{e(t)}</strong><small>{e(d)}</small></a>' for t,d,u in nodes))+'</div>'
s+=lane("01 / Game currency","#69e9d9",[('MiningBlocks','Tasks and possible item rewards',url('miningblocks')),('Miner','If acquired, list for Blocks','/earning/miningblocks-tasks-boxes-marketplace.html'),('Blocks','If sold: use for game items or ads','/passive-loops.html')],'case-ads')
s+=lane("02 / Historic crypto payment","#f9db38",[('Mein.PPC','Actual sender',url('mein-ppc')),('0.2844 USDT','Historic receiving record','/earning/faucetpay-dutchycorp-payout-route.html'),('FaucetPay','Micro wallet',url('faucetpay'))],'case-wallet')
s+=lane("03 / Publishing and audience","#ff92aa",[('YouTube','Actual game walkthrough','https://youtu.be/dvf2df40z-Q'),('One useful question','What did the task or item do?','/earning/miningblocks-tasks-boxes-marketplace.html'),('AllPassive','Written guide','/field-notes.html')],'case-publishing')
s+=lane("04 / Eligible traffic","#93adff",[('Allowed source','Check both services’ traffic rules',url('satoflow')+'#sources'),('SatoFlow','Only permitted direct human visits',url('satoflow')),('FaucetPay','100 sats posted minimum; personal receipt not recorded',url('faucetpay'))],'traffic-route')
s+=lane("05 / Choose a coin pool","#78e7ad",[('Subterra','Free miner starts in SUBT',url('subterra')),('Coin pool','Switch from SUBT to eligible coin',url('subterra')+'#payout'),('Possible wallet route','Match the receiving method and amount',url('faucetpay'))],'pool-route')
s+=lane("06 / Optional compatible transfer", "#f9d688",[('FaucetPay','Existing supported balance',url('faucetpay')),('Same coin + network','Check current fee, destination minimum, memo',url('binance')+'#payout'),('Binance','Possible destination; eligibility required',url('binance'))],'destination-route')
s+='''</div><p class="r-status">These are documented or example routes, not a promise of income. A historical receipt is identified by its named sender.</p></section>
<section id="fieldnotes"><div class="r-section-title"><h2>Experiments <span class="bright">worth reading.</span></h2><a href="/field-notes.html">All field notes →</a></div><div class="r-article-grid">'''
articles=[('/rollercoin/one-miner-too-many.html','/assets/miner-field-note/cover.webp','ROLLERCOIN','200 EH/s on offer. Only 41 left in my league.','The prize, my live league meter and two BNB estimates that changed my mind.'),('/earning/miningblocks-tasks-boxes-marketplace.html','/assets/evidence/market.webp','MININGBLOCKS • GAME GUIDE','What happens when you get a miner?','The task list, box rewards, and how I choose to keep or list a miner.'),('/earning/faucetpay-dutchycorp-payout-route.html','/assets/evidence/incoming-detail.webp','FAUCETPAY • PAYMENT','Who sent the 0.2844 USDT?','Read the named receiving record rather than an estimate.')]
for u,img,typ,heading,sub in articles:s+=f'<a class="r-card" href="{u}"><img src="{img}" alt="{e(heading)}" loading="lazy"><div class="r-card-body"><span class="r-card-type">{typ}</span><h3>{e(heading)}</h3><p>{e(sub)}</p></div></a>'
s+='</div></section></main>'+foot+'</body></html>'
(R/'index.html').write_text(s)
print('generated',len(data),'platform pages' + ('' if PAGES_ONLY else ' and covers'))

# Apply selected card layout after regenerating pages.
from apply_card_redesign import apply as apply_cards
print(apply_cards(R))
