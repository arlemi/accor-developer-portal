# Reference
## Bulk Orders
<details><summary><code>client.bulkOrders.<a href="/src/api/resources/bulkOrders/client/Client.ts">createBulkOrder</a>({ ...params }) -> ArlemiPostmanApi.BulkOrderResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Creates a bulk sale for several employees of a company, for a single product
(Explorer, ibis or Voyageur). Persists the company context (companyId,
companyName, scCode) and the PMID/product associations, sets the bulk sale to
WAITING_PAYMENT, initiates a single aggregated payment and returns the bulk
order identifier together with the payment link.

Business error codes:
- INVALID_PRODUCT (400): productCode missing.
- PMID_NULL_OR_EMPTY (400): missing administrator PMID, empty employee list or blank employee PMID.
- PMID_DUPLICATE (400): the employee PMID list contains duplicates.
- INVALID_SUBSCRIPTION_PLAN_CRITERIA (400): subscriptionPlanCriteria missing.
- PRODUCT_NOT_ALLOWED_FOR_BULK (412): product not eligible to the bulk sale journey.

Authorization (enforced by the backend `@Secured`): one of
`ROLE_SUBSCRIPTION_PAYMENT` or `ROLE_PARTICIPANT`.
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
await client.bulkOrders.createBulkOrder({
    administratorPmid: "999999999",
    employeesPmids: ["111111111", "222222222"],
    productCode: "3086167",
    subscriptionPlanCriteria: {}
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

**request:** `ArlemiPostmanApi.BulkOrderRequest` 
    
</dd>
</dl>

<dl>
<dd>

**requestOptions:** `BulkOrdersClient.RequestOptions` 
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.bulkOrders.<a href="/src/api/resources/bulkOrders/client/Client.ts">confirmBulkOrderPayment</a>({ ...params }) -> ArlemiPostmanApi.BulkOrderPaymentResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Applies the payment result reported for a bulk sale that is waiting for payment.
Proxied on the same gateway path as POST /bulk-order. The body carries the
functional bulkOrderId returned by POST /bulk-order.

- PAID: the global status becomes PAYMENT_DONE and asynchronous crediting starts.
  Each employee PMID is checked for eligibility again. An eligible PMID is subscribed
  and marked SUCCESS. A PMID that is no longer eligible is marked NOT_ELIGIBLE with a
  failure reason and is not fulfilled. Any other crediting error is marked FAILED.
  When every PMID has been processed, the global status becomes SUCCESS if every PMID
  succeeded, PARTIAL if some succeeded and some did not, or FAILED if none succeeded.
  A second PAID while the sale is already PAYMENT_DONE is accepted and resumes crediting.
- FAILED or EXPIRED: the global status becomes PAYMENT_FAILED and no card is credited.

The response reflects the status applied synchronously. Per-member results are available
afterwards through GET /bulk-order/\{bulkOrderId\}.

Business error codes:
- BULK_ORDER_ID_REQUIRED (400): bulkOrderId missing.
- PAYMENT_RESULT_REQUIRED (400): paymentResult missing.
- BULK_SALE_NOT_WAITING_PAYMENT (412): the bulk sale is neither waiting for payment
  nor a PAID retry of PAYMENT_DONE.

Authorization (enforced by the backend `@Secured`): one of
`ROLE_SUBSCRIPTION_PAYMENT` or `ROLE_PARTICIPANT`.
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
await client.bulkOrders.confirmBulkOrderPayment({
    bulkOrderId: "3fa85f64-5717-4562-b3fc-2c963f66afa6",
    paymentResult: "PAID"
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

**request:** `ArlemiPostmanApi.BulkOrderPaymentRequest` 
    
</dd>
</dl>

<dl>
<dd>

**requestOptions:** `BulkOrdersClient.RequestOptions` 
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.bulkOrders.<a href="/src/api/resources/bulkOrders/client/Client.ts">getBulkOrder</a>({ ...params }) -> ArlemiPostmanApi.BulkOrderDetailsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the functional view of a bulk order, resolved from the functional
bulkOrderId returned by POST /bulk-order:
- the functional identifier and the global status;
- the company context (administratorPmid, companyId, companyName, scCode);
- the product and subscription plan criteria (productCode, subscriptionPlanCriteria);
- the main payment information (quantity, paymentType);
- the tracking information (origin, channel, prescriberLogin) and the creation date-time;
- the per-member results: for each employee PMID its individual status and, on failure, the reason.

The internal technical identifier (bulkSaleId) and the transient payment link
are never exposed.

Authorization (enforced by the backend `@Secured`): one of
`ROLE_SUBSCRIPTION_GETINFO` or `ROLE_PARTICIPANT`.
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
await client.bulkOrders.getBulkOrder({
    bulkOrderId: "3fa85f64-5717-4562-b3fc-2c963f66afa6"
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

**request:** `ArlemiPostmanApi.GetBulkOrderRequest` 
    
</dd>
</dl>

<dl>
<dd>

**requestOptions:** `BulkOrdersClient.RequestOptions` 
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

