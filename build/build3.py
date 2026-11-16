import os,sys,re,json,shutil,html,yaml
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import build2 as B2
from build2 import *
import convert as C
nav_cats=B.nav_cats
ASSETS=D+'/assets'
# ---------- images
def dl(path,name):
    import requests
    dst=ASSETS+'/'+name
    if not os.path.exists(dst):
        r=requests.get('https://developer.accor.com'+path,headers=C.HDR,verify=False,timeout=60); r.raise_for_status()
        open(dst,'wb').write(r.content)
dl('/sites/default/files/styles/desktop/public/2023-02/Accor_get_started_3.png.webp','hero.webp')
dl('/themes/custom/accor/logo.svg','logo.svg')
dl('/themes/custom/accor/favicon.ico','favicon.ico')
logo=open(ASSETS+'/logo.svg').read()
open(ASSETS+'/logo-dark.svg','w').write(re.sub(r'fill="#17174B"','fill="#FFFFFF"',logo))
# blog covers
covers={}
import requests
for i,(s,t,dsc) in enumerate(B2.blog): pass
cover_src={'all-accor-mcp-connector':'/sites/default/files/styles/desktop/public/2026-06/mcp2.png.webp','notifications-how-subscribe':'/sites/default/files/styles/desktop/public/2024-04/5.png.webp','partner-guide':'/sites/default/files/styles/desktop/public/2023-08/partner%20guide_0.png.webp'}
for s,p in cover_src.items():
    try: dl(p,f'blog-{s}.webp'); covers[s]=f'blog-{s}.webp'
    except Exception as e: print('cover fail',s,e)
# ---------- helpers
def n_status(s): return 'live' if s=='Live' else 'soon'
catinfo=dict(CAT)
def first_page(slug):
    items=dict(nav_cats_flat)[slug]
    return C.LINKMAP.get((slug,None)) or (sec_path(slug)+'/api-reference')
nav_cats_flat=[(s,i) for c in nav_cats.values() for s,i in c]
def card(slug):
    t,cat,st,ver,desc=A[slug]
    ref=slug in meta
    href=first_page(slug) if slug!='hotel-inventory' else sec_path(slug)+'/hotel-inventory'
    links=f'<a className="acc-link" href="{href}">Documentation</a>'
    if ref: links+=f'<a className="acc-link" href="{sec_path(slug)}/api-reference">API reference</a>'
    v=f'<span className="acc-ver">v{ver}</span>' if ver else ''
    return (f'<div className="acc-card"><div className="acc-card-top"><span className="acc-badge acc-badge-{n_status(st)}">{st}</span>{v}</div>'
            f'<h3>{html.escape(t)}</h3><p>{html.escape(desc)}</p><div className="acc-card-links">{links}</div></div>')
# ---------- catalog
out=['---\ntitle: API Portfolio\nlayout: custom\nhide-nav-links: true\n---\n','<div className="acc-page">','<div className="acc-pagehead">\n\n<h1>API Portfolio</h1>\n\n<p>Browse all 45 Accor APIs by category. Each API ships with a description, a how-to guide, a changelog and an interactive reference generated from its OpenAPI specification.</p>\n']
out.append('<div className="acc-chips">\n\n'+'\n\n'.join(f'<a href="#{catslug[c]}" className="acc-chip">{html.escape(c)} <b>{len(nav_cats[c])}</b></a>' for c,_ in CAT if nav_cats[c])+'\n\n</div>\n\n</div>\n')
for c,cd in CAT:
    if not nav_cats[c]: continue
    out.append(f'<section id="{catslug[c]}" className="acc-section">\n\n<h2>{html.escape(c)}</h2>\n\n<p className="acc-sub">{html.escape(cd)}</p>\n\n<div className="acc-grid">\n')
    for s,_ in sorted(nav_cats[c],key=lambda x:A[x[0]][0].lower()): out.append(card(s))
    out.append('</div>\n\n</section>\n')
