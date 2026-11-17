# Reference
## Medias
<details><summary><code>client.medias.<a href="src/arlemi_postman/medias/client.py">get_hotels_medias</a>(...) -> typing.List[MediaDto]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Find hotel's medias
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

client.medias.get_hotels_medias(
    id="id",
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

**id:** `str` — Hotel identifier
    
</dd>
</dl>

<dl>
<dd>

**category:** `typing.Optional[GetCatalogV1HotelsIdMediasRequestCategory]` — Media Category
    
</dd>
</dl>

<dl>
<dd>

**type:** `typing.Optional[GetCatalogV1HotelsIdMediasRequestType]` — Media type
    
</dd>
</dl>

<dl>
<dd>

**with_product_code:** `typing.Optional[bool]` — Filter the media whether they have a product code or not
    
</dd>
</dl>

<dl>
<dd>

**enable_metadata:** `typing.Optional[bool]` — Enable metadata to be shown is api response
    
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

