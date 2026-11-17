# Reference
## LoyaltyReferralsApiReference
<details><summary><code>client.loyalty_referrals_api_reference.<a href="src/arlemi_postman/loyalty_referrals_api_reference/client.py">retrieve_referential_using_get</a>() -> ReferentialsResponseEntity</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve list of thresholds cards on available compensation and benefits program for Accor Loyalty & Referrals API Reference Program.

__This service is secured with an IP Filtering__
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

client.loyalty_referrals_api_reference.retrieve_referential_using_get()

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

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.loyalty_referrals_api_reference.<a href="src/arlemi_postman/loyalty_referrals_api_reference/client.py">retrieve_partner_referential_using_get</a>(...) -> ReferentialsPartnerResponseEntity</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve list of thresholds cards on available compensation and benefits program for a new Partner Loyalty & Referrals API Reference Program.

__This service is secured with an IP Filtering__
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

client.loyalty_referrals_api_reference.retrieve_partner_referential_using_get(
    promotional_code="Boost2022",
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

**promotional_code:** `str` — Get cards thresholds referential by using a promotional code offer.
    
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

