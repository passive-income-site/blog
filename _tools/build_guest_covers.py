"""Four original editorial covers built from public first-hand captures.
Pass Website root as first arg; uses source files already in assets/evidence.
No live account or earnings simulation. Crops are used only as editorial windows.
"""
from pathlib import Path
import sys
from PIL import Image, ImageDraw, ImageFont, ImageOps
P=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else Path(__file__).resolve().parents[1]
W,H=960,540;root=P
out=root/'assets/platform-covers';out.mkdir(exist_ok=True,parents=True)
fonts=Path('/usr/share/fonts/truetype/artifacts')
font_paths={
 'head':root/'assets/fonts/BarlowCondensed_700Bold.ttf',
 'ui':fonts/'space-grotesk/SpaceGrotesk_700Bold.ttf',
 'mono':fonts/'dm-mono/DMMono_400Regular.ttf',
 'body':fonts/'manrope/Manrope_700Bold.ttf'}
if not font_paths['head'].exists():font_paths['head']=fonts/'barlow-condensed/BarlowCondensed_700Bold.ttf'
for k in ('ui','mono','body'):
 if not font_paths[k].exists():
  font_paths[k]=Path('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf' if k!='mono' else '/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf')
 if not font_paths[k].exists():font_paths[k]=font_paths['head']
def F(k,size):return ImageFont.truetype(str(font_paths[k]),size)
def image(platform,name):return Image.open(root/'assets/evidence'/f'review-2026-12-25-{platform}-{name}.webp').convert('RGB')
def base(ac):
 img=Image.new('RGB',(960,540),'#0c1017');d=ImageDraw.Draw(img);d.rectangle((0,0,960,8),fill=ac);return img,d
