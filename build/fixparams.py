import os,re,json,glob,yaml,sys
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
norm=lambda s:re.sub(r'[^a-z0-9]','',s.lower())
for f in sorted(glob.glob(ROOT+'/fern/apis/*/spec.*')):
    isj=f.endswith('.json'); d=json.load(open(f)) if isj else yaml.safe_load(open(f))
    ch=0
    for path,item in d.get('paths',{}).items():
        common=item.get('parameters',[]) if isinstance(item,dict) else []
        for m,op in item.items():
            if not isinstance(op,dict) or 'parameters' not in op: continue
            ps=[p for p in common+op['parameters'] if isinstance(p,dict) and 'name' in p]
            seen={}
            for p in ps:
                seen.setdefault(norm(p['name']),[]).append(p)
            for k,l in seen.items():
                if len(l)>1:
                    for p in l[1:]:
                        if p.get('in')!='path' and 'x-fern-parameter-name' not in p:
                            p['x-fern-parameter-name']=p['name']+p['in'].capitalize()+'Param' if False else re.sub(r'[^A-Za-z0-9]','',p['name'])+'_'+p['in']; ch+=1
                            print(os.path.basename(os.path.dirname(f)),path,m,p['name'],p['in'])
    if ch:
        if isj: json.dump(d,open(f,'w'),indent=2,ensure_ascii=False)
        else: yaml.safe_dump(d,open(f,'w'),sort_keys=False,allow_unicode=True,width=10000)
