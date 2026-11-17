# Reference
## HotelsRates
<details><summary><code>client.hotels_rates.<a href="src/arlemi_postman/hotels_rates/client.py">post_catalog_v1hotels_id_rates</a>(...) -> Rates</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get rate-related information by hotel code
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
from arlemi_postman.hotels_rates import RatesInRatesItem

client = ArlemiPostmanApi(
    api_key="<value>",
    environment=ArlemiPostmanApiEnvironment.DEFAULT,
)

client.hotels_rates.post_catalog_v1hotels_id_rates(
    id="id",
    rates=[
        RatesInRatesItem()
    ],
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

**id:** `str` — Accor hotel identifier
    
</dd>
</dl>

<dl>
<dd>

**rates:** `typing.List[RatesInRatesItem]` 
    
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