def t(d,x,y,s,size=24,c='#ecf5ff',font='ui',anchor=None):d.text((x,y),s,fill=c,font=F(font,size),anchor=anchor)
def crop_box(im,box):return im.crop(box)
def panel(img,source,box,*,crop=None,fit='contain',bg='#192432'):
 x,y,w,h=box;d=ImageDraw.Draw(img);d.rectangle((x,y,x+w,y+h),fill=bg,outline='#3a4c61',width=2)
 if crop:source=crop_box(source,crop)
 p=ImageOps.fit(source,(w-4,h-4),method=Image.Resampling.LANCZOS) if fit=='cover' else ImageOps.contain(source,(w-4,h-4),method=Image.Resampling.LANCZOS)
 img.paste(p,(x+(w-p.width)//2,y+(h-p.height)//2))
def tag(d,x,y,s,c='#ffd04f',bg='#192537'):
 box=d.textbbox((x,y),s,font=F('mono',15));w=box[2]-box[0]+22
 d.rounded_rectangle((x,y,x+w,y+30),radius=4,fill=bg);t(d,x+10,y+7,s,15,c,'mono')
def foot(img,ac,source):
 d=ImageDraw.Draw(img);d.rectangle((0,500,960,540),fill='#080d14');t(d,24,512,'ALLPASSIVE / PLATFORM GUIDE',15,'#d8e2ec','mono');t(d,936,512,source,13,ac,'mono',anchor='ra')
# BeeFarm: identity + genuine room demo and actual shop sprites, all clearly editorial source windows.
ac='#ffc965';img,d=base(ac)
t(d,26,32,'BEEFARM',21,ac,'mono');t(d,26,62,'IDLE MINING GAME',15,'#b4c3da','mono')
t(d,26,116,'Build a hive.',67,'#f5f7fc','head');t(d,26,185,'Collect honey.',67,ac,'head');t(d,26,254,'Then what?',67,'#f5f7fc','head')
tag(d,27,353,'HONEY / BANK / USDT',ac,'#253142')
room=image('beefarm','hive-room-guest')
panel(img,room,(458,22,478,314),crop=(0,0,632,435),fit='cover',bg='#755129')
d=ImageDraw.Draw(img);tag(d,472,34,'GUEST HIVE / DEMO',ac,'#151421')
bees=image('beefarm','bee-shop-worker-pollen')
panel(img,bees,(458,350,478,126),crop=(15,132,617,246),fit='cover',bg='#261c30')
d=ImageDraw.Draw(img);t(d,472,455,'ACTUAL SHOP BEES',13,'#fcf1d8','mono')
foot(img,ac,'25 DEC 2026 / GUEST UI');img.save(out/'beefarm.webp','WEBP',quality=94)
# Subterra: show actual first-day art panels and the actual five pool chapter, not fake gameplay.
ac='#64ecd6';img,d=base(ac)
t(d,28,30,'SUBTERRA / VIRTUAL MINING',19,ac,'mono');t(d,28,82,'Starter miner.',64,'#f5f7fc','head');t(d,28,149,'Which pool?',75,ac,'head')
tag(d,28,244,'DEFAULT: SUBT',ac);tag(d,28,285,'SWITCH TO A COIN',ac)
first=image('subterra','first-day-official-guide')
pool=image('subterra','five-coin-pools-official-guide')
panel(img,first,(444,20,492,290),crop=(15,85,579,407),fit='cover',bg='#231c18')
panel(img,pool,(444,320,492,162),crop=(0,0,592,220),fit='cover',bg='#1b2527')
d=ImageDraw.Draw(img)
t(d,30,374,'4 STARTER TASKS',16,'#d8ede7','mono')
t(d,30,406,'5 COIN POOLS',16,'#d8ede7','mono')
foot(img,ac,'OFFICIAL GUIDE / 25 DEC');img.save(out/'subterra.webp','WEBP',quality=94)
# SatoFlow: crop only the public validation and earnings rules, label the dynamic threshold separately.
ac='#68ccff';img,d=base(ac)
t(d,28,28,'SATOFLOW / PAID TO PROMOTE',19,ac,'mono')
t(d,28,74,'A valid visit.',70,'#f2f8fe','head');t(d,28,146,'Not an impression.',58,ac,'head')
rules=image('satoflow','platform-rules-guest')
panel(img,rules,(28,251,520,226),crop=(0,37,386,212),fit='contain',bg='#172538')
d=ImageDraw.Draw(img);tag(d,42,262,'PUBLIC RATE + VALIDATION',ac,'#192f42')
for y,k,value in [(270,'WAIT','8 SECONDS'),(338,'FREQUENCY','1 / IP / DAY'),(405,'WITHDRAWAL','100 SAT MIN')]:
 t(d,580,y,k,14,'#a5bdd2','mono');t(d,580,y+23,value,30,ac,'head')
foot(img,ac,'DYNAMIC RATE / 25 DEC');img.save(out/'satoflow.webp','WEBP',quality=94)
# ZerAds: actual ad catalogue format window and network bid row; bold mechanic rather than payout claim.
ac='#74e7a8';img,d=base(ac)
t(d,28,28,'ZERADS / AD NETWORK',19,ac,'mono')
t(d,28,76,'Buy ads.',72,'#f5f7fc','head');t(d,28,151,'Publishers earn.',61,ac,'head')
formats=image('zerads','public-ad-format-choices')
# Exact public format choices are shown in the capture, with the actual text visible.
panel(img,formats,(584,19,348,158),crop=(0,142,632,260),fit='contain',bg='#243340')
d=ImageDraw.Draw(img);tag(d,603,31,'CHOOSE THE AD FORMAT',ac,'#1c2c39');t(d,591,190,'DAY / CPM / CPC / PTC',16,ac,'mono')
bids=image('zerads','network-bids-catalogue')
panel(img,bids,(28,249,904,188),fit='contain',bg='#1a2931')
d=ImageDraw.Draw(img);t(d,28,459,'IMPRESSIONS   /   CLICKS   /   BIDS',18,'#dae9f2','mono')
foot(img,ac,'PUBLIC CATALOGUE / 25 DEC');img.save(out/'zerads.webp','WEBP',quality=94)
# review board, not a website asset; input images are genuine and covers are original editorial compositions.
board=Image.new('RGB',(1960,1154),'#080d14');d=ImageDraw.Draw(board);t(d,22,12,'ALLPASSIVE / NEW SOURCE-BASED COVERS',29,'#ffe464','ui')
for i,n in enumerate(['beefarm','subterra','satoflow','zerads']):
 p=Image.open(out/(n+'.webp'));board.paste(p,(12+i%2*976,52+i//2*548))
if len(sys.argv)>2:board.save(Path(sys.argv[2]),quality=92)
print('rendered four source-based covers')
