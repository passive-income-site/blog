"""Article-first AllPassive guide generator. Reads genuine evidence, curated updated roles and exact preserved URLs.
Run from the release tree. Never rewrites the homepage or navigation."""
import html,json,re,struct,sys
from pathlib import Path
R=Path(__file__).resolve().parents[1]
BASE='https://allpassive.online'
G={g['id']:g for g in json.loads((R/'_data/review/guides.json').read_text())}
EDIT=json.loads((R/'_data/review/editorial-guide-content.json').read_text())
OLD=json.loads((R/'_data/review/legacy.json').read_text())
def e(s):return html.escape(str(s),quote=True)
def asset(x):return x if x.startswith('/') else '/assets/evidence/'+x
def scalar(s):return json.dumps(s,ensure_ascii=False)
def update(g):
 id=g['id'];ss=g['story'];f=g['facts'];l=g['links']
 def step(i,body=None,img=None,caption=None,callouts=None):
  if body:ss[i][1]=body
  if img:ss[i][2]=img
  if caption:ss[i][3]=caption
  if callouts is not None:ss[i][4]=callouts
 def facts(k,v):
  for a in f:
   if a[0]==k:a[1]=v;return
  f.append([k,v])
 def src(k,u):
  if not any(x[1]==u for x in l):l.append([k,u])
 if id=='rollercoin':
  step(0,"Flappy Rocket is an obstacle-dodging arcade game. Playing and winning eligible rounds adds temporary power; the reward legend also includes parts, battery, RLT or other game rewards. You are building power in a virtual mining game, not mining on your own GPU.")
  step(3,"Use My Power → Edit My Power to allocate power to the coins available in your league. Shares total 100%. RollerCoin's official help describes a 12-hour wait before another redistribution. League pool rewards are proportional to relative power, on the game’s approximately ten-minute reward interval. The pie allocates power, not dollars.")
  facts('Reward schedule','Official basics: league pool rewards approximately every 10 minutes, relative to your share of league/pool power; Split Power changes have a 12-hour cooldown.')
  facts('Game currencies','RLT is the marketplace/game currency and RST is for eligible in-game events. Neither is an ordinary external withdrawal coin.')
  ss.append(['Decide with the league meter and the Freon station','My recent screen showed 758.753 of 800 EH/s with 41.247 EH/s room before the next league. A proposed 200 EH/s miner is a decision about the whole rig and bonuses. Separate example: 450 EH/s base × 1.78 = 801 EH/s. The 801 was a simulator example, not my account reading. Later I bought store sales for around 100,000 Freon by my count; the station showed 50,000/50,000 loaded and 135,963.66 in reserve. Read the full video-linked experiment for the separate dates.','/assets/miner-field-note/league-meter.webp','My Diamond II league progress meter.',['758.753 / 800 EH/s','41.247 EH/s remaining','Watch the decision and follow-up in the linked experiment.']])
  src('What I skipped and my Freon update','/rollercoin/one-miner-too-many.html#freon-update')
 if id=='miningblocks':
  step(0,"The official introduction describes the starter equipment: activate space, a power supply and the free starter miner, then choose a pool. Every 30 minutes pools compete for a block; the winning pool distributes rewards by member contribution. The dashboard below is my later setup rather than a first-run screen; it shows where the rig and balances live.")
  step(5,"Blocks can be used for marketplace equipment or ad delivery. My older example was about 0.2 Blocks per 1,000 ad views. The campaign screenshot records 6,692 reported views. For a viewer’s paid ad task, the specified view and verification can qualify for a reward; for my advertiser campaign, I separately check destination traffic.")
 if id=='subterra':
  step(0,"Hit rocks 15 times, claim the SUBT faucet once, win three minigames and watch three eligible ads. After all four, the published guide places a free Copper Miner in the SUBT pool. Four additional tasks within the next 48 hours can earn a second free Copper Miner.")
  step(1,"The starter Copper Miner begins in SUBT, which buys game equipment. In the Mining Room, select another supported pool if you want an eligible crypto balance. Place further miners obtained from the Forge. The official guide describes rewards from chosen pools by relative mining power at a one-minute interval.")
  step(4,"In Wallet, the official FAQ describes FaucetPay starting around US$0.02 equivalent for LTC, SOL, XRP, DOGE and TRX. The manual direct route is around US$1 equivalent on LTC, SOL, XRP and DOGE, with at least 1.5 XRP or 60 DOGE for those coins, and a 2% fee.")
  facts('Direct wallet','Around US$1 equivalent (LTC, SOL, XRP, DOGE); at least 1.5 XRP or 60 DOGE when applicable. Manual; 2% fee. Check live form.')
  facts('Start free','First four tasks award a Copper Miner; four additional tasks within the next 48 hours award a second free Copper Miner per the official guide.')
 if id=='beefarm':
  step(0,"Open Hive and choose Edit to position shelves; assign bees to their slots. The guest room has one demo bee, while the guest inventory lists empty assets. Read your actual inventory before buying anything.")
  step(1,"The guest My Hive panel shows one active demo Worker making 2,100 honey/day base, separately from shelf, booster and beekeeper additions. Official Help says honey auto-collects at 100% even with the game closed. At the posted 293,000 honey/USDT rate, 2,100 honey represents about 0.00717 USDT in conversion value per day if continuously accrued.")
  step(4,"Honey Orbit and Flappy Bee are games listed in the guest menu. Their posted prize ranges are 30–120 and 20–120 honey per won round. Pick a game and check its reward conditions before playing.")
  step(7,"Open Bank → Take Down to request USDT to a FaucetPay account. The guest form shows a 0.01 USDT withdrawal minimum; the separate conversion step starts at 5,000 honey.")
  step(8,"Enter the FaucetPay email or username associated with your receiving account. The public form lists at most three different destinations per game account.")
  facts('Guest production example','2,100 honey/day from one demo Worker, shelves/boosters/beekeeper +0. At the posted rate, 2,100 ÷ 293,000 ≈ 0.00717 USDT conversion value per day if continuously accrued.')
  facts('Withdrawal minimum','Bank → Take Down: 0.01 USDT to FaucetPay email or username.')
  facts('Account condition','A separate publisher reported a 0.05 USDT free cap and a 0.5 USDT deposit gate. This is one account report; the current guest Bank does not establish this as universal. I am not depositing to test it.')
 if id=='faucetpay':
  step(0,"Browse the faucet directory for services that pay to FaucetPay and choose an activity you want to try. Open that service’s guide, check the supported asset and follow its actual sending instructions. This is a list of discovered services and their reported activity.")
  step(1,"Open receiving history to identify the company, asset, amount and date. My separate article traces a historical Mein.PPC receipt. Each sender needs its own receiving row; use the detailed example if you want to learn how a payment is matched.",'incoming-detail.webp','Receiving history · sender, asset and amount.',['Open wallet/receiving history rather than the directory.','Match the named sender, supported coin and amount.','Use the separate receipt article for the example.'])
  step(2,"FaucetPay lists minimums and fees for each asset/network and normal or priority withdrawal. Read the current fee table and preview the actual amount that will leave. Eligible internal Direct Transfers have no transfer fee according to FaucetPay.")
  step(3,"The Earn menu includes Faucets, PTC, Offerwall, Creator and Bounties. For PTC, official help requires receiving at least 25 network faucet payments from five faucets to unlock ads. Then view the listed eligible ad and complete the displayed timer or verification; the PTC reward is the viewing action, not a signup. Offerwalls have separate completion rules.")
  facts('Example','The full example of a named historical receiving record is in the linked wallet-receipt article.')
  facts('Internal transfer','Eligible internal Direct Transfer is free; external withdrawal fees vary by coin and network.')
 if id=='binance':
  facts('Pakistan / account eligibility','Availability, verification and local rules vary. The Pakistan regulator’s NOC is not a full licence or a guarantee of account eligibility. Check current official information.')
 if id=='dutchycorp':
  step(0,"On the PTC wall, choose a listed paid ad, check its advertised reward and required view duration. Follow the ad and any verification until the service confirms the eligible view. The viewing task is itself the work; surveys, offers and shortlinks have separate requirements.")
  step(2,"The campaign screen is a different role: an advertiser purchases views for a permitted link. The viewer’s eligible paid viewing task is separate from the advertiser's later visits or signup measurement.")
 if id=='mein-ppc':
  step(1,"In my older publisher report, 3,195 visits and $1.5975 were displayed for that historical reporting window. Inspect which traffic is validated, what amount was credited and when. A publisher report is distinct from the payout ledger.")
  step(0,"The official FAQ describes a publisher and advertiser network. Register and verify email; publishers can apply with an approved website and use supported website banners, PTP, shortlinks or other eligible lead/sale formats. Advertisers fund campaigns. The earning rule depends on the selected format, not a universal paid-click wall.")
  facts('Publisher cash-out','FAQ checked 27 Dec: $5 minimum ($25 SEPA in the EU), account at least 7 days old and good traffic quality. USDT via FaucetPay; BTC via NOWPayments; EU SEPA. Manual review 1–3 business days, BTC network fee deducted; operator states no other payout fee.')
  facts('Advertiser deposit','Minimum FaucetPay deposit $1, NOWPayments $5, SEPA $10. Minimum campaign $2. These are advertiser costs, not payout floors.')
  facts('Publisher formats','Approved website publishers, PTP/shortlinks, banners and format-specific lead/sale routes.')
  src('Official Mein.PPC FAQ · checked 27 Dec','https://mein-ppc.com/faq')
 if id=='leadsleap':
  step(0,"Personal ad viewing and advertising are different activities. The official earning tutorial describes credits for qualifying personal ad views of at least five seconds; eligible earned credits can be converted through Credit Encashment. If you view at least ten qualifying ads in a day you may qualify for the variable Daily Active Bonus. In the credit advertising panel shown here, I use credits to put my own page in front of people.")
  step(1,"Traffic Co-op is its own link program: eligible visits can credit cash and credits. PPC earnings are based on eligible voluntary visitors clicking the relevant ad widget and surfing. These are separate from personal ad-view earnings, credit encashment and qualifying affiliate subscription renewal commissions.")
  step(2,"My older captures were 1,293 Co-op clicks, zero Personal/PPC clicks in that view, and $15.78 payable and total Co-op earnings in another view. These are historical credited records.")
  step(3,"Official tutorial: withdrawal needs $10 in Total Available, by PayPal or Wise where supported. Affiliate commissions wait 60 days; official tutorial says daily bonus, encashment and PPC do not have that holding period. Check the current account and payout destination.")
  facts('Personal ad views','At least 5 seconds per qualifying personal ad view earns credits; eligible earned credits may be converted through Credit Encashment.')
  facts('Daily Active Bonus','10 qualifying personal ads per day can qualify for a variable pool. The pool amount is not fixed.')
  facts('Other income mechanisms','Traffic Co-op cash and credits on eligible visits; PPC on distinct eligible voluntary visitor ad widget clicks/surf; qualifying affiliate renewal commissions.')
  facts('Cash route','$10 Total Available via PayPal or Wise, where supported. Affiliate commissions held 60 days; daily bonus, Credit Encashment and PPC do not have that holding period.')
  src('Official LeadsLeap tutorial · checked 27 Dec','https://leadsleap.com/members/tutorial.php')
 if id=='ptp-history':
  step(0,"In a PTC task, open the specified ad, follow the timer and complete any verification. The viewer earns the listed reward for an eligible completed view under the earning site's rules. This is a different activity from owning a PTP link. Follow both service rules.",'field-traffic-dutchycorp-ptc-overview.webp','Archived DutchyCorp paid-view task interface.',['Viewer: choose an eligible paid viewing task.','Complete the timer and any verification.','Look for the credit in your viewer balance.'])
  step(1,"In paid-to-promote, the link owner receives credit when a human visitor meets the link’s conditions. SatoFlow's published example requires a stay of at least eight seconds and one eligible visit per IP every 24 hours. A signup is not required to credit that visit. Do not automate visits.")
  step(2,"Advertisers buy delivery to a permitted destination; publishers can collect eligible ad revenue. A signup or conversion is a separate measurement relevant to an advertiser’s purpose. Neither is a condition of every timed viewer task.")
  facts('PTC','Viewer gets credit for qualifying completed ad-view task. Exact time and credit come from the service.')
  facts('PTP','Link owner gets credit for qualifying link visits according to provider rules.')
 if id=='satoflow':
  step(0,"Register or sign in from the neutral SatoFlow page, read the terms, then use the member PTP link. The public rules specify an eligible human visitor stays at least eight seconds, with one accepted credit per IP every 24 hours. A separate member referral can qualify for 10% of referred-member earnings per the public program description.")
  facts('Current rate','The public rate field was blank when checked 27 Dec 2026; the Dec 25 rate above is a dated example and may change.')
  step(1,"Public statistics show sitewide impressions, unique visits and ad clicks; a repeat display may register even when it cannot earn a second visit credit. For the link owner, what matters is the validated credit under the service’s rule. Advertisers may separately check what happened on their destination.")
  step(3,"When your eligible balance reaches the required minimum, use the current withdrawal form for the FaucetPay email and compare the receiving history. I do not have an actual account payout capture for this route; the published rules establish the stated method.")
 if id=='zerads':
  facts('Deposit currencies','BTC, LTC and ZER are advertised deposit currencies; eligible publisher withdrawals are ZER. Public docs do not establish an ordinary direct cash-paying PTC viewer flow; the ad-credit faucet gives advertising credit.')
  step(0,"The guest Browse Websites menu lists banner Pay per Day, CPM and CPC, as well as popup and PTC traffic. Pay per day buys time, CPM is cost per thousand impressions and CPC is cost per click. PTC viewers can earn for eligible paid viewing when the serving site offers that task. As advertiser, select an approved destination and appropriate format.")
  step(1,"The public Network Bids row shows 9,050,588 daily impressions and 126,879 daily clicks. The available banner sizes have 0.0001 ZER minimum bids and the displayed total bid amount was 856.4405 ZER. These are network-wide figures from the dated capture.")
  step(4,"To confirm receipt, request an eligible transfer from Account Balance and compare the sending record to the receiving Zero wallet. The current official publisher FAQ describes the route; a personal wallet capture is still needed.")
 if id=='publish0x':
  step(0,"Browse the original article feed and choose a topic that matters to you. Readers can use eligible tip opportunities; writing requires author approval and following the original-content rules.")
 if id=='hive':
  facts('Current reward allocation','Ecency official docs reported HBD print rate 0 on 27 Dec 2026; the HBD portion of rewards is paid in liquid HIVE at that rate. Check current reward settings rather than assume an unchanging split.')
  step(3,"After the voting window, open the reward wallet and read the credited units. Liquid HIVE and HBD can be transferred to a compatible destination; Hive Power is staked and Ecency Points are not cashable. A personal current reward wallet capture is still needed.")
 if id=='steem':
  facts('Token transfers','Official Steem FAQ says on-chain token transfers are free; exchange/receiving-service availability and charges are separate.')
  step(2,"When a reward is available, inspect liquid STEEM/SBD and staked Steem Power separately. The current account wallet and exact destination conditions are still needed.")
 return g
