# Reference
## GetContactWithoutOidcBearerToken
<details><summary><code>client.getContactWithoutOidcBearerToken.<a href="/src/api/resources/getContactWithoutOidcBearerToken/client/Client.ts">getPmid</a>({ ...params }) -> ArlemiPostmanApi.GetContactResponseBody</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

The purpose of this service is to consult all information for an existing guest<br />When you are calling from a backend (non authenticated mode) - This mode will be submitted to approval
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
await client.getContactWithoutOidcBearerToken.getPmid({
    "X-TRACEID": "$sessionId",
    "X-ORIGIN": "PartnerName.com",
    "X-WCC-OPERATOR": "source_system_login_f_lastname",
    "X-WCC-HOTEL": "0785",
    pmid: "5206183B"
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

**request:** `ArlemiPostmanApi.GetPmidRequest` 
    
</dd>
</dl>

<dl>
<dd>

**requestOptions:** `GetContactWithoutOidcBearerTokenClient.RequestOptions` 
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## GetContactWithOidcBearerToken
<details><summary><code>client.getContactWithOidcBearerToken.<a href="/src/api/resources/getContactWithOidcBearerToken/client/Client.ts">getMe</a>({ ...params }) -> ArlemiPostmanApi.GetContactResponseBody</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

The purpose of this service is to consult all information for an existing guest<br />When you are calling with a customer's OIDC bearer token (customer authenticated mode)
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
await client.getContactWithOidcBearerToken.getMe({
    "X-TRACEID": "$sessionId",
    "X-ORIGIN": "PartnerName.com",
    "X-WCC-OPERATOR": "source_system_login_f_lastname",
    "X-WCC-HOTEL": "0785"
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

**request:** `ArlemiPostmanApi.GetMeRequest` 
    
</dd>
</dl>

<dl>
<dd>

**requestOptions:** `GetContactWithOidcBearerTokenClient.RequestOptions` 
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## SearchContactWithoutOidcBearerToken
<details><summary><code>client.searchContactWithoutOidcBearerToken.<a href="/src/api/resources/searchContactWithoutOidcBearerToken/client/Client.ts">searchContact</a>({ ...params }) -> ArlemiPostmanApi.GetContactResponseBody[]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Searching for customers from outside of ACCOR's information system will be submitted to the security team's approval and will require a strong business use case. All search criterias are case insensitive. All search criterias are limited to 1 value. (1 email, 1 name, 1 cardnumber, 1 externalId) All searches have been limited to a maximum of 100 results in output.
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
await client.searchContactWithoutOidcBearerToken.searchContact({
    "x-traceid": "GUID"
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

**request:** `ArlemiPostmanApi.SearchContactRequest` 
    
</dd>
</dl>

<dl>
<dd>

**requestOptions:** `SearchContactWithoutOidcBearerTokenClient.RequestOptions` 
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

