# Reference
## Subscription Plan Matrix
<details><summary><code>client.subscriptionPlanMatrix.<a href="/src/api/resources/subscriptionPlanMatrix/client/Client.ts">getSubscriptionPlanMatrix</a>() -> ArlemiPostmanApi.SubscriptionPlanMatrixResponse</code></summary>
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

```typescript
await client.subscriptionPlanMatrix.getSubscriptionPlanMatrix();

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

**requestOptions:** `SubscriptionPlanMatrixClient.RequestOptions` 
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.subscriptionPlanMatrix.<a href="/src/api/resources/subscriptionPlanMatrix/client/Client.ts">createPlan</a>({ ...params }) -> ArlemiPostmanApi.SubscriptionPlanDto</code></summary>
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

```typescript
await client.subscriptionPlanMatrix.createPlan({
    plan: "Platinum",
    subscriptionCode: "AMERICAN_EXPRESS_INDIA"
});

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

**request:** `ArlemiPostmanApi.SubscriptionPlanCreateRequest` 
    
</dd>
</dl>

<dl>
<dd>

**requestOptions:** `SubscriptionPlanMatrixClient.RequestOptions` 
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.subscriptionPlanMatrix.<a href="/src/api/resources/subscriptionPlanMatrix/client/Client.ts">patchPlan</a>({ ...params }) -> ArlemiPostmanApi.SubscriptionPlanDto</code></summary>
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

```typescript
await client.subscriptionPlanMatrix.patchPlan({
    subscriptionCode: "AMERICAN_EXPRESS_INDIA",
    plan: "Platinum",
    action: "New",
    productCode: "3086167"
});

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

**request:** `ArlemiPostmanApi.SubscriptionPlanUpdateRequest` 
    
</dd>
</dl>

<dl>
<dd>

**requestOptions:** `SubscriptionPlanMatrixClient.RequestOptions` 
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

