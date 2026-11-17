# Reference
<details><summary><code>client.<a href="src/arlemi_postman/client.py">list_of_typologies_assets_for_a_brand</a>(...) -> GetEcomV1AssetsTypologyResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

retrieve for a specific brand all available searched typologies assets under the AEM DAM.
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

client.list_of_typologies_assets_for_a_brand(
    brand="brand",
    typologie="typologie",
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

**brand:** `str` — The target brand from which we want to retrieve assets
    
</dd>
</dl>

<dl>
<dd>

**typologie:** `str` — The typology of the assets
    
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

