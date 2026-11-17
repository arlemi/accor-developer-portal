# Reference
## GenericEarnPoints
<details><summary><code>client.genericEarnPoints.<a href="/src/api/resources/genericEarnPoints/client/Client.ts">earnPartnerLoyaltyPointsConversion</a>({ ...params }) -> ArlemiPostmanApi.EarnPartnerResponse</code></summary>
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

```typescript
await client.genericEarnPoints.earnPartnerLoyaltyPointsConversion({
    amountAllPoints: 500,
    transactionDate: "2024-12-25T14:30:00Z",
    transactionId: "TX123456789",
    transactionType: "CREDIT",
    animationCode: "ANIM2024",
    turnoverExcludingTax: 1000.5,
    partnerCode: "PARTNER123",
    currencyCode: "USD",
    partnerCardType: "GOLD",
    pmid: "PMID56789"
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

**request:** `ArlemiPostmanApi.EarnPartnerGenericRequest` 
    
</dd>
</dl>

<dl>
<dd>

**requestOptions:** `GenericEarnPointsClient.RequestOptions` 
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

