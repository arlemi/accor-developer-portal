import re,os,json,html,urllib.parse,requests,hashlib
from bs4 import BeautifulSoup,NavigableString
from markdownify import MarkdownConverter
import urllib3;urllib3.disable_warnings()
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P=ROOT+'/crawl/pages'; D=ROOT+'/fern/docs'
os.makedirs(D+'/assets/img',exist_ok=True)
HDR={'User-Agent':'Mozilla/5.0'}
imgcache={}
def fetch_img(src):
    u=urllib.parse.urljoin('https://developer.accor.com/',html.unescape(src))
    if u in imgcache: return imgcache[u]
    name=re.sub(r'[^A-Za-z0-9._-]','_',urllib.parse.unquote(urllib.parse.urlparse(u).path.rsplit('/',1)[-1]))
    name=name.replace('.webp','')+('' if re.search(r'\.(png|jpe?g|gif|svg)$',name) else '.png')
    name=hashlib.md5(u.encode()).hexdigest()[:6]+'-'+name
    dst=D+'/assets/img/'+name
    if not os.path.exists(dst):
        try:
            r=requests.get(u,headers=HDR,verify=False,timeout=30)
            if r.status_code!=200: imgcache[u]=None; return None
            open(dst,'wb').write(r.content)
        except Exception: imgcache[u]=None; return None
    imgcache[u]=name; return name
def esc(t):
    parts=re.split(r'(`[^`\n]*`)',t)
    for i in range(0,len(parts),2):
        p=parts[i]
        p=p.replace('\\{','{').replace('\\}','}')
        p=p.replace('{','\\{').replace('}','\\}')
        p=re.sub(r'\]\(<(https?://[^>\s]+)>\)',r'](\1)',p)
        p=re.sub(r'(?<!\()<(https?://[^>\s]+)>',r'[\1](\1)',p)
        p=re.sub(r'<(\|[^>]*\|)>',lambda m:'['+m.group(1).strip('|')+']',p)
        p=p.replace('<','&lt;')
        parts[i]=p
    return ''.join(parts)
LINKMAP={}
def map_link(h):
    if h.startswith(('mailto:','#')): return h
    u=urllib.parse.urlparse(h)
    if u.netloc and 'developer.accor.com' not in u.netloc: return h
    p=u.path.rstrip('/')
    m=re.match(r'^/(?:api-portfolio|api-catalog)/([^/]+)(?:/([^/]+))?$',p)
    if m:
        slug,sub=m.group(1),m.group(2)
        return LINKMAP.get((slug,sub)) or LINKMAP.get((slug,None)) or h
    m=re.match(r'^/blog/([^/]+)$',p)
    if m: return '/blog/'+m.group(1)
    fixed={'/api-portfolio':'/api-portfolio/catalog','/workflows':'/guides/workflows','/status':'/guides/status','/blog':'/blog/all-posts','/legal_notice':'/legal/legal-notice','/terms_of_service':'/legal/terms-of-service','/terms_of_use':'/legal/terms-of-use'}
    if p in fixed: return fixed[p]
    if p=='': return '/'
    if p.startswith(('/sites','/system')): return 'https://developer.accor.com'+u.path
    if p.startswith(('/user','/saml','/basket','/contact','/search','/node','/teams')): return 'https://developer.accor.com'+p
    return h
class MC(MarkdownConverter):
    def convert_pre(s,el,text,parent_tags=None):
        code=el.get_text().strip('\n')
        lang=''
        c=el.find('code'); cls=' '.join(c.get('class',[])) if c else ''
        m=re.search(r'language-(\w+)',cls)
        if m: lang=m.group(1)
        if lang in('apache','php','nohighlight','plaintext','undefined','json'):
            lang='json' if code.lstrip().startswith(('{','[')) else ''
        if lang not in ('http','sh','shell','bash','json','xml','yaml','javascript','java'): lang=''
        fence='````' if '```' in code else '```'
        return f'\n\n{fence}{lang}\n{code}\n{fence}\n\n'
    def convert_img(s,el,text,parent_tags=None):
        src=el.get('src')
        if not src: return ''
        n=fetch_img(src)
        if not n: return ''
        alt=(el.get('alt') or '').replace('[','').replace(']','')
        return f'\n\n![{alt}](@@IMG@@{n})\n\n'
    def convert_a(s,el,text,parent_tags=None):
        href=html.unescape(el.get('href') or '')
        if not text.strip() or not href: return text
        return f'[{text.strip()}]({map_link(href)})'
def clean(m):
    for t in m.find_all(['script','style','noscript','form','button','svg','nav']): t.decompose()
    for t in m.select('.visually-hidden,.subscribe-button-wrapper'): t.decompose()
    for t in m.find_all(string=lambda x:isinstance(x,NavigableString) and 'IP Navigation' in x): t.extract()
    return m
def page_to_md(fn):
    s=BeautifulSoup(open(fn).read(),'html.parser')
    m=s.select_one('main div.layout-content') or s.select_one('main')
    if not m: return None,None
    title=(s.title.get_text() if s.title else '').split('|')[0].strip()
    clean(m)
    for h in m.find_all('h1'): h.name='h2'
    md=MC(heading_style='ATX',bullets='-').convert_soup(m)
    md=re.sub(r'\n{3,}','\n\n',md.replace('\xa0',' ')).strip()
    out=[];fence=None
    for ln in md.split('\n'):
        mm=re.match(r'^(`{3,})',ln)
        if mm:
            if fence is None: fence=mm.group(1)
            elif ln.strip()==fence: fence=None
            out.append(ln); continue
        out.append(ln if fence else esc(ln))
    md='\n'.join(out)
    md=re.sub(r'\]\(\[(https?://[^\]\s]+)\]\(\1\)\)',r'](\1)',md)
    return title,md
