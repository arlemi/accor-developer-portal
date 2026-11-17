# Reference
<details><summary><code>client.<a href="src/arlemi_postman/client.py">retrieve_the_breadcrumb_for_a_destination</a>(...) -> Breadcrumb</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve the breadcrumb for a destination.
V2 fetches the data from middleware instead of Content Fragments.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from arlemi_postman import ArlemiPostmanApi
from arlemi_postman.environment import ArlemiPostmanApiEnvironment

client = ArlemiPostmanApi(
    api_key="<value>",
    environment=ArlemiPostmanApiEnvironment.DEFAULT,
)

client.retrieve_the_breadcrumb_for_a_destination(
    site_code="all",
    geo_code="V2996",
    lang="en",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**site_code:** `GetEcomV2DestinationBreadcrumbRequestSiteCode` — site code of the destination, will be used to get the domain of the url, and count the number of hotels for a destination
    
</dd>
</dl>

<dl>
<dd>

**geo_code:** `str` — the geo code of the destination
    
</dd>
</dl>

<dl>
<dd>

**lang:** `typing.Optional[str]` — the language of the destination
    
</dd>
</dl>

<dl>
<dd>

**page_type:** `typing.Optional[GetEcomV2DestinationBreadcrumbRequestPageType]` — the page type of the destination, PDP the last entity is POI and the href is empty, PDH the last entity is CITY and the href is not empty
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

