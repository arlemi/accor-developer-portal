# Reference
## ProductsAccommodations
<details><summary><code>client.products_accommodations.<a href="src/arlemi_postman/products_accommodations/client.py">get_catalog_v1hotels_id_products_accommodations</a>(...) -> ProductsAccommodationsDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get product accommodation by hotel code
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

client.products_accommodations.get_catalog_v1hotels_id_products_accommodations(
    id_path_param="id",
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

**id_path_param:** `str` — Hotel unique identifier also named hotel code at Accor
    
</dd>
</dl>

<dl>
<dd>

**id_query:** `typing.Optional[str]` — A comma-separated list of accommodation IDs ex: QED,KGB
    
</dd>
</dl>

<dl>
<dd>

**all_distribution_channels:** `typing.Optional[bool]` 

 A query parameter that forces all types of accommodations to be shown
##### by default (when no param is specified) or when param is equal ==False, only accommodations that were meant to be distributed on all.com are shown.
##### Use this param to show Resaweb accommodations on top of ALL
    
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

