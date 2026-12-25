"""Apply the selected AllPassive card layout to generated homepage and field-notes.
Stdlib only. Alters card markup and stylesheet links, never article/guide bodies,
source research, referrals, canonical URIs or data-search. Idempotent."""
from pathlib import Path
import re,json,html,sys,argparse
H=html.escape
def q(s):return H(str(s),quote=True)
def read_data(r):return json.loads((r/'_data/review/card-copy.json').read_text())
def insert_link(text):
 if '/ap-cards.css?v=3' not in text:
  text=text.replace('</head>','<link rel="stylesheet" href="/ap-cards.css?v=3"></head>',1)
 return text
def body_classes(text,remove,new):
 m=re.search(r'<body\b[^>]*\bclass="([^"]*)"[^>]*>',text)
 if not m:raise ValueError('Expected source body class')
 old=m.group(1).split()
 cls=' '.join([v for v in old if v not in remove]+new)
 return text[:m.start(1)]+cls+text[m.end(1):]
def set_accent(open_tag,accent):
 if re.search(r'\bstyle="[^"]*"',open_tag):
  return re.sub(r'(--card-accent:)[^;" ]+',lambda m:m.group(1)+accent,open_tag)
 return open_tag[:-1]+f' style="--card-accent:{accent}">'
def photo(v):
 # All card art is a visual crop of existing source imagery; not account earnings.
 alt=f"{v.get('name',v['type'])} — illustrative crop of real interface or published source evidence"
 return f'<img class="card-photo" src="/assets/card-art/{q(v["id"])}.webp" width="960" height="720" alt="{q(alt)}" loading="lazy" decoding="async">'
def footer(label):
 return f'<span class="card-read">{q(label)} <b aria-hidden="true" class="arrow-icon"></b></span>'
def platform_body(v):
 mark=f'<img class="mini-mark" src="{q(v["mark"])}" width="82" height="28" alt="" loading="lazy">' if v.get('mark') else ''
 return photo(v)+f'<div class="r-card-body"><div class="card-identity">{mark}<span class="r-card-type">{q(v["type"])}</span></div><h3 class="r-card-name">{q(v["name"])}</h3><p class="card-hook">{q(v["hook"])}</p><p class="card-desc">{q(v["summary"])}</p>{footer("Explore guide")}</div>'
def story_body(v,heading='h2'):
 return photo(v)+f'<div class="story-body"><span class="caption-type">{q(v["type"])}</span><{heading}>{q(v["title"])}</{heading}><p>{q(v["summary"])}</p>{footer("Read the experiment")}</div>'
