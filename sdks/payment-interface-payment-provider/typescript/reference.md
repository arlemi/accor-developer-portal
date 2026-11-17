# Reference
## PreAuthorization
<details><summary><code>client.preAuthorization.<a href="/src/api/resources/preAuthorization/client/Client.ts">bothCpCnp</a>({ ...params }) -> ArlemiPostmanApi.InitPreAuthResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This WS allows you to initiate a Pre-Authorization (PA) transaction. CP, Card Present with POIID = CAP / CNP, Card Not Present with POIID = AUTO.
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
await client.preAuthorization.bothCpCnp();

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

**request:** `ArlemiPostmanApi.PostPaymentV1InterfaceTerminalproviderPreauthorizationRequest` 
    
</dd>
</dl>

<dl>
<dd>

**requestOptions:** `PreAuthorizationClient.RequestOptions` 
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Payment
<details><summary><code>client.payment.<a href="/src/api/resources/payment/client/Client.ts">bothCpCnp</a>({ ...params }) -> ArlemiPostmanApi.PaymentResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This WS is used to initiate a payment (debit), a credit (refund - unrelated to the original transaction; negative amount), a pre-authorization completion (capture). CP, Card Present with POIID = CAP / CNP, Card Not Present with POIID = AUTO.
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
await client.payment.bothCpCnp();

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

**request:** `ArlemiPostmanApi.PostPaymentV1InterfaceTerminalproviderPaymentRequest` 
    
</dd>
</dl>

<dl>
<dd>

**requestOptions:** `PaymentClient.RequestOptions` 
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## CompletionCapture
<details><summary><code>client.completionCapture.<a href="/src/api/resources/completionCapture/client/Client.ts">onlyForCardNotPresent</a>({ ...params }) -> ArlemiPostmanApi.PaymentResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This service can be used by the POS Partner (Merchant) to initiate a Completion/Capture via a Payment Terminal.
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
await client.completionCapture.onlyForCardNotPresent({
    "key": "value"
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

**request:** `Record<string, unknown>` 
    
</dd>
</dl>

<dl>
<dd>

**requestOptions:** `CompletionCaptureClient.RequestOptions` 
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Refund
<details><summary><code>client.refund.<a href="/src/api/resources/refund/client/Client.ts">bothCpCnp</a>({ ...params }) -> ArlemiPostmanApi.PaymentResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This service can be used by the POS Partner (Merchant) to Refund a Payment via a Payment Terminal.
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
await client.refund.bothCpCnp();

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

**request:** `ArlemiPostmanApi.PostPaymentV1InterfaceTerminalproviderRefundRequest` 
    
</dd>
</dl>

<dl>
<dd>

**requestOptions:** `RefundClient.RequestOptions` 
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## GetToken
<details><summary><code>client.getToken.<a href="/src/api/resources/getToken/client/Client.ts">onlyForCardPresent</a>({ ...params }) -> ArlemiPostmanApi.GetTokenResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This WS allows a token to be issued when a customer enters a card number in the POS (TPE). Use case impossible in customer not present mode (APS).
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
await client.getToken.onlyForCardPresent();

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

**request:** `ArlemiPostmanApi.PostPaymentV1InterfaceTerminalproviderTokenizeRequest` 
    
</dd>
</dl>

<dl>
<dd>

**requestOptions:** `GetTokenClient.RequestOptions` 
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Cancel
<details><summary><code>client.cancel.<a href="/src/api/resources/cancel/client/Client.ts">onlyForCardNotPresent</a>({ ...params }) -> ArlemiPostmanApi.CancelResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This WS allows to cancel a payment transaction or to release a pre-authorization (release).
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
await client.cancel.onlyForCardNotPresent();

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

**request:** `ArlemiPostmanApi.PostPaymentV1InterfaceTerminalproviderCancelRequest` 
    
</dd>
</dl>

<dl>
<dd>

**requestOptions:** `CancelClient.RequestOptions` 
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## GetTotalAmount
<details><summary><code>client.getTotalAmount.<a href="/src/api/resources/getTotalAmount/client/Client.ts">onlyForCardNotPresent</a>({ ...params }) -> ArlemiPostmanApi.GetTotalAmountResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This WS allows to recover the total amount of all transactions that have not been remotely collected for a given scheme (card type) and currency. Telecollection > transaction sending file once a day (closing by TPE by changing pax in the hotel) bank remittance screen... Scope concerned to date > France.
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
await client.getTotalAmount.onlyForCardNotPresent();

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

**request:** `ArlemiPostmanApi.PostPaymentV1InterfaceTerminalproviderReconciliationRequest` 
    
</dd>
</dl>

<dl>
<dd>

**requestOptions:** `GetTotalAmountClient.RequestOptions` 
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

