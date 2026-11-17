# Reference
## Link
<details><summary><code>client.link.<a href="/src/api/resources/link/client/Client.ts">readContactUsingGet</a>({ ...params }) -> ArlemiPostmanApi.LinkResponseEntity</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

ALL Partner Loyalty Link API REST it is a synchronous web service that aims to Link accounts or subscribe PARTNER and ACCOR Live Limitless CrossRewards Partnership Program members. By this mean been able to enroll to the CrossRewards Partnership Program on both loyalty programs. This action allows to the member immediately generous offers or benefits obtained within the CrossRewards program subscription.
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
await client.link.readContactUsingGet({
    pmid: "0883662A",
    memberExternalId: "84500065984411",
    channel: "PARTNER"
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

**request:** `ArlemiPostmanApi.LinkRequest` 
    
</dd>
</dl>

<dl>
<dd>

**requestOptions:** `LinkClient.RequestOptions` 
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Unlink
<details><summary><code>client.unlink.<a href="/src/api/resources/unlink/client/Client.ts">unlinkMemberUsingPost</a>({ ...params }) -> void</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Unlink account member in both Loyalty CrossRewards Partnership Programs. ALL Partner Loyalty Unlink API REST it is a synchronous web service that aims to unlink accounts or unsubscribe Partner and ACCOR Live Limitless Crossrewards Partnership Program members. By this mean been able to stop the Crossrewards Partnership Program on both loyalty programs.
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
await client.unlink.unlinkMemberUsingPost({
    pmid: "0883662A",
    memberExternalId: "84500065984411",
    channel: "PARTNER"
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

**request:** `ArlemiPostmanApi.UnlinkRequest` 
    
</dd>
</dl>

<dl>
<dd>

**requestOptions:** `UnlinkClient.RequestOptions` 
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

