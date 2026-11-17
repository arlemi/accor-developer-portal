# Reference
<details><summary><code>client.<a href="/src/Client.ts">getCountries</a>({ ...params }) -> void</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```typescript
await client.getCountries({
    siteCode: "siteCode"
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

**request:** `ArlemiPostmanApi.GetCountriesRequest` 
    
</dd>
</dl>

<dl>
<dd>

**requestOptions:** `ArlemiPostmanApiClient.RequestOptions` 
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="/src/Client.ts">getCurrencies</a>({ ...params }) -> void</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```typescript
await client.getCurrencies({
    groupByContinent: true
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

**request:** `ArlemiPostmanApi.GetCurrenciesRequest` 
    
</dd>
</dl>

<dl>
<dd>

**requestOptions:** `ArlemiPostmanApiClient.RequestOptions` 
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="/src/Client.ts">getCountryLanguageAuto</a>({ ...params }) -> void</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

The exact behaviour depends on `usecase`. `languageCodeFromPage` is only required for `usecase=pageWithPointOfSaleAndOrLanguage`. The `rootDomain` use case may return a reduced body (redirection only) when resolution fails. Sets the displayZone, userLocalization, contribZone, userLang, userCurrency and x-aem-variant cookies, except when resolution fails for `rootDomain`.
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
await client.getCountryLanguageAuto({
    usecase: "rootDomain",
    isoCountryCode: "isoCountryCode",
    languageCode: "languageCode",
    siteCode: "siteCode"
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

**request:** `ArlemiPostmanApi.GetCountryLanguageAutoRequest` 
    
</dd>
</dl>

<dl>
<dd>

**requestOptions:** `ArlemiPostmanApiClient.RequestOptions` 
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="/src/Client.ts">getCountryLanguageManual</a>({ ...params }) -> void</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Sets the displayZone, userLocalization, contribZone, userLang, userCurrency and x-aem-variant cookies.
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
await client.getCountryLanguageManual({
    accorCountryCode: "accorCountryCode",
    languageCode: "languageCode",
    siteCode: "siteCode"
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

**request:** `ArlemiPostmanApi.GetCountryLanguageManualRequest` 
    
</dd>
</dl>

<dl>
<dd>

**requestOptions:** `ArlemiPostmanApiClient.RequestOptions` 
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="/src/Client.ts">getCurrencyManual</a>({ ...params }) -> void</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```typescript
await client.getCurrencyManual({
    currencyCode: "currencyCode"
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

**request:** `ArlemiPostmanApi.GetCurrencyManualRequest` 
    
</dd>
</dl>

<dl>
<dd>

**requestOptions:** `ArlemiPostmanApiClient.RequestOptions` 
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="/src/Client.ts">getWarReferential</a>({ ...params }) -> void</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```typescript
await client.getWarReferential({
    siteCode: "siteCode"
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

**request:** `ArlemiPostmanApi.GetWarReferentialRequest` 
    
</dd>
</dl>

<dl>
<dd>

**requestOptions:** `ArlemiPostmanApiClient.RequestOptions` 
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

