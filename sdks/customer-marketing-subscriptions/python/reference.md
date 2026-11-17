# Reference
## Subscription
<details><summary><code>client.subscription.<a href="src/arlemi_postman/subscription/client.py">add_subscriptions_using_put_with_bearer</a>(...) -> typing.List[RcuSubscriptionOutputDto]</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from arlemi_postman import ArlemiPostmanApi, RcuSubscriptionInputDto
from arlemi_postman.environment import ArlemiPostmanApiEnvironment

client = ArlemiPostmanApi(
    api_key="<value>",
    environment=ArlemiPostmanApiEnvironment.DEFAULT,
)

client.subscription.add_subscriptions_using_put_with_bearer(
    request=[
        RcuSubscriptionInputDto()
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

**request:** `typing.List[RcuSubscriptionInputDto]` 
    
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

<details><summary><code>client.subscription.<a href="src/arlemi_postman/subscription/client.py">add_subscriptions_using_put</a>(...)</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from arlemi_postman import ArlemiPostmanApi
from arlemi_postman.environment import ArlemiPostmanApiEnvironment
from arlemi_postman.subscription import SearchOrCreateAndSubscribeInputIndividual, SearchOrCreateAndSubscribeInputIndividualIndividualName

client = ArlemiPostmanApi(
    api_key="<value>",
    environment=ArlemiPostmanApiEnvironment.DEFAULT,
)

client.subscription.add_subscriptions_using_put(
    email="eliott.alderson@allsafe.com",
    individual=SearchOrCreateAndSubscribeInputIndividual(
        language="en",
        individual_name=SearchOrCreateAndSubscribeInputIndividualIndividualName(
            last_name="Alderson",
        ),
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

**email:** `str` — email of the contact. Is mandatory to search the contact if exist.<br>If yes, then the contact will be optin to the subscription(s) found in body<br>If not found, then contact will be created from the body's information and optin to the body's subscription. In this case, the email will be created as "personal" and "primary"
    
</dd>
</dl>

<dl>
<dd>

**individual:** `SearchOrCreateAndSubscribeInputIndividual` 
    
</dd>
</dl>

<dl>
<dd>

**phones:** `typing.Optional[typing.List[PhoneInfo]]` — Can have up to 5 phones : 3 with contextType 'Professional' and 2 with contextType 'Personal'<br /> Phones must have a unique contextType / usageType combination
    
</dd>
</dl>

<dl>
<dd>

**postal_addresses:** `typing.Optional[typing.List[PostalAddressInfo]]` — Can have up to 3 postalAddresses : 2 with contextType 'Professional' and 1 with contextType 'Personal'<br /> Postal addresses must have a unique contextType / usageType combination
    
</dd>
</dl>

<dl>
<dd>

**subscriptions:** `typing.Optional[typing.List[SubscriptionInfo]]` — Optin subscription(s) subscribe on contact
    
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

