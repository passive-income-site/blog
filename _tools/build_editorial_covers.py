"""Lightweight source-based cover art from owned/official screenshots, never writes to the homepage HTML.
Requires ImageMagick and rsvg-convert. Actual images are embedded independently, preserving source originals."""
import base64,html,json,subprocess,tempfile,os
from pathlib import Path
R=Path(__file__).resolve().parents[1]
def e(s):return html.escape(str(s),quote=True)
CROP={
 '/archive-pvp-84.webp':'406x235+103+108',
 '/assets/evidence/review-2026-12-25-beefarm-hive-room-guest.webp':'632x510+0+0',
 '/archive-pvp-99.webp':'340x168+184+131',
 '/archive-freon-64.jpg':'388x324+158+119',
 '/archive-setup-91.webp':'450x472+815+65',
 '/assets/miner-field-note/blacklist.webp':'416x184+258+166',
 '/assets/miner-field-note/league-meter.webp':'529x76+12+83',
}
def data(p):
 crop=CROP.get(p);p=R/p.lstrip('/')
 if not p.exists():raise FileNotFoundError(p)
 # Downscale only for layout, do not alter the original. Use lossless PNG inside vector composition.
 b=subprocess.check_output(['magick','-limit','thread','1',str(p)]+(['-crop',crop,'+repage'] if crop else [])+['-resize','1100x1000>','png:-'])
 return 'data:image/png;base64,'+base64.b64encode(b).decode()
def txt(x,y,text,size=30,color='#f5f6f8',weight=700,family='Liberation Sans',anchor='start'):
 return f'<text x="{x}" y="{y}" font-family="{family}" font-size="{size}" font-weight="{weight}" fill="{color}" text-anchor="{anchor}">{e(text)}</text>'
def rect(x,y,w,h,fill,stroke=None,r=0):return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}"'+(f' stroke="{stroke}" stroke-width="2"' if stroke else '')+'/>'
def pic(path,x,y,w,h,cap,color,mode='meet'):
 return rect(x,y,w,h,'#111a26','#425266',5)+f'<image href="{data(path)}" x="{x+7}" y="{y+7}" width="{w-14}" height="{h-35}" preserveAspectRatio="xMidYMid {mode}"/>'+txt(x+10,y+h-10,cap,14,'#c1cede',600)
def render(name,info,out,width,height):
 # Design in a 960 x 720 logical space for stories; platform covers have 1200x675 aspect.
 W=width;H=height
 ac=info['color'];label=info['label'];hl=info['headline'];sub=info['sub'];imgs=info['images'];caps=info['captions'];layout=info['layout']
 parts=[]
 if layout=='wide':
  parts += [rect(0,0,W,H,'#101821'),rect(0,0,W,7,ac),txt(32,43,label,21,ac),txt(32,103,hl[0],62,'#f5f5f8',700,'Liberation Serif')]
  if len(hl)>1:parts += [txt(32,165,hl[1],62,ac,700,'Liberation Serif')]
  parts += [txt(32,201,sub,21,'#c7d0dd',400)]
  y=225;gap=12;pw=(W-64-gap)//2
  for i,p in enumerate(imgs[:2]):parts.append(pic(p,32+i*(pw+gap),y,pw,H-y-64,caps[i],ac,'slice'))
 elif layout=='feature':
  parts += [rect(0,0,W,H,'#0e1721'),rect(0,0,W,8,ac),txt(30,43,label,18,ac),txt(30,105,hl[0],56,'#f5f5f8',700,'Liberation Serif'),txt(30,165,hl[1],56,ac,700,'Liberation Serif'),txt(30,199,sub,20,'#c4d1dc',400),pic(imgs[0],30,224,W-60,H-290,caps[0],ac)]
 else:
  parts += [rect(0,0,W,H,'#101821'),rect(0,0,8,H,ac),txt(30,48,label,20,ac)]
  # A right-hand picture stack and strong editorial title. Small-card readable text.
  left=int(W*.44);right=W-left-32
  for i,line in enumerate(hl[:3]):
   size=55 if len(line)<=16 else 43 if len(line)<=23 else 34
   parts.append(txt(30,118+i*64,line,size,('#f5f5f8' if i==0 else ac)))
  parts += [rect(30,118+(len(hl))*64-33,left-76,4,ac)]
  words=sub.split();ls=[];cur=''
  for w in words:
   if len(cur+' '+w)>30 and cur:ls.append(cur);cur=w
   else:cur=(cur+' '+w).strip()
  if cur:ls.append(cur)
  for i,line in enumerate(ls):parts.append(txt(30,160+len(hl)*64+i*25,line,18,'#c1cede',400))
  y=83;avail=H-145
  if len(imgs)==1:parts.append(pic(imgs[0],left,y,right,avail,caps[0],ac))
  else:
   a=int(avail*.59);parts.append(pic(imgs[0],left,y,right,a,caps[0],ac));parts.append(pic(imgs[1],left,y+a+12,right,avail-a-12,caps[1],ac))
 parts.extend([rect(0,H-43,W,43,'#090e16'),txt(28,H-16,'ALLPASSIVE / '+('PLATFORM GUIDE' if 'platform' in out.as_posix() else 'EXPERIMENT'),14,'#bcc8d8',700),txt(W-28,H-16,'↗',23,ac,700,anchor='end')])
 svg=f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 {W} {H}" width="{W}" height="{H}">'+''.join(parts)+'</svg>'
 # rsvg versions use xlink:href, not href alone.
 svg=svg.replace('<image href=','<image xlink:href=')
 png=subprocess.check_output(['rsvg-convert','-f','png'],input=svg.encode())
 subprocess.run(['magick','-limit','thread','1','png:-','-quality','88',str(out)],input=png,check=True)
 print('Rendered',name,out.name,flush=True)
