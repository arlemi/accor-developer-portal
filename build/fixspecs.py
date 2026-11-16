import os,re,json,glob,yaml,copy
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def esc(t):
    out=[];fence=False
    for ln in t.split('\n'):
        if ln.lstrip().startswith('```'): fence=not fence; out.append(ln); continue
        if fence: out.append(ln); continue
        parts=re.split(r'(`[^`]*`)',ln)
        for i in range(0,len(parts),2):
            p=parts[i].replace('\\{','{').replace('\\}','}')
            parts[i]=p.replace('{','\\{').replace('}','\\}')
        out.append(''.join(parts))
    return '\n'.join(out)
def walk(o,fn,path=''):
    if isinstance(o,dict):
        for k,v in list(o.items()):
            if k=='description' and isinstance(v,str): o[k]=fn(v)
            elif k in('example','examples','default','enum'): continue
            else: walk(v,fn,path+'/'+str(k))
    elif isinstance(o,list):
        for x in o: walk(x,fn,path)
def refs(o,acc):
    if isinstance(o,dict):
        for k,v in o.items():
            if k=='$ref' and isinstance(v,str) and v.startswith('#/'): acc.add(v)
            else: refs(v,acc)
    elif isinstance(o,list):
        for x in o: refs(x,acc)
def resolve(d,ref):
    cur=d
    for p in ref[2:].split('/'):
        p=p.replace('~1','/').replace('~0','~')
        if isinstance(cur,dict) and p in cur: cur=cur[p]
        else: return False
    return True
rep=[]
for f in sorted(glob.glob(ROOT+'/fern/apis/*/spec.*')):
    isj=f.endswith('.json')
    raw=open(f).read()
    if '\t' in raw and not isj: rep.append((f,'tabs'))
    d=json.loads(raw) if isj else yaml.safe_load(raw)
    before=json.dumps(d,default=str)
    walk(d,esc)
    acc=set(); refs(d,acc)
    miss=[r for r in acc if not resolve(d,r)]
    for r in miss:
        rep.append((os.path.basename(os.path.dirname(f)),'unresolved '+r))
        cur=d
        parts=r[2:].split('/')
        for p in parts[:-1]: cur=cur.setdefault(p,{})
        cur[parts[-1]]={'type':'object','description':'Stub added: schema missing in the published specification.'}
    # hoist refs to paths? report
    for r in acc:
        if r.startswith('#/paths') or r.startswith('#/definitions'): rep.append((f,'bad ref '+r))
    if json.dumps(d,default=str)!=before or miss:
        if isj: open(f,'w').write(json.dumps(d,indent=2,ensure_ascii=False))
        else: yaml.safe_dump(d,open(f,'w'),sort_keys=False,allow_unicode=True,width=10000)
for r in rep: print(r)
print('done')
