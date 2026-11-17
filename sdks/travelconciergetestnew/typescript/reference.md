# Reference
## Health
<details><summary><code>client.health.<a href="/src/api/resources/health/client/Client.ts">healthcheckHealthcheckGet</a>() -> Record&lt;string, string&gt;</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Health check endpoint for service status.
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
await client.health.healthcheckHealthcheckGet();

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

**requestOptions:** `HealthClient.RequestOptions` 
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.health.<a href="/src/api/resources/health/client/Client.ts">healthcheckHealthcheckNewGet</a>() -> Record&lt;string, string&gt;</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Health check endpoint for service status.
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
await client.health.healthcheckHealthcheckNewGet();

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

**requestOptions:** `HealthClient.RequestOptions` 
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.health.<a href="/src/api/resources/health/client/Client.ts">healthcheckHealthcheckNewNewGet</a>() -> Record&lt;string, string&gt;</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Health check endpoint for service status.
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
await client.health.healthcheckHealthcheckNewNewGet();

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

**requestOptions:** `HealthClient.RequestOptions` 
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## HotelSearch
<details><summary><code>client.hotelSearch.<a href="/src/api/resources/hotelSearch/client/Client.ts">searchEndpointSearchPost</a>({ ...params }) -> ArlemiPostmanApi.ApiResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieves a list of hotels based on a human query, if successful.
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
await client.hotelSearch.searchEndpointSearchPost({
    user_query: "user_query"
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

**request:** `ArlemiPostmanApi.ApiRequest` 
    
</dd>
</dl>

<dl>
<dd>

**requestOptions:** `HotelSearchClient.RequestOptions` 
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## HotelInformation
<details><summary><code>client.hotelInformation.<a href="/src/api/resources/hotelInformation/client/Client.ts">hotelInfoEndpointHotelInfoPost</a>({ ...params }) -> ArlemiPostmanApi.ApiResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Handles queries about specific hotels. Identifies the hotel in the query, then returns detailed information.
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
await client.hotelInformation.hotelInfoEndpointHotelInfoPost({
    user_query: "user_query"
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

**request:** `ArlemiPostmanApi.ApiRequest` 
    
</dd>
</dl>

<dl>
<dd>

**requestOptions:** `HotelInformationClient.RequestOptions` 
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Faq
<details><summary><code>client.faq.<a href="/src/api/resources/faq/client/Client.ts">endpointFaqPost</a>({ ...params }) -> ArlemiPostmanApi.ApiResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Answers questions using the Accor multichannel FAQ knowledge base. Retrieves the relevant FAQ entries and, for signed-in guests, tailors the answer to their loyalty account.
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
await client.faq.endpointFaqPost({
    user_query: "user_query"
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

**request:** `ArlemiPostmanApi.ApiRequest` 
    
</dd>
</dl>

<dl>
<dd>

**requestOptions:** `FaqClient.RequestOptions` 
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Invoice
<details><summary><code>client.invoice.<a href="/src/api/resources/invoice/client/Client.ts">endpointInvoicePost</a>({ ...params }) -> ArlemiPostmanApi.ApiResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Handles queries related to invoices and bookings. Retrieves invoice URLs linked to the authenticated user's bookings. The `auth_token` field is required to identify the guest.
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
await client.invoice.endpointInvoicePost({
    user_query: "user_query"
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

**request:** `ArlemiPostmanApi.ApiRequest` 
    
</dd>
</dl>

<dl>
<dd>

**requestOptions:** `InvoiceClient.RequestOptions` 
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Agent
<details><summary><code>client.agent.<a href="/src/api/resources/agent/client/Client.ts">endpointAgentPost</a>({ ...params }) -> void</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns real-time responses as Server-Sent Events (`text/event-stream`). Beta: behavior and response format may change without notice.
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
await client.agent.endpointAgentPost({
    user_query: "user_query"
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

**request:** `ArlemiPostmanApi.ApiRequest` 
    
</dd>
</dl>

<dl>
<dd>

**requestOptions:** `AgentClient.RequestOptions` 
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.agent.<a href="/src/api/resources/agent/client/Client.ts">shouldBeHereEndpointAgentPost</a>({ ...params }) -> void</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns real-time responses as Server-Sent Events (`text/event-stream`). Beta: behavior and response format may change without notice.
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
await client.agent.shouldBeHereEndpointAgentPost({
    user_query: "user_query"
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

**request:** `ArlemiPostmanApi.ApiRequest` 
    
</dd>
</dl>

<dl>
<dd>

**requestOptions:** `AgentClient.RequestOptions` 
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Quiq
<details><summary><code>client.quiq.<a href="/src/api/resources/quiq/client/Client.ts">webhookEndpointQuiqWebhookPost</a>() -> void</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Receives Quiq webhook events, relays customer messages to the unified ai-core-engine agent, and posts the agent's answer back to Quiq via the Send Message v2 API.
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
await client.quiq.webhookEndpointQuiqWebhookPost();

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

**requestOptions:** `QuiqClient.RequestOptions` 
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## ClaimPoints
<details><summary><code>client.claimPoints.<a href="/src/api/resources/claimPoints/client/Client.ts">agentEndpointClaimPointsPost</a>({ ...params }) -> ArlemiPostmanApi.ApiResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Handles loyalty points claim requests. Identifies the hotel and processes the points claim for the authenticated user.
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
await client.claimPoints.agentEndpointClaimPointsPost({
    user_query: "user_query"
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

**request:** `ArlemiPostmanApi.ApiRequest` 
    
</dd>
</dl>

<dl>
<dd>

**requestOptions:** `ClaimPointsClient.RequestOptions` 
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