if __name__=='__main__':
 stories=json.loads((R/'_data/review/editorial-story-covers.json').read_text())
 for k,v in stories.items():render(k,v,R/'assets/card-art'/f'{k}.webp',960,720)
 extra={
  'dutchycorp':{'label':'DUTCHYCORP / PAID TASKS','headline':['Small tasks.','Different rewards.'],'sub':'Faucets · PTC · shortlinks · offers','images':['/assets/evidence/field-traffic-dutchycorp-ptc-overview.webp','/assets/evidence/review-dutchycorp-owner-2026-claims-rolls-offerwalls.webp'],'captions':['Paid ad-view task','Separate activity types'],'color':'#a9a2ff','layout':'split'},
  'ptp-history':{'label':'PTC & PTP / EARNING BASICS','headline':['Who gets paid','for the view?'],'sub':'Paid viewer, link owner and publisher','images':['/assets/evidence/field-traffic-dutchycorp-ptc-overview.webp','/assets/evidence/review-2026-12-25-satoflow-statistics-guest.webp'],'captions':['Paid viewing task','PTP public statistics'],'color':'#69e9d9','layout':'split'}
 }
 extra.update({
  'rollercoin':{'label':'ROLLERCOIN / VIRTUAL MINING','headline':['Play. Place miners.','Choose a pool.'],'sub':'Arcade rewards and permanent virtual gear','images':['/assets/evidence/review-rollercoin-miner-card.webp','/assets/evidence/review-rollercoin-flappy-rocket.webp'],'captions':['Radiant Core shop card','Arcade game'], 'color':'#f9db38','layout':'wide'},
  'miningblocks':{'label':'MININGBLOCKS / TASKS & MINING','headline':['Build a rig','from rewards.'],'sub':'Daily tasks, boxes and market gear','images':['/assets/evidence/boxes.webp','/assets/evidence/market.webp'],'captions':['Box choices','Player marketplace'],'color':'#69e9d9','layout':'split'},
  'subterra':{'label':'SUBTERRA / MINING GAME','headline':['Your first','miner is free.'],'sub':'Starter quest, Copper Miner and coin pools','images':['/assets/evidence/review-subterra-shared-mine.webp','/assets/evidence/review-subterra-starter-miner.webp'],'captions':['Shared mine','Copper Miner'],'color':'#69e9d9','layout':'split'},
  'beefarm':{'label':'BEEFARM / IDLE GAME','headline':['Build a hive.','Collect honey.'],'sub':'Bee slots, minigames and bank conversion','images':['/assets/evidence/review-2026-12-25-beefarm-hive-room-guest.webp','/assets/evidence/review-2026-12-25-beefarm-hive-production-guest.webp'],'captions':['Guest hive gameplay','Guest production panel'],'color':'#ffce65','layout':'wide'},
  'faucetpay':{'label':'FAUCETPAY / MICRO WALLET','headline':['Where small','rewards collect.'],'sub':'Faucet directory and separate Earn tools','images':['/assets/evidence/catalog.webp','/assets/evidence/field-earn-faucetpay-earn-menu.webp'],'captions':['Faucet catalogue','Earn menu'],'color':'#79caff','layout':'split'},
  'binance':{'label':'BINANCE / WITHOUT TRADING','headline':['Move crypto.','Learn more.'],'sub':'Receiving networks and conditional reward tasks','images':['/assets/evidence/review-binance-network-selector.jpeg','/assets/evidence/review-binance-rewards-hub.png'],'captions':['Network selector','Rewards Hub'],'color':'#f9db38','layout':'wide'}
 })
 for k,v in extra.items():render(k,v,R/'assets/platform-covers'/f'{k}.webp',1200,675)
