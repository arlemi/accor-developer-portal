# Reference
## PartnerBurnPoints
<details><summary><code>client.partnerBurnPoints.<a href="/src/api/resources/partnerBurnPoints/client/Client.ts">burnPointsUsingPost</a>({ ...params }) -> ArlemiPostmanApi.PartnerBurnPointResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```typescript
await client.partnerBurnPoints.burnPointsUsingPost({
    "x-traceid": "GUID",
    Idempotencykey: "request_unique_ID",
    pointsDebitDate: "2022-11-14",
    partnerCode: "511",
    pmid: "1949404A",
    amountOfPoints: 1.1,
    grossAmount: 1.1,
    taxExcludedPrice: 1.1,
    currency: "USD",
    partnerOperationId: "transaction_ID",
    transactionLabel: "Burn ALL Mobility services or Burn ALL Experiences= SupplierName or FleetName or ActivityName \u2013 Trip ID or OrderID= Partner Display TripID or OrderID.(mandatory => Description of the transaction made by the ALL member. Max 164 characters.)",
    transactionType: "ADJ"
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

**request:** `ArlemiPostmanApi.PartnerBurnPointRequest` 
    
</dd>
</dl>

<dl>
<dd>

**requestOptions:** `PartnerBurnPointsClient.RequestOptions` 
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## RefundBurnPoints
<details><summary><code>client.refundBurnPoints.<a href="/src/api/resources/refundBurnPoints/client/Client.ts">refundBurnPointsUsingPost</a>({ ...params }) -> ArlemiPostmanApi.PartnerBurnPointResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```typescript
await client.refundBurnPoints.refundBurnPointsUsingPost({
    "x-traceid": "GUID",
    partnerCode: "512",
    pmid: "0883662A",
    requestUniqueId: "12eb8ec2-dcc3-4f6b-9fad-8eaed9c1bc2b",
    transactionId: "D9C1-BC2B",
    transactionLabel: "Burn Regularization ALL Mobility services or Burn Regularization ALL Experiences= SupplierName or FleetName or ActivityName \u2013 Trip ID or OrderID= Partner Display TripID or OrderID."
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

**request:** `ArlemiPostmanApi.PartnerRefundBurnPointRequest` 
    
</dd>
</dl>

<dl>
<dd>

**requestOptions:** `RefundBurnPointsClient.RequestOptions` 
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## PartnerReleasePoints
<details><summary><code>client.partnerReleasePoints.<a href="/src/api/resources/partnerReleasePoints/client/Client.ts">releasePointsPost</a>({ ...params }) -> ArlemiPostmanApi.PartnerBurnPointResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```typescript
await client.partnerReleasePoints.releasePointsPost({
    "x-traceid": "GUID",
    partnerCode: "512",
    partnerOperationid: "D9C1-BC2B",
    transactionType: "RLS",
    cancellationRate: 50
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

**request:** `ArlemiPostmanApi.PartnerReleasePointRequest` 
    
</dd>
</dl>

<dl>
<dd>

**requestOptions:** `PartnerReleasePointsClient.RequestOptions` 
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## PartnerBurnEligibility
<details><summary><code>client.partnerBurnEligibility.<a href="/src/api/resources/partnerBurnEligibility/client/Client.ts">isEligibleUsingGet</a>({ ...params }) -> ArlemiPostmanApi.IsEligibleResponseEntity</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```typescript
await client.partnerBurnEligibility.isEligibleUsingGet({
    "x-traceid": "GUID",
    pmid: "0883662A",
    partnerCode: "partnerCode"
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

**request:** `ArlemiPostmanApi.IsEligibleUsingGetRequest` 
    
</dd>
</dl>

<dl>
<dd>

**requestOptions:** `PartnerBurnEligibilityClient.RequestOptions` 
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## CurrencyRate
<details><summary><code>client.currencyRate.<a href="/src/api/resources/currencyRate/client/Client.ts">currencyRateListUsingGet11</a>() -> ArlemiPostmanApi.CurrencyRateListResponseEntity</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```typescript
await client.currencyRate.currencyRateListUsingGet11();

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

**requestOptions:** `CurrencyRateClient.RequestOptions` 
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.currencyRate.<a href="/src/api/resources/currencyRate/client/Client.ts">currencyRateUsingGet11</a>({ ...params }) -> ArlemiPostmanApi.CurrencyRateResponseEntity</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```typescript
await client.currencyRate.currencyRateUsingGet11({
    currency: "COP"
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

**request:** `ArlemiPostmanApi.CurrencyRateUsingGet11Request` 
    
</dd>
</dl>

<dl>
<dd>

**requestOptions:** `CurrencyRateClient.RequestOptions` 
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## PartnerConversionRate
<details><summary><code>client.partnerConversionRate.<a href="/src/api/resources/partnerConversionRate/client/Client.ts">conversionRateUsingGet</a>({ ...params }) -> ArlemiPostmanApi.EarnBurnPointsRatio</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```typescript
await client.partnerConversionRate.conversionRateUsingGet({
    partnerCode: "partnerCode"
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

**request:** `ArlemiPostmanApi.ConversionRateUsingGetRequest` 
    
</dd>
</dl>

<dl>
<dd>

**requestOptions:** `PartnerConversionRateClient.RequestOptions` 
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## BrandBurnPoints
<details><summary><code>client.brandBurnPoints.<a href="/src/api/resources/brandBurnPoints/client/Client.ts">brandBurnUsingPost</a>({ ...params }) -> ArlemiPostmanApi.BrandBurnPointResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```typescript
await client.brandBurnPoints.brandBurnUsingPost({
    "x-traceid": "GUID",
    Idempotencykey: "request_unique_ID"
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

**request:** `ArlemiPostmanApi.BrandBurnPointRequest` 
    
</dd>
</dl>

<dl>
<dd>

**requestOptions:** `BrandBurnPointsClient.RequestOptions` 
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## BrandBurnEligibility
<details><summary><code>client.brandBurnEligibility.<a href="/src/api/resources/brandBurnEligibility/client/Client.ts">checkEligibilityUsingGet</a>({ ...params }) -> ArlemiPostmanApi.BurnEligibleResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```typescript
await client.brandBurnEligibility.checkEligibilityUsingGet({
    "x-traceid": "GUID",
    pmid: "0883662A",
    brandCode: "NOV"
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

**request:** `ArlemiPostmanApi.CheckEligibilityUsingGetRequest` 
    
</dd>
</dl>

<dl>
<dd>

**requestOptions:** `BrandBurnEligibilityClient.RequestOptions` 
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## BrandConversionRate
<details><summary><code>client.brandConversionRate.<a href="/src/api/resources/brandConversionRate/client/Client.ts">burnRatesUsingGet</a>({ ...params }) -> ArlemiPostmanApi.BurnPointsRatio</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```typescript
await client.brandConversionRate.burnRatesUsingGet({
    brandCode: "NOV"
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

**request:** `ArlemiPostmanApi.BurnRatesUsingGetRequest` 
    
</dd>
</dl>

<dl>
<dd>

**requestOptions:** `BrandConversionRateClient.RequestOptions` 
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## BrandReleasePoints
<details><summary><code>client.brandReleasePoints.<a href="/src/api/resources/brandReleasePoints/client/Client.ts">releasePointsUsingPost</a>({ ...params }) -> ArlemiPostmanApi.BrandReleasePointResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```typescript
await client.brandReleasePoints.releasePointsUsingPost({
    "x-traceid": "GUID",
    pmid: "1856096A",
    transactionId: "TRANSA10000220"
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

**request:** `ArlemiPostmanApi.BrandReleasePointRequest` 
    
</dd>
</dl>

<dl>
<dd>

**requestOptions:** `BrandReleasePointsClient.RequestOptions` 
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## FnBBurnEligibility
<details><summary><code>client.fnBBurnEligibility.<a href="/src/api/resources/fnBBurnEligibility/client/Client.ts">checkEligibilityFnBUsingGet</a>({ ...params }) -> ArlemiPostmanApi.BurnEligibleResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```typescript
await client.fnBBurnEligibility.checkEligibilityFnBUsingGet({
    "x-traceid": "GUID",
    pmid: "0883662A",
    brandCode: "NOV"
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

**request:** `ArlemiPostmanApi.CheckEligibilityFnBUsingGetRequest` 
    
</dd>
</dl>

<dl>
<dd>

**requestOptions:** `FnBBurnEligibilityClient.RequestOptions` 
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## FnBConversionRate
<details><summary><code>client.fnBConversionRate.<a href="/src/api/resources/fnBConversionRate/client/Client.ts">burnRatesFnBUsingGet</a>({ ...params }) -> ArlemiPostmanApi.BurnPointsRatio</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```typescript
await client.fnBConversionRate.burnRatesFnBUsingGet({
    hotelCode: "NOV"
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

**request:** `ArlemiPostmanApi.BurnRatesFnBUsingGetRequest` 
    
</dd>
</dl>

<dl>
<dd>

**requestOptions:** `FnBConversionRateClient.RequestOptions` 
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## FnbBurnPoints
<details><summary><code>client.fnbBurnPoints.<a href="/src/api/resources/fnbBurnPoints/client/Client.ts">fnbBurnUsingPost</a>({ ...params }) -> ArlemiPostmanApi.FnbBurnPointResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```typescript
await client.fnbBurnPoints.fnbBurnUsingPost({
    "x-traceid": "GUID",
    Idempotencykey: "request_unique_ID"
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

**request:** `ArlemiPostmanApi.FnbBurnPointRequest` 
    
</dd>
</dl>

<dl>
<dd>

**requestOptions:** `FnbBurnPointsClient.RequestOptions` 
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## FnBReleasePoints
<details><summary><code>client.fnBReleasePoints.<a href="/src/api/resources/fnBReleasePoints/client/Client.ts">releasePointsFnBUsingPost</a>({ ...params }) -> ArlemiPostmanApi.ReleasePointResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```typescript
await client.fnBReleasePoints.releasePointsFnBUsingPost({
    "x-traceid": "GUID",
    body: {
        pmid: "1856096A",
        transactionId: "TRANSA10000220"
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

**request:** `ArlemiPostmanApi.ReleasePointsFnBUsingPostRequest` 
    
</dd>
</dl>

<dl>
<dd>

**requestOptions:** `FnBReleasePointsClient.RequestOptions` 
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## BurnHotelExperiencesEligibility
<details><summary><code>client.burnHotelExperiencesEligibility.<a href="/src/api/resources/burnHotelExperiencesEligibility/client/Client.ts">checkEligibility</a>({ ...params }) -> ArlemiPostmanApi.BurnEligibleResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get burn eligibility for given hotelCode and pmid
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
await client.burnHotelExperiencesEligibility.checkEligibility({
    hotelCode: "hotelCode",
    pmid: "pmid"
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

**request:** `ArlemiPostmanApi.CheckEligibilityRequest` 
    
</dd>
</dl>

<dl>
<dd>

**requestOptions:** `BurnHotelExperiencesEligibilityClient.RequestOptions` 
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## HotelExperiencesConversionRate
<details><summary><code>client.hotelExperiencesConversionRate.<a href="/src/api/resources/hotelExperiencesConversionRate/client/Client.ts">burnRatesHotelXpUsingGet</a>({ ...params }) -> ArlemiPostmanApi.BurnPointsRatio</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```typescript
await client.hotelExperiencesConversionRate.burnRatesHotelXpUsingGet({
    hotelCode: "NOV"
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

**request:** `ArlemiPostmanApi.BurnRatesHotelXpUsingGetRequest` 
    
</dd>
</dl>

<dl>
<dd>

**requestOptions:** `HotelExperiencesConversionRateClient.RequestOptions` 
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## HotelExperiencesBurnPoints
<details><summary><code>client.hotelExperiencesBurnPoints.<a href="/src/api/resources/hotelExperiencesBurnPoints/client/Client.ts">hotelXpBurn</a>({ ...params }) -> ArlemiPostmanApi.HotelXpBurnPointResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```typescript
await client.hotelExperiencesBurnPoints.hotelXpBurn();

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

**request:** `ArlemiPostmanApi.HotelXpBurnPointRequest` 
    
</dd>
</dl>

<dl>
<dd>

**requestOptions:** `HotelExperiencesBurnPointsClient.RequestOptions` 
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.hotelExperiencesBurnPoints.<a href="/src/api/resources/hotelExperiencesBurnPoints/client/Client.ts">updateHotelXpBurnDebitDate</a>({ ...params }) -> ArlemiPostmanApi.UpdateDebitDateResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```typescript
await client.hotelExperiencesBurnPoints.updateHotelXpBurnDebitDate({
    "x-traceid": "GUID",
    transactionId: "TR_BURN_APIGEE_20260722_100000",
    body: {
        newXpDebitDate: "newXpDebitDate"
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

**request:** `ArlemiPostmanApi.UpdateHotelXpBurnDebitDateRequest` 
    
</dd>
</dl>

<dl>
<dd>

**requestOptions:** `HotelExperiencesBurnPointsClient.RequestOptions` 
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## PartnerExperiencesBurnEligibility
<details><summary><code>client.partnerExperiencesBurnEligibility.<a href="/src/api/resources/partnerExperiencesBurnEligibility/client/Client.ts">checkEligibilityPartnerXpUsingGet</a>({ ...params }) -> ArlemiPostmanApi.BurnEligibleResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve a Partner Experiences Burn eligibility to redeem Accor Loyalty Points in a payment service. You are calling with a Bearer Token (OIDC JWT with PMID claim) and an Apigee API key.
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
await client.partnerExperiencesBurnEligibility.checkEligibilityPartnerXpUsingGet({
    "x-traceid": "GUID",
    pmid: "0883662A",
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

**request:** `ArlemiPostmanApi.CheckEligibilityPartnerXpUsingGetRequest` 
    
</dd>
</dl>

<dl>
<dd>

**requestOptions:** `PartnerExperiencesBurnEligibilityClient.RequestOptions` 
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## PartnerExperiencesConversionRate
<details><summary><code>client.partnerExperiencesConversionRate.<a href="/src/api/resources/partnerExperiencesConversionRate/client/Client.ts">burnRatesPartnerXpUsingGet</a>() -> ArlemiPostmanApi.BurnPointsRatio</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```typescript
await client.partnerExperiencesConversionRate.burnRatesPartnerXpUsingGet();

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

**requestOptions:** `PartnerExperiencesConversionRateClient.RequestOptions` 
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## PartnerExperiencesBurnPoints
<details><summary><code>client.partnerExperiencesBurnPoints.<a href="/src/api/resources/partnerExperiencesBurnPoints/client/Client.ts">partnerxpBurnUsingPost</a>({ ...params }) -> ArlemiPostmanApi.PartnerXpBurnPointResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```typescript
await client.partnerExperiencesBurnPoints.partnerxpBurnUsingPost({
    "x-traceid": "GUID",
    Idempotencykey: "request_unique_ID",
    transactionInformation: {
        pmid: "1234567A",
        transactionId: "6546546546",
        transactionType: "FNB",
        transactionAmountOfPoints: 4000,
        transactionAmountInEuros: 80,
        transactionAmountInCurrency: 69.2,
        currencyID: "GBP"
    },
    trackingInformation: {
        channel: "RESTAURANT",
        origin: "PAT"
    },
    partnerXpInformation: {
        xpDebitDate: "xpDebitDate",
        xpType: "NO LIMITLESS - THIRD PARTY",
        xpCountryCode: "BR",
        xpMechanism: "AUCTION,PRIZE DRAWS,REDEMPTION"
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

**request:** `ArlemiPostmanApi.PartnerXpBurnPointRequest` 
    
</dd>
</dl>

<dl>
<dd>

**requestOptions:** `PartnerExperiencesBurnPointsClient.RequestOptions` 
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.partnerExperiencesBurnPoints.<a href="/src/api/resources/partnerExperiencesBurnPoints/client/Client.ts">updatePartnerXpBurnDebitDate</a>({ ...params }) -> ArlemiPostmanApi.UpdateDebitDateResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```typescript
await client.partnerExperiencesBurnPoints.updatePartnerXpBurnDebitDate({
    "x-traceid": "GUID",
    transactionId: "TR_BURN_APIGEE_20260722_100000",
    body: {
        newXpDebitDate: "newXpDebitDate"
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

**request:** `ArlemiPostmanApi.UpdatePartnerXpBurnDebitDateRequest` 
    
</dd>
</dl>

<dl>
<dd>

**requestOptions:** `PartnerExperiencesBurnPointsClient.RequestOptions` 
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## HotelExperiencesReleasePoints
<details><summary><code>client.hotelExperiencesReleasePoints.<a href="/src/api/resources/hotelExperiencesReleasePoints/client/Client.ts">hotelxpReleasepointsUsingPost</a>({ ...params }) -> ArlemiPostmanApi.ReleasePointResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```typescript
await client.hotelExperiencesReleasePoints.hotelxpReleasepointsUsingPost({
    "x-traceid": "GUID",
    Idempotencykey: "request_unique_ID",
    body: {
        pmid: "0883662A (mandatory)",
        transactionId: "transactionId"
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

**request:** `ArlemiPostmanApi.HotelxpReleasepointsUsingPostRequest` 
    
</dd>
</dl>

<dl>
<dd>

**requestOptions:** `HotelExperiencesReleasePointsClient.RequestOptions` 
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## PartnerExperiencesReleasePoints
<details><summary><code>client.partnerExperiencesReleasePoints.<a href="/src/api/resources/partnerExperiencesReleasePoints/client/Client.ts">partnerxReleasepointsUsingPost</a>({ ...params }) -> ArlemiPostmanApi.ReleasePointResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```typescript
await client.partnerExperiencesReleasePoints.partnerxReleasepointsUsingPost({
    "x-traceid": "GUID",
    Idempotencykey: "request_unique_ID",
    body: {
        pmid: "0883662A (mandatory)",
        transactionId: "transactionId"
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

**request:** `ArlemiPostmanApi.PartnerxReleasepointsUsingPostRequest` 
    
</dd>
</dl>

<dl>
<dd>

**requestOptions:** `PartnerExperiencesReleasePointsClient.RequestOptions` 
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

