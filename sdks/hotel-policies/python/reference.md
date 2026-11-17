# Reference
## HotelsPolicies
<details><summary><code>client.hotels_policies.<a href="src/arlemi_postman/hotels_policies/client.py">post_catalog_v1hotels_hotel_id_policies</a>(...) -> Policies</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get rate-related policies information by hotel code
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
from arlemi_postman.hotels_policies import PoliciesInRate

client = ArlemiPostmanApi(
    api_key="<value>",
    environment=ArlemiPostmanApiEnvironment.DEFAULT,
)

client.hotels_policies.post_catalog_v1hotels_hotel_id_policies(
    hotel_id="hotel_id",
    rate=PoliciesInRate(
        id="id",
    ),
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

**rate:** `PoliciesInRate` 
    
</dd>
</dl>

<dl>
<dd>

**policy_codes:** `typing.Optional[typing.List[str]]` 
    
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

