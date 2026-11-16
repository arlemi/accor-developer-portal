import json,re,shutil,os,glob,urllib.parse,yaml
C='/Users/arlemi.turpault@postman.com/Fern-Demos/accor/crawl'
F='/Users/arlemi.turpault@postman.com/Fern-Demos/accor/fern'
specs=json.load(open(C+'/specs.json'))
out={}  # apislug -> (file, page slug)
for u,(name,size,pgs) in specs.items():
    for pg in pgs:
        m=re.match(r'api-portfolio_(.+?)_([^_]+)\.html$',pg)
        slug=m.group(1)
        key=slug
        n=2
        while key in out and out[key][0]!=urllib.parse.unquote(name):
            key=f'{slug}-{n}';n+=1
        out[key]=(urllib.parse.unquote(name),m.group(2),u,slug)
out['hotel-inventory']=('Hotel_inventory_1.99_0.yaml','102','https://developer.accor.com/system/files/2026-05/Hotel_inventory_1.99_0.yaml','hotel-inventory')
os.makedirs(F+'/apis',exist_ok=True)
meta={}
for key,(name,sid,u,slug) in sorted(out.items()):
    src=C+'/specs/'+(urllib.parse.quote(name) if os.path.exists(C+'/specs/'+urllib.parse.quote(name)) else name)
    ext='json' if name.endswith('.json') else 'yml'
    d=F+'/apis/'+key; os.makedirs(d,exist_ok=True)
    shutil.copy(src,d+f'/spec.{ext}')
    open(d+'/generators.yml','w').write(f'api:\n  specs:\n    - openapi: spec.{ext}\n')
    s=yaml.safe_load(open(src))
    meta[key]=dict(file=name,title=s['info']['title'],version=str(s['info'].get('version')),openapi=s['openapi'],slug=slug,url=u,paths=len(s.get('paths',{})),ops=sum(1 for p in s.get('paths',{}).values() for m in p if m in('get','put','post','delete','patch','head','options')))
json.dump(meta,open('/Users/arlemi.turpault@postman.com/Fern-Demos/accor/build/spec_meta.json','w'),indent=1)
print(len(meta),sum(m['ops'] for m in meta.values()))