CONTEXT={
 'rollercoin':{4:[('Official Split Power instructions','https://faq.rollercoin.com/rollercoin/f.a.q./homepage/6.-how-to-mine-a-different-token-coin')],7:[('My actual league decision and Freon update','/rollercoin/one-miner-too-many.html#freon-update')]},
 'miningblocks':{3:[('Watch the task screen in my walkthrough','https://youtu.be/dvf2df40z-Q?t=386')],4:[('View the box menu from my video','https://youtu.be/dvf2df40z-Q?t=393')],5:[('My task, box and marketplace experiment','/earning/miningblocks-tasks-boxes-marketplace.html')],6:[('Follow the separate item and ad-credit routes','/earning/one-game-two-crypto-loops.html')]},
 'subterra':{1:[('Official first-day quests and starter miner','https://subterra.run/how-it-works#start')],5:[('Learn how the FaucetPay receiving route works','/platform-faucetpay.html')]},
 'beefarm':{7:[('Open the actual Bank conversion interface','https://beemining.online/bank')],8:[('Learn how to receive through FaucetPay','/platform-faucetpay.html')]},
 'faucetpay':{1:[('Watch my faucet catalogue walkthrough','https://youtu.be/hpemT8IXvII?t=420')],2:[('Read the complete named payment example','/earning/faucetpay-dutchycorp-payout-route.html')],3:[('Check the current fee table','https://faucetpay.io/fees')],5:[('Creator program and eligibility','https://faucetpay.io/earn/creator')],7:[('Browse the listed Bounties','https://faucetpay.io/earn/bounties')]},
 'binance':{2:[('See the current Deposit Crypto instructions','https://www.binance.com/en/support/faq/detail/85a1c394ac1d489fb0bfac0ef2fceafd')],3:[('Binance Academy learning resources','https://www.binance.com/en/academy/learn-and-earn')]},
 'dutchycorp':{1:[('Understand paid views versus paid-to-promote clicks','/platform-ptp-history.html')],3:[('Watch the advertiser-side recording','https://youtu.be/dvf2df40z-Q?t=288')],4:[('FaucetPay receiving and fee guide','/platform-faucetpay.html')]},
 'mein-ppc':{1:[('Official publisher and advertiser conditions','https://mein-ppc.com/faq')],3:[('Read the actual payment example','/earning/faucetpay-dutchycorp-payout-route.html')]},
 'satoflow':{1:[('Open the neutral SatoFlow rules page','https://www.clicks-hits.com/faucet/index.php')],4:[('Check the FaucetPay receiving route','/platform-faucetpay.html')]},
 'zerads':{1:[('Official formats and publisher FAQ','https://zerads.com/index.php?view=faq')],3:[('How I measure an advertiser experiment','/guide-measure-traffic-test.html')]},
 'leadsleap':{1:[('Official earnings tutorial','https://leadsleap.com/members/tutorial.php')],3:[('My Credit Ads test','/earning/leadsleap-ppc-traffic.html')]},
 'ptp-history':{1:[('DutchyCorp paid viewing and claims','/platform-dutchycorp.html'),('LeadsLeap paid personal ad-view credits','/platform-leadsleap.html')],2:[('SatoFlow eligible visit guide','/platform-satoflow.html')],3:[('ZerAds network and publisher route','/platform-zerads.html')]},
 'publish0x':{1:[('Browse my original articles','https://www.publish0x.com/@karoshi31')],3:[('Publish0x original-content rules','https://www.publish0x.com/page/rules')]},
 'hive':{1:[('Browse communities or my published Hive account','https://inleo.io/profile/naman23/blog')]},
 'steem':{1:[('Browse Steemit communities','https://steemit.com/')],3:[('Official Steem FAQ','https://steem.com/faq')]}
}