out.append('</div>')
write(D+'/catalog.mdx','\n\n'.join(out)+'\n')
# ---------- home
nspec=len(meta); nops=sum(m['ops'] for m in meta.values())
home=f'''---
title: Build limitless experiences
layout: custom
hide-nav-links: true
---

<div className="acc-hero">
  <div className="acc-hero-inner">
    <div className="acc-hero-copy">
      <span className="acc-eyebrow">Accor Developer Portal</span>
      <h1>Build limitless experiences</h1>
      <p>Enhance your customer journey and your product with Accor APIs.</p>
      <div className="acc-cta">
        <a className="acc-btn acc-btn-primary" href="/api-portfolio/catalog">Browse API Portfolio</a>
        <a className="acc-btn acc-btn-ghost" href="/blog/partner-guide">Getting started</a>
      </div>
    </div>
    <div className="acc-hero-art"><img src="assets/hero.webp" alt="Accor APIs" /></div>
  </div>
</div>

<div className="acc-page">
  <div className="acc-stats">
    <div><b>45</b><span>APIs</span></div>
    <div><b>{nspec}</b><span>OpenAPI specs</span></div>
    <div><b>{nops}</b><span>Operations</span></div>
    <div><b>8</b><span>Categories</span></div>
  </div>

  <div className="acc-two">
    <div className="acc-panel">
      <h3>Are you a developer?</h3>
      <p>Explore our Portfolio to find the APIs you need to build your product. You can get started straight away with your API key in the test environment.</p>
      <a className="acc-link" href="/api-portfolio/catalog">Explore API Portfolio</a>
    </div>
    <div className="acc-panel">
      <h3>Are you a business manager?</h3>
      <p>Explore our workflows to see how our APIs can add value to your customer experiences.</p>
      <a className="acc-link" href="/guides/workflows">Explore Workflows</a>
    </div>
  </div>

  <section className="acc-section">
    <h2>Getting started</h2>
    <p className="acc-sub">Sign up easily and use our APIs for free. You will have your API key in less than 2 minutes.</p>
    <div className="acc-steps">
      <div className="acc-step"><span>1</span><h4>Register</h4><p>Register with your username and email address.</p></div>
      <div className="acc-step"><span>2</span><h4>Create your app</h4><p>Create your app to get your API key.</p></div>
      <div className="acc-step"><span>3</span><h4>Start building</h4><p>Start building your product with Accor services.</p></div>
    </div>
    <div className="acc-cta"><a className="acc-btn acc-btn-primary" href="https://developer.accor.com/user/register">Register</a></div>
  </section>

  <section className="acc-section">
    <h2>Why choosing our APIs?</h2>
    <div className="acc-grid">
      <div className="acc-card"><h3>Customizable journeys</h3><p>Find a wide range of APIs to think your customer journeys around augmented hospitality.</p></div>
      <div className="acc-card"><h3>Self-service</h3><p>Access our APIs in just a few minutes with all the information you need to start building your product.</p></div>
      <div className="acc-card"><h3>Dedicated support</h3><p>Contact us for any question about our APIs, our support team will be happy to help.</p></div>
    </div>
  </section>

  <section className="acc-section">
    <h2>Popular APIs</h2>
    <div className="acc-grid">
{chr(10).join(card(s) for s in ['properties','business-offers','loyalty-burn','payment','customer-information','authentication'])}
    </div>
  </section>

  <section className="acc-about">
    <h2>About us</h2>
    <p>We are far more than a worldwide leader. We are 300,000 hospitality experts placing people at the heart of what we do, and nurturing real passion for service and achievement beyond limits. We take care of millions of guests in our 5,000 addresses.</p>
  </section>
</div>
'''
write(D+'/home.mdx',home)
# ---------- blog index
b=['---\ntitle: Blog\nlayout: custom\nhide-nav-links: true\n---\n','<div className="acc-page">\n\n<div className="acc-pagehead">\n\n<h1>Blog</h1>\n\n<p>Guidelines and news for developers working with Accor APIs.</p>\n\n</div>\n\n<div className="acc-grid">\n']
for s,t,dsc in B2.blog:
    img=f'<img className="acc-cover" src="assets/{covers[s]}" alt="" />' if s in covers else ''
    b.append(f'<a className="acc-card acc-card-link" href="/blog/{s}">{img}<span className="acc-badge acc-badge-live">Guideline</span><h3>{html.escape(t)}</h3><p>{html.escape(dsc)}</p><span className="acc-link">Read more</span></a>')
