"""Create site-card art from known, existing genuine UI images.
No generated interface, fake rewards, composited text or modified values.
Crops are illustrative; original evidence remains in guides."""
from PIL import Image, ImageOps, ImageDraw, ImageFilter
from pathlib import Path
import json
HERE=Path(__file__).resolve().parent
SOURCE=HERE.parent
E=SOURCE/'assets/evidence'
G=E
OUT=SOURCE/'assets/card-art'
OUT.mkdir(parents=True,exist_ok=True)
W,H=960,720
manifest={}
def get(name,crop=None):
 p=(G/name if name.startswith('review-2026-12-25-') else SOURCE/name[1:] if name.startswith('/') else E/name)
 im=Image.open(p).convert('RGB')
 return im.crop(crop) if crop else im
def solid(color):
 return Image.new('RGB',(W,H),color)
def fit(im,sz,cent=(.5,.5)):return ImageOps.fit(im,sz,Image.Resampling.LANCZOS,centering=cent)
def rounded_paste(dst,im,box,rad=22,stroke='#667b93',fit_mode='fit',center=(.5,.5),bg='#101820',shadow=True):
 x,y,w,h=box
 if fit_mode=='contain':
  rendered=Image.new('RGB',(w,h),bg);q=ImageOps.contain(im,(w,h),Image.Resampling.LANCZOS);rendered.paste(q,((w-q.width)//2,(h-q.height)//2))
 else:rendered=fit(im,(w,h),center)
 mask=Image.new('L',(w,h),0);ImageDraw.Draw(mask).rounded_rectangle((0,0,w-1,h-1),rad,fill=255)
 if shadow:
  sh=Image.new('RGBA',dst.size);ImageDraw.Draw(sh).rounded_rectangle((x+8,y+13,x+w+8,y+h+13),rad,fill=(0,0,0,110));dst.paste(sh,(0,0),sh.filter(ImageFilter.GaussianBlur(12)).getchannel('A'))
 dst.paste(rendered,(x,y),mask)
 if stroke:ImageDraw.Draw(dst).rounded_rectangle((x,y,x+w-1,y+h-1),rad,outline=stroke,width=3)
def save(key,im,source,desc):
 im.save(OUT/(key+'.webp'),'WEBP',quality=91,method=4);manifest[key]={'sources':source,'treatment':desc,'dimensions':[W,H]}
def hero(name,source,crop=None,cent=(.5,.5),inset=None,color='#152232',outline='#a7d9ff'):
 d=fit(get(source,crop),(W,H),cent)
 used=[source]
 if inset:
  name2,cr,box,mode=inset;rounded_paste(d,get(name2,cr),box,stroke=outline,fit_mode=mode,bg=color);used+=[name2]
 save(name,d,used,'Full bleed native visual; optional second crop provides specific gameplay context, not a replacement interface.')
def split(key,left,right,lcrop,rcrop,color,accent,left_box=(28,40,520,640),right_box=(570,40,360,640),desc='Two native visual excerpts.'):
 d=solid(color)
 rounded_paste(d,get(left,lcrop),left_box,stroke=accent,fit_mode='contain',bg=color)
 rounded_paste(d,get(right,rcrop),right_box,stroke=accent,fit_mode='contain',bg=color)
 save(key,d,[left,right],desc)
# GAME ART: show the actual visual mechanism instead of a wallet report.
d=solid('#25374c')
rounded_paste(d,get('boxes.webp',(367,240,711,413)),(27,38,500,300),stroke='#b0cbdc',fit_mode='contain',bg='#324965')
rounded_paste(d,get('boxes.webp',(6,421,349,600)),(60,368,440,295),stroke='#658fa9',fit_mode='contain',bg='#324965')
rounded_paste(d,get('market.webp',(17,0,166,542)),(558,39,350,624),stroke='#a8c4df',fit_mode='contain',bg='#30425b')
save('miningblocks',d,['boxes.webp','market.webp'],'Two actual box reward panels and native marketplace miner sprites, enlarged independently; not joined into a fictitious interface.')
d=solid('#28283e')
rounded_paste(d,get('review-rollercoin-miner-card.webp',(38,44,743,370)),(28,25,904,405),stroke='#69dded',fit_mode='contain',bg='#24273c')
rounded_paste(d,get('review-rollercoin-flappy-rocket.webp',(0,70,690,340)),(80,449,800,242),stroke='#b1c77a',fit_mode='fit',center=(.5,.39))
save('rollercoin',d,['review-rollercoin-miner-card.webp','review-rollercoin-flappy-rocket.webp'],'Enlarged genuine miner card art and a separate actual mini-game frame.')

hero('subterra','review-subterra-shared-mine.webp',None,(.46,.4),('review-subterra-starter-miner.webp',(12,8,630,630),(598,372,330,330),'fit'),'#3b2e28','#efca93')
hero('beefarm','review-2026-12-25-beefarm-hive-room-guest.webp',(0,0,632,515),(.5,.32),('review-2026-12-25-beefarm-bee-shop-worker-pollen.webp',(20,132,306,328),(557,437,378,256),'contain'),'#241943','#ffc64f')
# PAYMENT: actual brand, payment evidence and tools. Display receipt amount cropped directly.
d=solid('#132b49')
rounded_paste(d,get('/assets/platform-marks/faucetpay.png'),(30,33,220,220),rad=26,stroke='#84baff',fit_mode='contain',bg='#101b2c')
rounded_paste(d,get('field-earn-faucetpay-earn-menu.webp',(0,0,410,220)),(277,34,654,312),rad=18,stroke='#6bc9fa',fit_mode='contain',bg='#1c2a3c')
rounded_paste(d,get('incoming-detail.webp',(50,166,325,216)),(36,383,888,130),rad=14,stroke='#67c8fc',fit_mode='contain',bg='#1c2430')
rounded_paste(d,get('incoming-detail.webp',(488,175,784,220)),(38,538,884,142),rad=14,stroke='#51dca8',fit_mode='contain',bg='#1c2430')
save('faucetpay',d,['/assets/platform-marks/faucetpay.png','field-earn-faucetpay-earn-menu.webp','incoming-detail.webp'],'Actual brand, earning-menu excerpt, enlarged sender and amount sections from the same historical named receiving-record row; no reconstructed amount.')
# WEBSITE / TASK TOOLS
split('dutchycorp','field-traffic-dutchycorp-ptc-overview.webp','review-dutchycorp-owner-2026-claims-rolls-offerwalls.webp',(0,0,1053,361),None,'#191c49','#aaa5ff',(24,30,912,330),(160,385,640,290))
d=solid('#17283e');rounded_paste(d,get('/assets/platform-marks/mein-ppc.png'),(48,75,240,240),stroke='#65d8fb',fit_mode='contain',bg='#102337');rounded_paste(d,get('field-earn-mein-ppc-platform-roles.webp',(0,36,1143,340)),(330,50,590,425),stroke='#91e1ff',fit_mode='contain',bg='#fff7f1')
rounded_paste(d,get('incoming-detail.webp',(43,154,856,229)),(36,516,887,160),stroke='#54dd9e',fit_mode='contain',bg='#1c2430')
save('mein-ppc',d,['/assets/platform-marks/mein-ppc.png','field-earn-mein-ppc-platform-roles.webp','incoming-detail.webp'],'Brand and real advertiser/publisher overview; historical receiving entry shown separately.')
d=solid('#0e1b34')
a='review-2026-12-25-satoflow-platform-rules-guest.webp'
rounded_paste(d,get(a,(0,37,187,210)),(25,32,444,400),stroke='#70b8ff',fit_mode='contain',bg='#182842')
rounded_paste(d,get(a,(200,37,386,210)),(490,32,444,400),stroke='#70b8ff',fit_mode='contain',bg='#182842')
rounded_paste(d,get(a,(399,222,595,482)),(283,457,394,237),stroke='#56dbb2',fit_mode='contain',bg='#182842')
save('satoflow',d,[a],'Native guest rules excerpts: eligible-visit rate, timed IP validation and withdrawal. Actual source values and labels preserved.')
d=solid('#152538')
rounded_paste(d,get('review-2026-12-25-zerads-public-ad-format-choices.webp',(0,125,630,335)),(35,45,892,290),stroke='#93d0ff',fit_mode='contain',bg='#f7fbff')
rounded_paste(d,get('review-2026-12-25-zerads-network-bids-catalogue.webp',(0,0,1050,218)),(35,370,892,293),stroke='#a7eadc',fit_mode='contain',bg='#fbfdff')
save('zerads',d,['review-2026-12-25-zerads-public-ad-format-choices.webp','review-2026-12-25-zerads-network-bids-catalogue.webp'],'Two actual operator page excerpts: ad choices and network-bids table, not a personal account.')
d=solid('#17313d')
rounded_paste(d,get('/assets/platform-marks/leadsleap.png'),(40,40,230,230),stroke='#5fcdff',fit_mode='contain',bg='white')
rounded_paste(d,get('field-traffic-leadsleap-coop-settings.webp',(0,0,718,384)),(295,42,635,350),stroke='#86ddd9',fit_mode='contain',bg='white')
rounded_paste(d,get('review-leadsleap-owner-2025-coop-clicks.webp',(0,88,1000,498)),(38,414,890,270),stroke='#a2e8d1',fit_mode='contain',bg='white')
save('leadsleap',d,['/assets/platform-marks/leadsleap.png','field-traffic-leadsleap-coop-settings.webp','review-leadsleap-owner-2025-coop-clicks.webp'],'Brand, real link configuration excerpt and historic Co-op chart.')
# PUBLISHING ART: editor/content and reward mechanics, no full-page screenshots.
d=solid('#16415a')
rounded_paste(d,get('field-blog-publish0x-tip.webp'),(33,74,894,572),stroke='#89d9fa',fit_mode='contain',bg='white')
save('publish0x',d,['field-blog-publish0x-tip.webp'],'Native tip splitter enlarged; the amount belongs to the platform example.')
d=solid('#302342')
rounded_paste(d,get('field-blog-hive-communities.webp'),(42,44,876,356),stroke='#c2a9ff',fit_mode='contain',bg='white')
rounded_paste(d,get('field-blog-hive-post.webp'),(106,424,750,258),stroke='#ef8da7',fit_mode='contain',bg='white')
save('hive',d,['field-blog-hive-communities.webp','field-blog-hive-post.webp'],'Ecency actual community directory and one author post context; no private claimed payout.')
d=solid('#173a3b');rounded_paste(d,get('field-blog-steem-team-post.webp'),(52,83,856,420),stroke='#81ffd1',fit_mode='contain',bg='white');rounded_paste(d,get('field-blog-steem-post-footer.webp'),(56,530,848,140),stroke='#9ad8ca',fit_mode='contain',bg='white')
save('steem',d,['field-blog-steem-team-post.webp','field-blog-steem-post-footer.webp'],'Real operator community article and its original vote/payout-estimate footer, not an owner income claim.')
d=solid('#333018')
rounded_paste(d,get('review-binance-voucher-detail.png'),(28,252,904,420),stroke='#f5d750',fit_mode='contain',bg='#fff9e9')
rounded_paste(d,get('review-binance-network-selector.jpeg',(28,340,748,740)),(138,39,684,185),stroke='#f5d750',fit_mode='contain',bg='white')
save('binance',d,['review-binance-voucher-detail.png','review-binance-network-selector.jpeg'],'Historical voucher example, with a separate actual official asset/network selection crop.')
d=solid('#172944')
rounded_paste(d,get('review-2026-12-25-satoflow-statistics-guest.webp',(0,0,596,319)),(38,35,884,420),stroke='#80d6fe',fit_mode='contain',bg='#172944')
rounded_paste(d,get(a,(200,37,385,210)),(220,478,520,205),stroke='#51dca8',fit_mode='contain',bg='#182842')
save('ptp-history',d,['review-2026-12-25-satoflow-statistics-guest.webp',a],'Actual public traffic counters and one-per-IP validation excerpt.')
# ORIGINAL STORY ART: different action crops than platform thumbnails.
hero('story-miningboxes','boxes.webp',(0,60,1080,413),(.49,.47),('market.webp',(0,0,792,273),(375,380,557,306),'contain'),'#324965','#b4d8e6')
d=solid('#153932')
rounded_paste(d,get('incoming-detail.webp',(43,154,856,247)),(38,235,884,216),stroke='#5be8a4',fit_mode='contain',bg='#1a2634')
rounded_paste(d,get('/assets/platform-marks/faucetpay.png'),(65,26,180,180),stroke='#7ad1ff',fit_mode='contain',bg='#101b2c')
rounded_paste(d,get('/assets/platform-marks/mein-ppc.png'),(740,485,166,166),stroke='#80d7d3',fit_mode='contain',bg='#12233c')
# Actual record remains unchanged; simple connectors denote source/destination separate from screenshot.
ar=ImageDraw.Draw(d);ar.line((155,209,155,235),fill='#5be8a4',width=4);ar.line((819,452,819,485),fill='#5be8a4',width=4)
save('story-wallet',d,['incoming-detail.webp','/assets/platform-marks/faucetpay.png','/assets/platform-marks/mein-ppc.png'],'Historical receiving entry alongside named operator marks; screenshot crop includes original source row.')
hero('story-leadsleap','review-leadsleap-owner-2025-coop-clicks.webp',(0,95,1000,500),(.48,.4),('credits.webp',(0,0,671,173),(42,460,875,225),'contain'),'white','#8bdbe5')
split('story-two-loops','archive-loop-145.webp' if False else '/archive-loop-145.webp','incoming-detail.webp',None,(43,154,856,247),'#173b39','#85e2cb',(36,32,888,420),(44,475,872,210),'Historic native material-sale dialog and separate receiving entry.')
d=solid('#20231c')
rounded_paste(d,get('/assets/start-here/passive-income-map.png'),(24,35,912,650),stroke='#d1d2b6',fit_mode='contain',bg='#20231c')
save('story-passive',d,['/assets/start-here/passive-income-map.png'],'Original AllPassive explanatory map, reproduced in full without truncating labels.')

hero('story-free-traffic','/archive-loop-145.webp',None,(.48,.45),('credits.webp',(0,0,671,173),(45,480,875,205),'contain'),'#324965','#aadbef')
hero('story-domain','/assets/growth-prints/hostinger-dns-editor.webp',None,(.5,.48))
d=solid('#251d32')
rounded_paste(d,get('publishing-frame.webp'),(24,92,912,536),stroke='#a49be5',fit_mode='contain',bg='#151724')
save('story-video',d,['publishing-frame.webp'],'Original owner publishing cards, reproduced in full without truncating titles.')

hero('story-freon','furnace-frame.webp',None,(.58,.43),('/archive-freon-64.jpg',(781,130,1120,350),(40,400,425,280),'contain'),'#162137','#ebbc72')
d=solid('#1d1b36')
rounded_paste(d,get('league-frame.webp',(30,40,647,770)),(30,30,415,654),stroke='#e5cf7b',fit_mode='contain',bg='#161d2c')
rounded_paste(d,get('league-frame.webp',(665,123,1260,678)),(470,51,450,613),stroke='#85dbff',fit_mode='contain',bg='#151b38')
save('story-league',d,['league-frame.webp'],'Historic creator comparison of miner base and account screen, both labeled in the original frame.')

hero('story-setup','/archive-setup-225.webp',(638,0,1275,719),(.49,.46))
hero('story-experiments','experiment-frame.webp',(915,45,1437,735),(.5,.5),('publishing-frame.webp',None,(35,460,520,230),'contain'),'#142329','#a4d6b9')
hero('story-pvp','/archive-pvp-84.webp',(135,100,590,339),(.51,.41))
hero('story-burning','burn-market-frame.webp',(0,0,950,809),(.44,.44))
(SOURCE/'_data/review/card-art-sources.json').write_text(json.dumps(manifest,indent=2))
print(f'Wrote {len(manifest)} unique image treatments')