def generate():
 for id,base in G.items():
  g=update(base);d=EDIT[id];path='/platform-'+id+'.html';title=d['title'];seo=d['search'];desc=d['description'];cover='/assets/platform-covers/'+id+'.webp'
  schema={"@context":"https://schema.org","@type":"Article","headline":title,"description":desc,"url":BASE+path,"image":BASE+cover,"dateModified":"2026-12-27","inLanguage":"en","publisher":{"@type":"Organization","name":"AllPassive","url":BASE+"/"}}
  s=f'---\nlayout: null\npermalink: {path}\nsitemap: true\ntitle: {scalar(title)}\nsearch_title: {scalar(seo)}\ndescription: {scalar(desc)}\ndate: 2026-12-27\nposter_image: {scalar(cover)}\n---\n<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{e(seo)} | AllPassive</title><meta name="description" content="{e(desc)}"><link rel="canonical" href="{BASE+path}"><meta name="theme-color" content="#0c1017"><link rel="icon" href="/favicon.png" type="image/png" sizes="96x96"><link rel="apple-touch-icon" href="/apple-touch-icon.png"><meta property="og:type" content="article"><meta property="og:site_name" content="AllPassive"><meta property="og:url" content="{BASE+path}"><meta property="og:title" content="{e(seo)}"><meta property="og:description" content="{e(desc)}"><meta property="og:image" content="{BASE+cover}"><meta property="og:image:alt" content="{e(d["cover_title"])}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="675"><meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{e(seo)}"><meta name="twitter:description" content="{e(desc)}"><meta name="twitter:image" content="{BASE+cover}"><script type="application/ld+json" id="allpassive-structured-data">{json.dumps(schema,ensure_ascii=False)}</script><link rel="stylesheet" href="/atlas-shell.css?v=20261225"><link rel="stylesheet" href="/ap-dark-review.css?v=20261225"><link rel="stylesheet" href="/ap-editorial-guide.css?v=20261227"></head><body class="ap-edition r-edition article-first"><a class="ap-skip" href="#ap-main">Skip to guide</a>{{% include atlas-shell.html part=\'head\' %}}<main class="ap-review r-guide ae-guide" id="ap-main" style="--rv-accent:{e(g["accent"])}">'
  s+=f'<nav class="r-breadcrumb" aria-label="Breadcrumb"><a href="/">Home</a><span>/</span><a href="/#map">{e(g["type"])}</a><span>/</span><span>{e(g["name"])}</span></nav><header class="ae-hero" id="guide"><div><p class="r-kicker">{e(g["name"])} · {e(g["type"])}</p><h1 id="ap-article-title">{e(title)}</h1><p class="ae-lead">{e(d["intro"])}</p><div class="ae-actions"><a class="r-btn" href="#step-1">Show me the steps ↓</a><a class="r-btn secondary" href="#payout">Payment options ↓</a></div>'
  refs=OLD[id]['refs']
  if id=='satoflow':
   s+='<p class="ae-join"><a href="https://www.clicks-hits.com/faucet/index.php">Open SatoFlow’s neutral homepage ↗</a></p>'
  if refs and id!='satoflow':
   href=list(refs)[0];label='Open '+g['name']
   if id=='publish0x':label='Read my Publish0x archive'
   s+=f'<p class="ae-join"><a href="{e(href)}" rel="sponsored nofollow noopener">{e(label)} ↗</a> <small>I may earn a reward if you join through a referral.</small></p>'
  s+=f'</div><figure class="ae-cover"><img src="{e(cover)}" width="1200" height="675" alt="{e(d["cover_title"]+" — "+d["cover_label"])}" fetchpriority="high"><figcaption>{e(d["cover_label"])}</figcaption></figure></header>'
  s+='<section class="ae-quick" aria-label="At a glance">'+''.join(f'<div><span>{e(k)}</span><strong>{e(v)}</strong></div>' for k,v in [('Getting started',d.get('start',g['start'])),('Time and work',d['time']),('How rewards get out',d['payment'])])+'</section>'
  s+='<section class="ae-methods" aria-labelledby="methods-title"><h2 id="methods-title">'+e('Earning and wallet routes' if id in ['faucetpay','binance'] else 'Paid views, PTP and publisher roles' if id=='ptp-history' else 'Ways to earn on '+g['name'])+'</h2><div class="ae-method-grid">'+''.join(f'<div><span>{i:02d}</span><h3>{e(a)}</h3><p>{e(b)}</p></div>' for i,(a,b) in enumerate(d['methods'],1))+'</div></section>'
  s+='<div class="ae-reading-layout"><aside class="ae-toc" aria-label="Guide sections"><p>Walkthrough</p><nav class="ae-jump"><a href="#methods-title">Earning methods</a>'+''.join(f'<a href="#step-{i}"><span>{i:02d}</span> {e(d["step_titles"][i-1] if i<=len(d["step_titles"]) else x[0])}</a>' for i,x in enumerate(g['story'],1))+'<a href="#payout">Payment options &amp; limits</a><a href="#sources">Sources &amp; exact walkthroughs</a></nav></aside><div class="ae-chapters">'
  alias=[v for v in OLD[id]['ids'] if v not in ['allpassive-structured-data','guide','main','hero-title','ap-article-title','payout','sources','links','referral','earlier-reading','next-reading']]
  colors=['#69e9d9','#f9db38','#ff92aa','#9cbbff']
  for i,(heading,body,img,caption,callouts,*box) in enumerate(g['story'],1):
   # Same pre-existing alias ordering as original generator; retain every deep link.
   s+=''.join(f'<span class="r-anchor" id="{e(v)}"></span>' for v in alias[(i-1)::len(g['story'])])
   heading=d['step_titles'][i-1] if i<=len(d['step_titles']) else heading
   cap=d['caps'][i-1] if i<=len(d['caps']) else caption
   s+=f'<section class="ae-step r-step" id="step-{i}" aria-labelledby="step-heading-{i}"><div class="r-step-heading"><span>{i:02d}</span><h2 id="step-heading-{i}">{e(heading)}</h2></div><div class="ae-step-grid'+(' ae-no-img' if not img else '')+'">'
   if img:
    u=asset(img)
    assert (R/u.lstrip('/')).is_file(),(id,img)
    s+=f'<figure class="ae-proof r-shot"><a class="image-wrap" href="{e(u)}" aria-label="{e("Open screenshot: "+cap)}"><img src="{e(u)}" alt="{e(cap)}" loading="lazy" decoding="async">'
    for n,b in enumerate(box[0] if box else []):
     num,x,y,w,ht=b;s+=f'<span class="r-annotation" style="--marker:{colors[n%4]};left:{x}%;top:{y}%;width:{w}%;height:{ht}%"><b>{num}</b></span>'
    s+=f'</a><figcaption><span>{e(cap)}</span><span class="ae-enlarge">Open full screen ↗</span></figcaption></figure>'
   s+=f'<div class="ae-copy"><p>{e(body)}</p>'
   if CONTEXT.get(id,{}).get(i):s+='<p class="ae-context">'+''.join(f'<a href="{e(u)}">{e(k)} ↗</a>' for k,u in CONTEXT[id][i])+'</p>'
   if callouts:s+='<ol class="r-callouts">'+''.join(f'<li><b style="--marker:{colors[n%4]}">{n+1}</b><span>{e(c)}</span></li>' for n,c in enumerate(callouts))+'</ol>'
   if not img:s+=f'<p class="ae-source-needed">{e(cap)}</p>'
   s+='</div></div></section>'
  s+='<section class="ae-payment r-payment" id="payout"><p class="r-kicker">Payment route</p><h2>How to withdraw &amp; what to check</h2><div class="ae-payment-route">'+e(d['payment'])+'</div><dl>'+''.join(f'<div><dt>{e(k)}</dt><dd>{e(v)}</dd></div>' for k,v in g['facts'])+'</dl></section>'
  if d.get('video'):
   s+='<section class="ae-videos"><p class="r-kicker">From my YouTube walkthroughs</p><h2>Watch the relevant part</h2><ul>'+''.join(f'<li><a href="{e(u)}">{e(k)} ↗</a></li>' for k,u in d['video'])+'</ul></section>'
  if refs:
   s+='<section class="ae-ref r-ref" id="referral"><h2>Open the platform</h2>'
   for j,(href,lab) in enumerate(refs.items()):
    name=('Visit my eligible SatoFlow PTP link' if id=='satoflow' else ('Open '+g['name'] if not j else lab))
    s+=f'<a class="r-btn" href="{e(href)}" rel="sponsored nofollow noopener">{e(name)} ↗</a>'
   if id=='satoflow':s+='<small>Sponsored PTP link: a qualifying visit can credit my account. It is not a registration link. For the neutral platform page, use the sources below.</small>'
   s+='</section>'
  else:s+='<span id="referral" class="r-anchor"></span>'
  s+='<section class="ae-sources r-sources" id="sources"><span id="links" class="r-anchor"></span><span id="earlier-reading" class="r-anchor"></span><h2>Sources and exact references</h2><ul>'+''.join(f'<li><a href="{e(u)}">{e(k)} ↗</a></li>' for k,u in g['links'])+'</ul></section>'
  s+='<section class="ae-next r-related" id="next-reading"><h2>Continue with the relevant guide</h2>'+''.join(f'<a href="{e(u)}">{e(k)} →</a>' for k,u in d['next'])+'<a href="/#map">Browse all platforms →</a></section></div></div></main>{% include atlas-shell.html part=\'foot\' %}</body></html>'
  (R/path.lstrip('/')).write_text(s,encoding='utf8')
 print('Regenerated',len(G),'article-first platform guides. Homepage untouched.')
if __name__=='__main__':generate()
