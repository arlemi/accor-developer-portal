import ssl,re,sys,urllib.request,urllib.parse,os,json,html
B='https://developer.accor.com'
H={'User-Agent':'Mozilla/5.0'}
def get(u):
    try:
        r=urllib.request.urlopen(urllib.request.Request(u,headers=H),timeout=30,context=ssl._create_unverified_context())
        return r.read(), r.headers.get('content-type','')
    except Exception as e:
        return None,str(e)
seen={};q=['/','/api-portfolio','/workflows','/blog','/contact','/status','/legal_notice','/terms_of_service','/terms_of_use','/search']
os.makedirs('pages',exist_ok=True)
while q:
    p=q.pop(0)
    if p in seen: continue
    b,ct=get(B+p)
    seen[p]=ct
    if b is None or 'html' not in ct: continue
    t=b.decode('utf8','replace')
    open('pages/'+re.sub(r'[^A-Za-z0-9_-]','_',p.strip('/') or 'home')+'.html','w').write(t)
    for h in re.findall(r'href="([^"#]+)"',t):
        h=html.unescape(h)
        u=urllib.parse.urljoin(B+p,h)
        pu=urllib.parse.urlparse(u)
        if pu.netloc not in ('developer.accor.com',''): continue
        path=pu.path+('?'+pu.query if pu.query and 'page=' in pu.query else '')
        if re.search(r'^/(user|saml|basket|themes|sites|modules|core|node/add|search)',pu.path): 
            if not pu.path.startswith('/sites/default/files') or not re.search(r'\.(ya?ml|json)$',pu.path): continue
        if path not in seen: q.append(path)
print(len(seen))
json.dump(seen,open('seen.json','w'),indent=0)
for k,v in sorted(seen.items()): print(k,v[:25])
