# Reference
## Contracts
<details><summary><code>client.contracts.<a href="src/arlemi_postman/contracts/client.py">list_contracts</a>(...) -> ContractListResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from arlemi_postman import ArlemiPostmanApi
from arlemi_postman.environment import ArlemiPostmanApiEnvironment

client = ArlemiPostmanApi(
    environment=ArlemiPostmanApiEnvironment.DEFAULT,
)

client.contracts.list_contracts()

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

**contract_id:** `typing.Optional[str]` — Contract number filter (contains)
    
</dd>
</dl>

<dl>
<dd>

**status:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Workflow statuses filter (repeatable)
    
</dd>
</dl>

<dl>
<dd>

**record_type:** `typing.Optional[str]` — Record type filter
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Maximum items to return
    
</dd>
</dl>

<dl>
<dd>

**offset:** `typing.Optional[int]` — Offset for pagination
    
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

<details><summary><code>client.contracts.<a href="src/arlemi_postman/contracts/client.py">upsert_contract</a>(...) -> ContractResponse</code></summary>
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

```python
from arlemi_postman import ArlemiPostmanApi
from arlemi_postman.environment import ArlemiPostmanApiEnvironment
import datetime

client = ArlemiPostmanApi(
    environment=ArlemiPostmanApiEnvironment.DEFAULT,
)

client.contracts.upsert_contract(
    contract_number="contract_number",
    interface_version="interface_version",
    source_system="source_system",
    date_updated=datetime.datetime.fromisoformat("2024-01-15T09:30:00+00:00"),
    api_call_timestamp=datetime.datetime.fromisoformat("2024-01-15T09:30:00+00:00"),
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

**contract_number:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**interface_version:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**source_system:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**date_updated:** `datetime.datetime` 
    
</dd>
</dl>

<dl>
<dd>

**api_call_timestamp:** `datetime.datetime` 
    
</dd>
</dl>

<dl>
<dd>

**record_type:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**parent_contract_number:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**contract_type:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**contract_sub_category:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**wfstate:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**company_name:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**asset_creator:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**renewal_type_link:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**contract_start_date:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**contract_end_date:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**brands:** `typing.Optional[typing.List[str]]` 
    
</dd>
</dl>

<dl>
<dd>

**territory_limitation:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**geographical_scope:** `typing.Optional[typing.List[str]]` 
    
</dd>
</dl>

<dl>
<dd>

**media_restrictions:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**allowed_media_formats:** `typing.Optional[typing.List[str]]` 
    
</dd>
</dl>

<dl>
<dd>

**partner_brand:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**paid_model_specific_clause:** `typing.Optional[str]` 
    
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

<details><summary><code>client.contracts.<a href="src/arlemi_postman/contracts/client.py">get_contract</a>(...) -> ContractResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from arlemi_postman import ArlemiPostmanApi
from arlemi_postman.environment import ArlemiPostmanApiEnvironment

client = ArlemiPostmanApi(
    environment=ArlemiPostmanApiEnvironment.DEFAULT,
)

client.contracts.get_contract(
    contract_number="contract_number",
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

**contract_number:** `str` — Contract number
    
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

## HealthCheck
<details><summary><code>client.health_check.<a href="src/arlemi_postman/health_check/client.py">health</a>() -> HealthcheckStatus</code></summary>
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

```python
from arlemi_postman import ArlemiPostmanApi
from arlemi_postman.environment import ArlemiPostmanApiEnvironment

client = ArlemiPostmanApi(
    environment=ArlemiPostmanApiEnvironment.DEFAULT,
)

client.health_check.health()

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

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