def apply(root):
 r=Path(root)
 data=read_data(r);pmap={v['id']:v for v in data['platforms']};smap={v['path']:v for v in data['stories']}
 style=json.loads((r/'_data/review/card-style.json').read_text())
 platform_mode=style.get('platforms','gallery');story_mode=style.get('field_notes','dossiers')
 assert platform_mode in ('gallery','dossiers') and story_mode in ('gallery','dossiers')
 files={k:r/k for k in ['index.html','field-notes.html']}
 for v in [*pmap.values(),*smap.values()]:
  if not (r/'assets/card-art'/(v['id']+'.webp')).is_file():raise FileNotFoundError(v['id'])
 pages={k:p.read_text() for k,p in files.items()}
 index=pages['index.html'];field=pages['field-notes.html']
 if '/ap-dark-review.css' not in index or '/ap-dark-review.css' not in field:raise ValueError('This patch requires AllPassive dark review foundation.')
 index=body_classes(insert_link(index),['ap-card-home','ap-platform-gallery','ap-platform-dossiers'],['ap-card-home','ap-platform-'+platform_mode])
 field=body_classes(insert_link(field),['ap-card-fieldnotes','ap-story-gallery','ap-story-dossiers'],['ap-card-fieldnotes','ap-story-'+story_mode])
 field=re.sub(r'(<meta name="theme-color" content=")[^"]+(")',r'\g<1>#0c1017\2',field,count=1)
 # Match the approved field-note landing header; title/canonical metadata remains unchanged.
 field=field.replace('<span class="label">THE ALLPASSIVE NOTEBOOK</span><h1>Follow the experiment.</h1><p>My experiments with real screenshots, video frames and the actual records that help me decide what to do next.</p>','<span class="label">REAL EXPERIENCES</span><h1>Field notes<span class="field-dot">.</span></h1><p>What I tried. What the actual records show. Start with the experiment that interests you.</p>',1)

 pseen=set();hseen=set();fseen=set()
 # All top-level card links use their existing true route. No metadata touched.
 def home_card(m):
  tag=m.group(1);orig=m.group(0)
  href=re.search(r'\bhref="([^"]+)"',tag)
  if not href:return orig
  u=href.group(1)
  platform=re.fullmatch(r'/platform-(.+)\.html',u)
  if platform and re.search(r'\bdata-card(?:[\s=>])',tag):
   id=platform.group(1)
   if id not in pmap:return orig
   if id in pseen:raise ValueError('Duplicate platform '+id)
   pseen.add(id);v=pmap[id]
   return set_accent(tag,v['accent'])+platform_body(v)+'</a>'
  if u in smap and not re.search(r'\bdata-card(?:[\s=>])',tag):
   if u in hseen:raise ValueError('Duplicate home story '+u)
   v=smap[u];hseen.add(u)
   tag=re.sub(r'class="r-card(?: r-story-card)?"','class="r-card r-story-card"',tag)
   return set_accent(tag,v['accent'])+story_body(v,'h3')+'</a>'
  return orig
 # Match only known cards, not navigation links or evidence pictures.
 index=re.sub(r'(<a\b[^>]*\bclass="r-card(?: r-story-card)?"[^>]*>).*?</a>',home_card,index,flags=re.S)
 if pseen!=set(pmap):raise ValueError(f'Expected {len(pmap)} platforms, matched {len(pseen)}; difference {set(pmap)-pseen}')
 if len(hseen)!=3:raise ValueError(f'Expected 3 homepage stories, got {len(hseen)}')
 def field_card(m):
  tag=m.group(1);u=re.search(r'\bhref="([^"]+)"',tag).group(1)
  if u not in smap:raise ValueError('Unknown field note '+u)
  if u in fseen:raise ValueError('Duplicate field note '+u)
  fseen.add(u);v=smap[u]
  return set_accent(tag,v['accent'])+story_body(v)+'</a>'
 field=re.sub(r'(<a\b[^>]*\bclass="archive-card"[^>]*>).*?</a>',field_card,field,flags=re.S)
 if fseen!=set(smap):raise ValueError(f'Expected {len(smap)} stories, matched {len(fseen)}; difference {set(smap)-fseen}')
 # Prepare and validate everything before writing.
 for name,content in [('index.html',index),('field-notes.html',field)]:
  old=pages[name]
  canon=lambda t:re.findall(r'<link rel="canonical"[^>]+>',t)
  if canon(old)!=canon(content):raise ValueError('Canonical changed for '+name)
  if sorted(re.findall(r'href="https?://[^"]+"',old))!=sorted(re.findall(r'href="https?://[^"]+"',content)):raise ValueError('External link changed for '+name)
  if re.search(r'rotate\s*4\s*'+'all',content,re.I):raise ValueError('Retired public brand present')
 files['index.html'].write_text(index)
 files['field-notes.html'].write_text(field)
 return {'platform_cards':len(pseen),'field_notes':len(fseen),'homepage_stories':len(hseen),'platform_layout':platform_mode,'field_notes_layout':story_mode}
def install_generator_hook(root):
 p=Path(root)/'_tools/build_dark_review.py';txt=p.read_text()
 marker='# Apply selected card layout after regenerating pages.'
 if marker not in txt:
  # Generator is run directly, so its own _tools directory is importable.
  p.write_text(txt.rstrip()+f'\n\n{marker}\nfrom apply_card_redesign import apply as apply_cards\nprint(apply_cards(R))\n')
if __name__=='__main__':
 parser=argparse.ArgumentParser()
 parser.add_argument('website',nargs='?',default=str(Path(__file__).resolve().parents[1]))
 parser.add_argument('--install-generator-hook',action='store_true')
 args=parser.parse_args()
 print(json.dumps(apply(args.website)))
 if args.install_generator_hook:install_generator_hook(args.website)
