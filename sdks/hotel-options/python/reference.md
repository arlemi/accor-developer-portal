# Reference
## HotelsOptions
<details><summary><code>client.hotels_options.<a href="src/arlemi_postman/hotels_options/client.py">get_catalog_v1hotels_id_options</a>(...) -> Options</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get options descriptive content by hotel code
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

client.hotels_options.get_catalog_v1hotels_id_options(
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

**id:** `str` — Hotel unique identifier also named hotel code at Accor
    
</dd>
</dl>

<dl>
<dd>

**all_distribution_channels:** `typing.Optional[bool]` 

 A query parameter that forces all types of options to be shown
##### by default (when no param is specified) or when param is equal ==False, only options that were meant to be distributed on all.com are shown.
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

