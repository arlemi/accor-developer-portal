# Reference
## GenericEarnPoints
<details><summary><code>client.generic_earn_points.<a href="src/arlemi_postman/generic_earn_points/client.py">earn_partner_loyalty_points_conversion</a>(...) -> EarnPartnerResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Generic earn operation.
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
import datetime

client = ArlemiPostmanApi(
    api_key="<value>",
    environment=ArlemiPostmanApiEnvironment.DEFAULT,
)

client.generic_earn_points.earn_partner_loyalty_points_conversion(
    amount_all_points=500,
    transaction_date=datetime.datetime.fromisoformat("2024-12-25T14:30:00+00:00"),
    transaction_id="TX123456789",
    transaction_type="CREDIT",
    animation_code="ANIM2024",
    turnover_excluding_tax=1000.5,
    partner_code="PARTNER123",
    currency_code="USD",
    partner_card_type="GOLD",
    pmid="PMID56789",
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

**amount_all_points:** `int` — Amount of points
    
</dd>
</dl>

<dl>
<dd>

**transaction_date:** `datetime.datetime` — Transaction date
    
</dd>
</dl>

<dl>
<dd>

**transaction_id:** `str` — Partner transaction id
    
</dd>
</dl>

<dl>
<dd>

**transaction_type:** `str` — Transaction type
    
</dd>
</dl>

<dl>
<dd>

**animation_code:** `str` — Animation code
    
</dd>
</dl>

<dl>
<dd>

**partner_code:** `str` — Partner code
    
</dd>
</dl>

<dl>
<dd>

**turnover_excluding_tax:** `typing.Optional[float]` — Mantant hors tax
    
</dd>
</dl>

<dl>
<dd>

**currency_code:** `typing.Optional[str]` — Currency
    
</dd>
</dl>

<dl>
<dd>

**partner_card_type:** `typing.Optional[str]` — Partner card type
    
</dd>
</dl>

<dl>
<dd>

**pmid:** `typing.Optional[str]` — Client Pmid
    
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

