# Reference
## EarnPoints
<details><summary><code>client.earn_points.<a href="src/arlemi_postman/earn_points/client.py">earn_fnb</a>(...) -> FnbEarnPointResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

LOYALTY FNB EARN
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
    token="<token>",
    apikey="<apikey>",
    environment=ArlemiPostmanApiEnvironment.DEFAULT,
)

client.earn_points.earn_fnb()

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

**transaction_information:** `typing.Optional[TransactionInformation]` 
    
</dd>
</dl>

<dl>
<dd>

**tracking_information:** `typing.Optional[TrackingInformation]` 
    
</dd>
</dl>

<dl>
<dd>

**restaurant_information:** `typing.Optional[RestaurantInformation]` 
    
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

## EarnStatus
<details><summary><code>client.earn_status.<a href="src/arlemi_postman/earn_status/client.py">status</a>(...) -> FnbEarnStatusResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

LOYALTY EARN STATUS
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
    token="<token>",
    apikey="<apikey>",
    environment=ArlemiPostmanApiEnvironment.DEFAULT,
)

client.earn_status.status(
    transaction_id="transactionId",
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

**transaction_id:** `str` — The earn transaction identifier .
    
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

