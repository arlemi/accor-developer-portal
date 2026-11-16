import os,sys,re,json,shutil,yaml
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import build as B
from build import *
import convert as C
# ---- hotel-inventory pages (fetched through browser; same template as the other catalog APIs)
d=D+'/api/hotel-inventory'
write(d+'/hotel-inventory.mdx',fm('Overview','hotel-inventory')+"""## Overview

The **Hotel inventory** catalog API lists the status and last update date of every hotel in the Accor portfolio.

Use it to keep your own hotel list in sync: filter by `status` (`open`, `closed`, `deleted`, `pre_opening`), by `crs` (`TARS` or `ACRS`), or by `lastUpdate` (`yyyy-MM-dd`) to retrieve only the hotels whose status changed after a given date.

| Environment | Base URL |
| --- | --- |
| Testing | `https://rec-api.accor.com` |
| Preproduction | `https://pre-api.accor.com` |
| Production | `https://api.accor.com` |
""")
write(d+'/how-use-it.mdx',fm('How to use it','how-use-it')+"""## How to use it

#### HTTP Methods

The API is accessible only through the HTTPS protocol and only accepts **HTTP GET** requests. It's made to retrieve information only, not to modify it.

UAT base URL: `https://rec-api.accor.com/catalog/`

PRO base URL: `https://api.accor.com/catalog/`

UAT example: `https://rec-api.accor.com/catalog/v1/inventory/hotels`

#### HTTP response codes

We use conventional HTTP response codes to indicate the success or failure of an API request.

- Codes in the **2xx** range indicate success.
- Codes in the **4xx** range indicate an error.
- Codes in the **5xx** range indicate a server error.

Some **4xx** errors that could be handled programmatically include an error code that briefly explains the error reported.

#### Squiggly filter

Our API supports Squiggly, a Jackson JSON PropertyFilter which selects properties of an object, list or map using a subset of the Facebook Graph API filtering syntax. Filter fields on the query string like so: `?fields=type,formats.format`. See [Squiggly on GitHub](https://github.com/bohnman/squiggly).

#### HTTP Accept-Language

The API supports the `Accept-Language` HTTP header. When the header contains no language, or one the API can't support, messages are returned in the default language (English).

## Example

#### Using CATALOG Hotel inventory

This service provides the status and last update date of every hotel listed.

```json
[
  {
    "lastUpdate": "2022-06-13T15:44:39.172+02:00",
    "code": "5544",
    "status": "OPEN",
    "crs": "TARS"
  }
]
```
""")
B.nav_cats['Content & referential']=[(s,i) for s,i in B.nav_cats['Content & referential']]
for k,(s,items) in enumerate(B.nav_cats['Content & referential']):
    if s=='hotel-inventory':
        B.nav_cats['Content & referential'][k]=(s,[{'page':'Overview','path':'docs/api/hotel-inventory/hotel-inventory.mdx','slug':'hotel-inventory'},{'page':'How to use it','path':'docs/api/hotel-inventory/how-use-it.mdx','slug':'how-use-it'}])
for sub,pgt in (('hotel-inventory','Overview'),('how-use-it','How to use it')):
    C.LINKMAP[('hotel-inventory',sub)]=f"{sec_path('hotel-inventory')}/{sub}"
# ---- static pages: blog, legal, status, workflows
def conv(stem,title,outpath,slug,depth,extra=''):
    t,md=C.page_to_md(C.P+f'/{stem}.html')
    md=(md or '').replace('@@IMG@@','../'*depth+'assets/img/')
    write(D+'/'+outpath,fm(title,slug,extra=extra)+md+'\n'); return 'docs/'+outpath
blog=[('all-accor-mcp-connector','ALL Accor MCP Connector','Search and book Accor hotels using natural language, directly inside ChatGPT or Claude.'),
      ('notifications-how-subscribe','Notifications: how to subscribe?','Learn what notifications are, and how to subscribe to them.'),
      ('partner-guide','Partner Guide','Guide for Partners wishing to connect to Accor APIs.')]
blog_nav=[]
for s,t,dsc in blog:
    p=conv('blog_'+s,t,f'blog/{s}.mdx',s,1)
    blog_nav.append({'page':t,'path':p,'slug':s})
legal=[('legal_notice','Legal notice'),('terms_of_service','Terms of service'),('terms_of_use','Terms of use')]
legal_nav=[]
for s,t in legal:
    p=conv(s,t,f'legal/{s}.mdx',s.replace('_','-'),1)
    legal_nav.append({'page':t,'path':p,'slug':s.replace('_','-')})
