import os,re,json,glob,shutil,html,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import convert as C
from catalog import A,CAT
ROOT=C.ROOT; D=C.D; F=ROOT+'/fern'
meta=json.load(open(ROOT+'/build/spec_meta.json'))
def slugify(s): return re.sub(r'[^a-z0-9]+','-',s.lower()).strip('-')
catslug={c:slugify(c) for c,_ in CAT}
# ---- collect api sub pages
pages={}   # slug -> {sub: html file}
for fn in glob.glob(C.P+'/api-portfolio_*.html'):
    b=os.path.basename(fn)[:-5]
    m=re.match(r'api-portfolio_(.+?)_([^_]+)$',b)
    if not m: continue
    pages.setdefault(m.group(1),{})[m.group(2)]=fn
# extra pages fetched through the browser (see build/extra)
for fn in glob.glob(ROOT+'/build/extra/*.html'):
    b=os.path.basename(fn)[:-5]; slug,sub=b.split('__')
    pages.setdefault(slug,{})[sub]=fn
swagger_ids=set()
for k,v in meta.items():
    swagger_ids.add((v['slug'],None))
specpage={}  # slug -> set of swagger sub ids
import json as _j
sj=_j.load(open(ROOT+'/crawl/specs.json'))
for u,(n,s,pgs) in sj.items():
    for pg in pgs:
        m=re.match(r'api-portfolio_(.+?)_([^_]+)\.html$',pg)
        specpage.setdefault(m.group(1),set()).add(m.group(2))
specpage.setdefault('hotel-inventory',set()).add('102')
# ---- link map (before conversion)
def sec_path(slug):
    return f"/api-portfolio/{catslug[A[slug][1]]}/{slug}"
sub_title={}
doc_pages={}  # slug -> list of (sub,title,filename)
for slug,subs in pages.items():
    if slug not in A: continue
    lst=[]
    for sub,fn in subs.items():
        if sub in specpage.get(slug,()): continue
        lst.append((sub,fn))
    def order(x):
        s=x[0]
        if s=='changelog' or s.startswith('changelog'): return (3,s)
        if s.startswith('how-use-it') or s.startswith('how-interpret'): return (1,s)
        if s.startswith('api-description') or s==slug or s in('accommodation','media','accor-referential','hotel-events','hotel-options','hotel-policies','hotel-rates','hotel-surroundings','hotel-taxes','hotel-inventory','facilities','properties','restaurants-v2','referential-v2'): return (0,s)
        return (2,s)
    lst.sort(key=order)
    doc_pages[slug]=lst
for slug,lst in doc_pages.items():
    for sub,fn in lst: C.LINKMAP[(slug,sub)]=f"{sec_path(slug)}/{slugify(sub)}"
    if lst: C.LINKMAP[(slug,None)]=C.LINKMAP[(slug,lst[0][0])]
for slug in A:
    for sid in specpage.get(slug,()): C.LINKMAP[(slug,sid)]=f"{sec_path(slug)}/api-reference"
C.LINKMAP[('easy-customer','referentials')]=sec_path('customer-information')+'/referentials'
C.LINKMAP[('easy-authentication','description')]=sec_path('authentication')+'/api-description'
# ---- convert api doc pages
def fm(title,slug=None,desc=None,extra=''):
    s='---\ntitle: '+json_q(title)+'\n'
    if desc: s+='description: '+json_q(desc)+'\n'
    return s+extra+'---\n\n'
def json_q(s): return json.dumps(s,ensure_ascii=False)
def write(path,txt):
    os.makedirs(os.path.dirname(path),exist_ok=True); open(path,'w').write(txt)
def img_fix(md,depth): return md.replace('@@IMG@@','../'*depth+'assets/img/')
nav_cats={c:[] for c,_ in CAT}
count=0
for slug,(title,cat,status,ver,desc) in A.items():
    items=[]
    d=f'{D}/api/{slug}'
    for idx,(sub,fn) in enumerate(doc_pages.get(slug,[])):
        t,md=C.page_to_md(fn)
        if md is None or len(md)<15: continue
        pt=(t or sub).strip()
        low=pt.lower()
        if low in('api description','changelog') or low.startswith('changelog'): pt={'api description':'Overview'}.get(low,'Changelog')
        if low.startswith('how to use'): pt='How to use it'
        if idx==0 and pt not in('Overview',) and not low.startswith('how'): pt='Overview' if low==title.lower() or low==sub.replace('-',' ') else pt
        fnm=f'{d}/{slugify(sub)}.mdx'
        body=img_fix(md,2)
        write(fnm,fm(pt,slugify(sub))+body+'\n')
        items.append({'page':pt,'path':f'docs/api/{slug}/{slugify(sub)}.mdx','slug':slugify(sub)})
        count+=1
    nav_cats[cat].append((slug,items))
print('api doc pages',count)
json.dump({k:[(s,i) for s,i in v] for k,v in nav_cats.items()},open(ROOT+'/build/nav_cats.json','w'),indent=1)