b.append('</div>\n\n</div>')
write(D+'/blog.mdx','\n\n'.join(b)+'\n')
# ---------- workflows (original page is empty) and status
write(D+'/workflows.mdx',fm('Workflows','workflows')+'''Workflows describe how several Accor APIs combine to deliver a complete customer journey. The original portal lists no published workflow yet.

In the meantime, explore the [API Portfolio](/api-portfolio/catalog) to see what each API can add to your customer experience, or read the [Partner Guide](/blog/partner-guide).
''')
rows='\n'.join(f'| [{A[s][0]}]({first_page(s) if s!="hotel-inventory" else sec_path(s)+"/hotel-inventory"}) | {A[s][1]} | {A[s][2]} | {("v"+A[s][3]) if A[s][3] else ""} |' for s in sorted(A,key=lambda x:A[x][0].lower()))
write(D+'/status.mdx',fm('Status page','status')+f'''All 45 APIs of the portfolio and their lifecycle state. Live service health, incidents and maintenance windows are published on the [original status page](https://developer.accor.com/status).

| API | Category | Status | Version |
| --- | --- | --- | --- |
{rows}
''')
# ---------- docs.yml
def api_section(slug,items):
    t=A[slug][0]
    contents=[{'page':i['page'],'path':i['path'],'slug':i['slug']} for i in items]
    if slug in meta: contents.append({'api':'API reference','api-name':slug,'slug':'api-reference'})
    return {'section':t,'slug':slug,'collapsed':True,'contents':contents}
portfolio=[{'page':'API Catalog','path':'docs/catalog.mdx','slug':'catalog'}]
for c,_ in CAT:
    if not nav_cats[c]: continue
    portfolio.append({'section':c,'slug':catslug[c],'collapsed':True,
        'contents':[api_section(s,i) for s,i in sorted(nav_cats[c],key=lambda x:A[x[0]][0].lower())]})
guides=[{'page':'Home','path':'docs/home.mdx','slug':'home'}]
nav=[{'tab':'home','layout':[{'page':'Home','path':'docs/home.mdx','slug':'home'}]},
     {'tab':'portfolio','layout':portfolio},
     {'tab':'guides','layout':[
        {'section':'Guides','skip-slug':True,'contents':[
           {'page':'Workflows','path':'docs/workflows.mdx','slug':'workflows'},
           {'page':'Status','path':'docs/status.mdx','slug':'status'}]}]},
     {'tab':'blog','layout':[{'page':'All posts','path':'docs/blog.mdx','slug':'all-posts'}]+[{'page':x['page'],'path':x['path'],'slug':x['slug']} for x in B2.blog_nav]},
     {'tab':'legal','layout':[{'section':'Legal','skip-slug':True,'contents':[{'page':x['page'],'path':x['path'],'slug':x['slug']} for x in B2.legal_nav]}]}]
cfg={
 'instances':[{'url':'arlemi-postman.docs.buildwithfern.com'}],
 'title':'Accor Developer',
 'favicon':'docs/assets/favicon.ico',
 'logo':{'light':'docs/assets/logo.svg','dark':'docs/assets/logo-dark.svg','href':'/home','height':34},
 'colors':{'accent-primary':{'light':'#1264a3','dark':'#6db3ee'},
           'background':{'light':'#ffffff','dark':'#0e0d22'}},
 'css':'docs/assets/custom.css',
 'layout':{'searchbar-placement':'header','tabs-placement':'header','page-width':'full','content-width':'900px'},
 'navbar-links':[{'type':'minimal','text':'Status','href':'/guides/status'},
                 {'type':'filled','text':'Register','href':'https://developer.accor.com/user/register'}],
 'tabs':{'home':{'display-name':'Home','slug':''},'portfolio':{'display-name':'API Portfolio','slug':'api-portfolio'},
         'guides':{'display-name':'Guides','slug':'guides'},'blog':{'display-name':'Blog','slug':'blog'},'legal':{'display-name':'Legal','slug':'legal'}},
 'navigation':nav,
 'footer-links':{},
}
cfg.pop('footer-links')
open(F+'/docs.yml','w').write(yaml.safe_dump(cfg,sort_keys=False,allow_unicode=True,width=200))
print('done')
