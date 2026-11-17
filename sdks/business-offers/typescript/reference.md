# Reference
## Best Offers
<details><summary><code>client.bestOffers.<a href="/src/api/resources/bestOffers/client/Client.ts">getAvailabilitiesBestOffers</a>({ ...params }) -> ArlemiPostmanApi.BestOfferResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This endpoint allows partners to retrieve the best available offers for a list of hotels, including the cheapest offers per hotel.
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
await client.bestOffers.getAvailabilitiesBestOffers({
    hotelIds: ["D785", "7008", "F950", "FSRG1", "H8189"],
    dateIn: "2023-05-22",
    "lengthOfStay.value": 3,
    "lengthOfStay.unit": "NIGHT",
    adults: 1,
    currency: "CAD",
    countryMarket: "CA",
    disability: true,
    hideMemberRate: false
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

**request:** `ArlemiPostmanApi.GetAvailabilitiesBestOffersRequest` 
    
</dd>
</dl>

<dl>
<dd>

**requestOptions:** `BestOffersClient.RequestOptions` 
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.bestOffers.<a href="/src/api/resources/bestOffers/client/Client.ts">postAvailabilitiesBestOffers</a>({ ...params }) -> ArlemiPostmanApi.BestOfferResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This endpoint allows partners to retrieve the best available offers for a list of hotels, including the cheapest offers per hotel.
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
await client.bestOffers.postAvailabilitiesBestOffers({
    hotelIds: ["0911", "0360"],
    dateIn: "2024-03-20",
    lengthOfStay: {
        value: 3,
        unit: "NIGHT"
    },
    adults: 2,
    childrenAges: [5, 7],
    currency: "USD",
    countryMarket: "US",
    concession: {
        unit: "STAY_PLUS",
        value: 1
    },
    disability: false,
    type: "ROOM"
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

**request:** `ArlemiPostmanApi.BestOfferRequest` 
    
</dd>
</dl>

<dl>
<dd>

**requestOptions:** `BestOffersClient.RequestOptions` 
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.bestOffers.<a href="/src/api/resources/bestOffers/client/Client.ts">getHotelCalendarBestOffers</a>({ ...params }) -> ArlemiPostmanApi.CalendarBestOffersResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This endpoint provides the best and cheapest daily offers with availability for a specified period to populate a pricing calendar.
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
await client.bestOffers.getHotelCalendarBestOffers({
    hotelId: "D785",
    from: "2023-05-22",
    to: "2023-05-22",
    "lengthOfStay.value": 3,
    "lengthOfStay.unit": "NIGHT",
    adults: 1,
    currency: "CAD",
    countryMarket: "CA"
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

**request:** `ArlemiPostmanApi.GetHotelCalendarBestOffersRequest` 
    
</dd>
</dl>

<dl>
<dd>

**requestOptions:** `BestOffersClient.RequestOptions` 
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Offers
<details><summary><code>client.offers.<a href="/src/api/resources/offers/client/Client.ts">getHotelAvailabilitiesOffers</a>({ ...params }) -> ArlemiPostmanApi.OffersResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This endpoint allows partners to retrieve the best available offers for a specific hotel, including the cheapest offer per product.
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
await client.offers.getHotelAvailabilitiesOffers({
    hotelId: "D785",
    dateIn: "2023-12-01",
    lengthOfStay: {
        value: 3,
        unit: "NIGHT"
    },
    adults: 2,
    childrenAges: [5, 7],
    concession: {
        unit: "STAY_PLUS",
        value: 1
    },
    currency: "USD",
    countryMarket: "US",
    type: "ROOM",
    selectionStep: 1,
    includeAverageAmount: false,
    selection: [{
            offerId: "Ykrcky5MhjZo0GPo5V",
            productCode: "QED",
            childrenAges: [5, 7],
            adults: 2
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

**request:** `ArlemiPostmanApi.OfferRequest` 
    
</dd>
</dl>

<dl>
<dd>

**requestOptions:** `OffersClient.RequestOptions` 
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Pricing Conditions
<details><summary><code>client.pricingConditions.<a href="/src/api/resources/pricingConditions/client/Client.ts">getPricingConditions</a>({ ...params }) -> ArlemiPostmanApi.PricingConditionsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This endpoint allows partners to retrieve pricing conditions for a specific offer.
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
await client.pricingConditions.getPricingConditions({
    offerId: "Ykrcky5MhjZo0GPo5V",
    countryMarket: "CA",
    currency: "CAD",
    includeAverageAmount: false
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

**request:** `ArlemiPostmanApi.GetPricingConditionsRequest` 
    
</dd>
</dl>

<dl>
<dd>

**requestOptions:** `PricingConditionsClient.RequestOptions` 
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.pricingConditions.<a href="/src/api/resources/pricingConditions/client/Client.ts">getPricingConditionsByOfferId</a>({ ...params }) -> ArlemiPostmanApi.PricingConditionsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This endpoint allows partners to retrieve pricing conditions for a specific offer.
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
await client.pricingConditions.getPricingConditionsByOfferId({
    offerId: "Ykrcky5MhjZo0GPo5V",
    countryMarket: "CA",
    currency: "CAD",
    includeAverageAmount: false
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

**request:** `ArlemiPostmanApi.GetPricingConditionsByOfferIdRequest` 
    
</dd>
</dl>

<dl>
<dd>

**requestOptions:** `PricingConditionsClient.RequestOptions` 
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Options
<details><summary><code>client.options.<a href="/src/api/resources/options/client/Client.ts">getAvailabilitiesOffersOptions</a>({ ...params }) -> ArlemiPostmanApi.Options</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This endpoint allows partners to retrieve available options and upsells for a list of offers, including the best available options for each offer.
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
await client.options.getAvailabilitiesOffersOptions({
    offerIds: ["Ykrcky5MhjZo0GPo5V", "Zercky4MhjZo0GTo2V"],
    countryMarket: "CA",
    currency: "CAD",
    totalRoomInBasket: 2,
    includeAverageAmount: false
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

**request:** `ArlemiPostmanApi.GetAvailabilitiesOffersOptionsRequest` 
    
</dd>
</dl>

<dl>
<dd>

**requestOptions:** `OptionsClient.RequestOptions` 
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

