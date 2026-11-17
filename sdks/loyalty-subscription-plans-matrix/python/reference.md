# Reference
## Subscription Plan Matrix
<details><summary><code>client.subscription_plan_matrix.<a href="src/arlemi_postman/subscription_plan_matrix/client.py">get_subscription_plan_matrix</a>() -> SubscriptionPlanMatrixResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns active subscription plans with their advantages
(status nights, stay plus, reward points).
Filtering behavior:
- If X-Partner-Code is present (injected by Apigee), only plans linked to that partner are returned.
- Inactive plans are never returned regardless of caller.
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

client = ArlemiPostmanApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.subscription_plan_matrix.get_subscription_plan_matrix()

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

<details><summary><code>client.subscription_plan_matrix.<a href="src/arlemi_postman/subscription_plan_matrix/client.py">create_plan</a>(...) -> SubscriptionPlanDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Creates a new subscription plan configuration for the calling partner.
Partner is derived from X-Partner-Code (injected by Apigee).
Business key is (subscriptionCode, plan, action).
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

client = ArlemiPostmanApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.subscription_plan_matrix.create_plan(
    plan="Platinum",
    subscription_code="AMERICAN_EXPRESS_INDIA",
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

**plan:** `str` — Plan name associated with the subscription code
    
</dd>
</dl>

<dl>
<dd>

**subscription_code:** `str` — Partner subscription code (business identifier)
    
</dd>
</dl>

<dl>
<dd>

**action:** `typing.Optional[str]` — Action associated with the plan (New, Renew, ...). Nullable.
    
</dd>
</dl>

<dl>
<dd>

**active:** `typing.Optional[bool]` — Whether the plan is active
    
</dd>
</dl>

<dl>
<dd>

**product_code:** `typing.Optional[str]` — Product code associated with the subscription plan
    
</dd>
</dl>

<dl>
<dd>

**subscription_advantages:** `typing.Optional[AssignedAdvantagesDto]` 
    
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

<details><summary><code>client.subscription_plan_matrix.<a href="src/arlemi_postman/subscription_plan_matrix/client.py">patch_plan</a>(...) -> SubscriptionPlanDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Partially updates an existing plan identified by (subscriptionCode, plan, action)
for the calling partner.

- `action` query param: if omitted/blank => null, else given value.
- `productCode` query param: optional, nullable.
Only non-null fields in the request body are applied (merge semantics).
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

client = ArlemiPostmanApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.subscription_plan_matrix.patch_plan(
    subscription_code="AMERICAN_EXPRESS_INDIA",
    plan="Platinum",
    action="New",
    product_code="3086167",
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

**subscription_code:** `str` — Partner subscription code
    
</dd>
</dl>

<dl>
<dd>

**plan:** `str` — Plan name
    
</dd>
</dl>

<dl>
<dd>

**action:** `typing.Optional[str]` — Action associated with the plan (nullable)
    
</dd>
</dl>

<dl>
<dd>

**product_code:** `typing.Optional[str]` — Product code associated with the subscription plan (nullable)
    
</dd>
</dl>

<dl>
<dd>

**active:** `typing.Optional[bool]` — Whether the plan is active
    
</dd>
</dl>

<dl>
<dd>

**subscription_advantages:** `typing.Optional[AssignedAdvantagesDto]` 
    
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

