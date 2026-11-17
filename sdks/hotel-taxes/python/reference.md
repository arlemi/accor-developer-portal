# Reference
## HotelsTaxes
<details><summary><code>client.hotels_taxes.<a href="src/arlemi_postman/hotels_taxes/client.py">get_catalog_v1hotels_hotel_id_taxes</a>(...) -> Taxes</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get tax-related information by hotel code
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

client.hotels_taxes.get_catalog_v1hotels_hotel_id_taxes(
    hotel_id="hotel_id",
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

**hotel_id:** `str` — Accor hotel identifier
    
</dd>
</dl>

<dl>
<dd>

**id:** `typing.Optional[str]` — A comma-separated list of accommodation IDs ex: TAX1,TAX2
    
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

