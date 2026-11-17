# Reference
## Link
<details><summary><code>client.link.<a href="src/arlemi_postman/link/client.py">read_contact_using_get</a>(...) -> LinkResponseEntity</code></summary>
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

```python
from arlemi_postman import ArlemiPostmanApi
from arlemi_postman.environment import ArlemiPostmanApiEnvironment

client = ArlemiPostmanApi(
    token="<token>",
    traceid="<x-traceid>",
    apikey="<apikey>",
    environment=ArlemiPostmanApiEnvironment.DEFAULT,
)

client.link.read_contact_using_get(
    pmid="0883662A",
    member_external_id="84500065984411",
    channel="PARTNER",
)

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

**pmid:** `str` — Personal Member Identifier. The PMID is Accor’s ID of a Member accross all systems.Always 8 char.
    
</dd>
</dl>

<dl>
<dd>

**member_external_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**channel:** `typing.Optional[LinkRequestChannel]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Unlink
<details><summary><code>client.unlink.<a href="src/arlemi_postman/unlink/client.py">unlink_member_using_post</a>(...)</code></summary>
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

```python
from arlemi_postman import ArlemiPostmanApi
from arlemi_postman.environment import ArlemiPostmanApiEnvironment

client = ArlemiPostmanApi(
    token="<token>",
    traceid="<x-traceid>",
    apikey="<apikey>",
    environment=ArlemiPostmanApiEnvironment.DEFAULT,
)

client.unlink.unlink_member_using_post(
    pmid="0883662A",
    member_external_id="84500065984411",
    channel="PARTNER",
)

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

**pmid:** `str` — Personal Member Identifier. The PMID is Accor’s ID of a Member accross all systems. Always 8 char.
    
</dd>
</dl>

<dl>
<dd>

**member_external_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**channel:** `typing.Optional[UnlinkRequestChannel]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

