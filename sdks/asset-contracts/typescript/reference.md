# Reference
## Contracts
<details><summary><code>client.contracts.<a href="/src/api/resources/contracts/client/Client.ts">listContracts</a>({ ...params }) -> ArlemiPostmanApi.ContractListResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```typescript
await client.contracts.listContracts();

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

**request:** `ArlemiPostmanApi.ListContractsRequest` 
    
</dd>
</dl>

<dl>
<dd>

**requestOptions:** `ContractsClient.RequestOptions` 
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.contracts.<a href="/src/api/resources/contracts/client/Client.ts">upsertContract</a>({ ...params }) -> ArlemiPostmanApi.ContractResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Creates a new contract when it does not exist or updates it when the incoming payload is newer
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
await client.contracts.upsertContract({
    contract_number: "contract_number",
    interface_version: "interface_version",
    source_system: "source_system",
    date_updated: "2024-01-15T09:30:00Z",
    api_call_timestamp: "2024-01-15T09:30:00Z"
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

**request:** `ArlemiPostmanApi.ContractRequest` 
    
</dd>
</dl>

<dl>
<dd>

**requestOptions:** `ContractsClient.RequestOptions` 
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.contracts.<a href="/src/api/resources/contracts/client/Client.ts">getContract</a>({ ...params }) -> ArlemiPostmanApi.ContractResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```typescript
await client.contracts.getContract({
    contract_number: "contract_number"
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

**request:** `ArlemiPostmanApi.GetContractRequest` 
    
</dd>
</dl>

<dl>
<dd>

**requestOptions:** `ContractsClient.RequestOptions` 
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## HealthCheck
<details><summary><code>client.healthCheck.<a href="/src/api/resources/healthCheck/client/Client.ts">health</a>() -> ArlemiPostmanApi.HealthcheckStatus</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the current status of the service along with a timestamp.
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
await client.healthCheck.health();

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

**requestOptions:** `HealthCheckClient.RequestOptions` 
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

