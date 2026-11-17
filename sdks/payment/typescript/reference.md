# Reference
## Payment
<details><summary><code>client.payment.<a href="/src/api/resources/payment/client/Client.ts">initializeAPaymentSessionByTransmittingTheContentOfTheBasket</a>({ ...params }) -> ArlemiPostmanApi.PostPaymentV2SessionsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This service communicates to the payment domain the content of the order. 
Depending the order content, payment may split the items into one or several sub-groups of items to process the payment session into one or several payment transactions.

The session content may be splitted into several groups of items depending 
* they are linked to different customerId 
* they are linked to different merchantCode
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
await client.payment.initializeAPaymentSessionByTransmittingTheContentOfTheBasket({
    externalReference: "ORD-230504-0014543",
    items: [{
            itemId: "123456",
            customerId: "1060242A",
            transactionType: "PP",
            merchantCode: "5802",
            amount: 150.5,
            burnableAmount: 120.5,
            cancellationFeeAmount: 50,
            currency: "EUR",
            dateIn: "2024-12-30",
            dateOut: "2024-12-31"
        }],
    client: {
        firstName: "John",
        lastName: "doe",
        email: "john.doe@accor.com",
        address: "1 Rue de Paris",
        city: "Paris",
        zipCode: "75001",
        state: "Paris",
        country: "FR",
        phoneNumber: "0147200001"
    }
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

**request:** `ArlemiPostmanApi.PostPaymentV2SessionsRequest` 
    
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

<details><summary><code>client.payment.<a href="/src/api/resources/payment/client/Client.ts">retrieveAllTheElementsNecessaryToTheCheckoutPageToInitializeAPaymentTransactionRelatedToAListOfItems</a>({ ...params }) -> ArlemiPostmanApi.PostPaymentV2TransactionsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This service retrieves informations about available payment methods according a list of items, card patterns for bin detection and surface controls and available stored card in ACCOR Wallet.

At this stage, the consumer decides the list of items for which the payment transaction is demanded. 
The item list can be a partial list of the items of the session. 
The consumer can address the items in one or several payment transactions.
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
await client.payment.retrieveAllTheElementsNecessaryToTheCheckoutPageToInitializeAPaymentTransactionRelatedToAListOfItems({
    paymentSessionId: "se_27a65186d2ca46b9b5a8e5",
    items: ["123457", "123459"]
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

**request:** `ArlemiPostmanApi.PostPaymentV2TransactionsRequest` 
    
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

<details><summary><code>client.payment.<a href="/src/api/resources/payment/client/Client.ts">retrieveAllTheElementsNecessaryToTheCheckoutPageToInitializeAPaymentTransactionRelatedToACurrentTransaction</a>({ ...params }) -> ArlemiPostmanApi.GetPaymentV2TransactionsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This service retrieves informations about available payment methods, card patterns for bin detection and surface controls and available stored card in ACCOR Wallet related to an existing transaction.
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
await client.payment.retrieveAllTheElementsNecessaryToTheCheckoutPageToInitializeAPaymentTransactionRelatedToACurrentTransaction({
    paymentSessionId: "se_27a65186d2ca46b9b5a8e5",
    paymentTransactionId: "tr_27a65186d2ca46b9b5a8e5_01"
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

**request:** `ArlemiPostmanApi.GetPaymentV2SessionsPaymentSessionIdTransactionsPaymentTransactionIdRequest` 
    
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

<details><summary><code>client.payment.<a href="/src/api/resources/payment/client/Client.ts">cancelATransaction</a>({ ...params }) -> ArlemiPostmanApi.DeletePaymentV2TransactionsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This service allows to cancel a transaction. 
Cancelation on a processing or terminated transaction is not allowed.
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
await client.payment.cancelATransaction({
    paymentSessionId: "se_27a65186d2ca46b9b5a8e5",
    paymentTransactionId: "tr_27a65186d2ca46b9b5a8e5_01"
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

**request:** `ArlemiPostmanApi.DeletePaymentV2SessionsPaymentSessionIdTransactionsPaymentTransactionIdRequest` 
    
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

<details><summary><code>client.payment.<a href="/src/api/resources/payment/client/Client.ts">tokenizeACreditCard</a>({ ...params }) -> ArlemiPostmanApi.PostPaymentV2TokenizationResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This WS allows a font-end consumer to tokenize credit card Data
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
await client.payment.tokenizeACreditCard({
    paymentTransactionId: "tr_27a65186d2ca46b9b5a8e5_01",
    cardType: "VI",
    holderName: "John Doe",
    cardNumber: "4111111111111111",
    expM: "12",
    expY: "25"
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

**request:** `ArlemiPostmanApi.PostPaymentV2TokenizationRequest` 
    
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

<details><summary><code>client.payment.<a href="/src/api/resources/payment/client/Client.ts">tokenizeAWalletCreditCard</a>({ ...params }) -> ArlemiPostmanApi.PostPaymentV2WalletTokenizationResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This WS allows a font-end consumer to tokenize credit card Data which origin is a wallet token.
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
await client.payment.tokenizeAWalletCreditCard({
    customerId: "1060242A",
    paymentTransactionId: "tr_27a65186d2ca46b9b5a8e5_01",
    walletToken: "QHwM5Xn2WhLDmgzew1rS8ynTH..."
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

**request:** `ArlemiPostmanApi.PostPaymentV2WalletTokenizationRequest` 
    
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

<details><summary><code>client.payment.<a href="/src/api/resources/payment/client/Client.ts">tryAPaymentIntentWithOrWithoutPaymentFacilities</a>({ ...params }) -> ArlemiPostmanApi.PostPaymentV2IntentResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This WS allows a font-end consumer to try a payment intent with or without payment facilities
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
await client.payment.tryAPaymentIntentWithOrWithoutPaymentFacilities({
    paymentTransactionId: "tr_27a65186d2ca46b9b5a8e5_01",
    paymentMethod: "VI",
    amount: 150.55,
    successUrl: "failed.accor.com",
    failedUrl: "success.accor.com",
    remoteIpAddress: "10.10.255.255",
    paymentDeviceDataCollections: "ewoJImh0dHBBY2NlcHQiOiAidGV4dC9odG1sLGFwcGxpY2F0aW9uL3hodG1sK3htbCxhcHBsaWNhdGlvbi94bWw7cT0wLjksKi8qO3E9MC44IiwKCSJ1c2VyQWdlbnQiOiAiTW96aWxsYS81LjAgKFgxMTsgVTsgTGludXggaTY4NjsgZW4tVVM7IHJ2OjEuOSkgR2Vja28vMjAwODA1MjkxMiBGaXJlZm94LzMuMCIsCiAgICDigIMiYnJvd3Nlckxhbmd1YWdlIjogImVuIiwKCSJicm93c2VySmF2YUVuYWJsZWQiOiB0cnVlLAoJImJyb3dzZXJKYXZhU2NyaXB0RW5hYmxlZCI6IHRydWUsCiAgICDigIMiYnJvd3NlckNvbG9yRGVwdGgiOiAxMCwKCSJicm93c2VyU2NyZWVuSGVpZ2h0IjogMjAwMCwKCSJicm93c2VyU2NyZWVuV2lkdGgiOiAzMDAwLAoJImJyb3dzZXJUaW1lRGlmZmVyZW5jZSI6IDUKfQ=="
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

**request:** `ArlemiPostmanApi.PostPaymentV2IntentRequest` 
    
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

<details><summary><code>client.payment.<a href="/src/api/resources/payment/client/Client.ts">tryAPaymentIntentWithoutPaymentFacilities</a>({ ...params }) -> ArlemiPostmanApi.PostPaymentV2IntentWithoutFacilitiesResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This WS allows a font-end consumer to try a payment intent without payment facilities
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
await client.payment.tryAPaymentIntentWithoutPaymentFacilities({
    paymentTransactionId: "tr_27a65186d2ca46b9b5a8e5_01",
    paymentMethod: "VI",
    amount: 150.55,
    successUrl: "failed.accor.com",
    failedUrl: "success.accor.com",
    remoteIpAddress: "10.10.255.255",
    paymentDeviceDataCollections: "ewoJImh0dHBBY2NlcHQiOiAidGV4dC9odG1sLGFwcGxpY2F0aW9uL3hodG1sK3htbCxhcHBsaWNhdGlvbi94bWw7cT0wLjksKi8qO3E9MC44IiwKCSJ1c2VyQWdlbnQiOiAiTW96aWxsYS81LjAgKFgxMTsgVTsgTGludXggaTY4NjsgZW4tVVM7IHJ2OjEuOSkgR2Vja28vMjAwODA1MjkxMiBGaXJlZm94LzMuMCIsCiAgICDigIMiYnJvd3Nlckxhbmd1YWdlIjogImVuIiwKCSJicm93c2VySmF2YUVuYWJsZWQiOiB0cnVlLAoJImJyb3dzZXJKYXZhU2NyaXB0RW5hYmxlZCI6IHRydWUsCiAgICDigIMiYnJvd3NlckNvbG9yRGVwdGgiOiAxMCwKCSJicm93c2VyU2NyZWVuSGVpZ2h0IjogMjAwMCwKCSJicm93c2VyU2NyZWVuV2lkdGgiOiAzMDAwLAoJImJyb3dzZXJUaW1lRGlmZmVyZW5jZSI6IDUKfQ=="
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

**request:** `ArlemiPostmanApi.PostPaymentV2IntentWithoutFacilitiesRequest` 
    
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

<details><summary><code>client.payment.<a href="/src/api/resources/payment/client/Client.ts">retrieveAPaymentTransactionStatus</a>({ ...params }) -> ArlemiPostmanApi.GetPaymentV2StatusResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This WS allows a consumer to get information about the order and the final status of the transaction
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
await client.payment.retrieveAPaymentTransactionStatus({
    paymentTransactionId: "tr_27a65186d2ca46b9b5a8e5_01"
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

**request:** `ArlemiPostmanApi.GetPaymentV2TransactionsPaymentTransactionIdStatusRequest` 
    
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

<details><summary><code>client.payment.<a href="/src/api/resources/payment/client/Client.ts">retrieveTheListOfAvailablePaymentMethodsForAMerchant</a>({ ...params }) -> ArlemiPostmanApi.GetPaymentV2MerchantsPaymentMeansResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This service retrieves the list of available payment methods configured for a merchant and a desired transaction type list (tarification).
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
await client.payment.retrieveTheListOfAvailablePaymentMethodsForAMerchant({
    merchantCode: "5801",
    transactionTypeList: "PP,GU",
    customerBillingCountry: "FR"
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

**request:** `ArlemiPostmanApi.GetPaymentV2MerchantsPaymentMeansRequest` 
    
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

<details><summary><code>client.payment.<a href="/src/api/resources/payment/client/Client.ts">refundATransaction</a>({ ...params }) -> ArlemiPostmanApi.PostPaymentV2RefundResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This service refunds a transaction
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
await client.payment.refundATransaction({
    paymentTransactionId: "tr_27a65186d2ca46b9b5a8e5_01"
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

**request:** `ArlemiPostmanApi.PostPaymentV2TransactionsPaymentTransactionIdRefundRequest` 
    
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

<details><summary><code>client.payment.<a href="/src/api/resources/payment/client/Client.ts">processAMitTransactionForNoShowOrExtraPurpose</a>({ ...params }) -> ArlemiPostmanApi.PostPaymentV2NoShowExtraResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This service allows to process a MIT transaction for No-Show or Extra purpose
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
await client.payment.processAMitTransactionForNoShowOrExtraPurpose({
    paymentTransactionId: "tr_27a65186d2ca46b9b5a8e5_01",
    operationType: "NS",
    amount: 100,
    currency: "EUR"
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

**request:** `ArlemiPostmanApi.PostPaymentV2NoShowExtraRequest` 
    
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

<details><summary><code>client.payment.<a href="/src/api/resources/payment/client/Client.ts">returnsTheListOfOperationsAssociatedWithATransaction</a>({ ...params }) -> ArlemiPostmanApi.GetPaymentV2OperationsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This service allows to return the list of operations associated with a transaction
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
await client.payment.returnsTheListOfOperationsAssociatedWithATransaction({
    paymentTransactionId: "tr_27a65186d2ca46b9b5a8e5_01"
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

**request:** `ArlemiPostmanApi.GetPaymentV2TransactionsPaymentTransactionIdOperationsRequest` 
    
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

<details><summary><code>client.payment.<a href="/src/api/resources/payment/client/Client.ts">retrieveAllCreditCardPatternsForSurfaceControls</a>() -> ArlemiPostmanApi.GetPaymentV2ReferentialCards</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This WS allows a consumer to get all the cards payment methods patterns available on ACCOR Payment. It is used by front-end for surface controls and display purpose. 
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
await client.payment.retrieveAllCreditCardPatternsForSurfaceControls();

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

**requestOptions:** `PaymentClient.RequestOptions` 
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.payment.<a href="/src/api/resources/payment/client/Client.ts">tokenizeACreditCardIntoAccorVault</a>({ ...params }) -> ArlemiPostmanApi.PostPaymentV2CardsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This service allows to tokenize a credit card Data into ACCOR Vault in margin of a payment transaction.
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
await client.payment.tokenizeACreditCardIntoAccorVault({
    cardNumber: "4111111111111111",
    expM: "12",
    expY: "25",
    items: [{
            itemId: "123456",
            merchantCode: "5802",
            dateOut: "2023-12-31"
        }]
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

**request:** `ArlemiPostmanApi.PostPaymentV2CardsRequest` 
    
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

<details><summary><code>client.payment.<a href="/src/api/resources/payment/client/Client.ts">retrieveTheCreditCardDataFromAccorVault</a>({ ...params }) -> ArlemiPostmanApi.GetPaymentV2CardsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This service is dedicated to retrieve the credit card data registered into ACCOR Credit Card Storage manager 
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
await client.payment.retrieveTheCreditCardDataFromAccorVault({
    paymentTransactionId: "tr_27a65186d2ca46b9b5a8e5_01"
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

**request:** `ArlemiPostmanApi.GetPaymentV2CardsPaymentTransactionIdRequest` 
    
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

<details><summary><code>client.payment.<a href="/src/api/resources/payment/client/Client.ts">deleteACreditCardFromAccorVault</a>({ ...params }) -> ArlemiPostmanApi.PutPaymentV2CardsPurgeResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This service is dedicated to mark a credit card for purge. It will be purged after the next purge batch launch.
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
await client.payment.deleteACreditCardFromAccorVault({
    paymentTransactionId: "tr_27a65186d2ca46b9b5a8e5_01"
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

**request:** `ArlemiPostmanApi.PutPaymentV2CardsPaymentTransactionIdPurgeRequest` 
    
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

## Wallet
<details><summary><code>client.wallet.<a href="/src/api/resources/wallet/client/Client.ts">retrieveTheCustomerCreditCardsRegisteredIntoAccorWallet</a>({ ...params }) -> ArlemiPostmanApi.GetWalletV2CardsTokensResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This service retrieve all the credit cards registered into the ACCOR Wallet for a dedicated customer. 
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
await client.wallet.retrieveTheCustomerCreditCardsRegisteredIntoAccorWallet({
    customerId: "1060242A"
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

**request:** `ArlemiPostmanApi.GetWalletV2CardsCustomerIdTokensRequest` 
    
</dd>
</dl>

<dl>
<dd>

**requestOptions:** `WalletClient.RequestOptions` 
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.wallet.<a href="/src/api/resources/wallet/client/Client.ts">registerACreditCardIntoTheAccorWallet</a>({ ...params }) -> ArlemiPostmanApi.PostWalletV2CardsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This service allows a customer to create a credit card into his ACCOR Wallet. This WS automatically creates the wallet at the same time.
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
await client.wallet.registerACreditCardIntoTheAccorWallet({
    customerId: "1060242A",
    paymentMethod: "VI",
    cardHolderName: "John Doe",
    pan: "4532761823456263",
    expM: "12",
    expY: "25"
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

**request:** `ArlemiPostmanApi.PostWalletV2CardsRequest` 
    
</dd>
</dl>

<dl>
<dd>

**requestOptions:** `WalletClient.RequestOptions` 
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.wallet.<a href="/src/api/resources/wallet/client/Client.ts">deleteACreditCardFromTheAccorWallet</a>({ ...params }) -> ArlemiPostmanApi.DeleteWalletV2CardsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This service allows a customer to delete a credit card from the Accor Wallet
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
await client.wallet.deleteACreditCardFromTheAccorWallet({
    customerId: "1060242A",
    walletCardToken: "QHwM5Xn2WhLDmgzew1rS8ynTHZ8aws57gtU..."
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

**request:** `ArlemiPostmanApi.DeleteWalletV2CardsCustomerIdRequest` 
    
</dd>
</dl>

<dl>
<dd>

**requestOptions:** `WalletClient.RequestOptions` 
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.wallet.<a href="/src/api/resources/wallet/client/Client.ts">modifyAnActiveCreditCardFromTheAccorWallet</a>({ ...params }) -> ArlemiPostmanApi.PatchWalletV2CardsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This service allows a customer to modify specific informations related to an ACTIVE registered credit card from the Accor Wallet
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
await client.wallet.modifyAnActiveCreditCardFromTheAccorWallet({
    customerId: "1060242A",
    walletCardToken: "QHwM5Xn2WhLDmgzew1rS8ynTHZ8aws57gtU..."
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

**request:** `ArlemiPostmanApi.PatchWalletV2CardsRequest` 
    
</dd>
</dl>

<dl>
<dd>

**requestOptions:** `WalletClient.RequestOptions` 
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

