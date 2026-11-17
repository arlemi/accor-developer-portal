# Reference
## GraphQL
<details><summary><code>client.graph_ql.<a href="src/arlemi_postman/graph_ql/client.py">booking_graphql</a>(...) -> typing.Dict[str, typing.Any]</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from arlemi_postman import ArlemiPostmanApi

client = ArlemiPostmanApi(
    api_key="<value>",
    api_key="<x-api-key>",
    base_url="https://yourhost.com/path/to/api",
)

client.graph_ql.booking_graphql()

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

**query:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**operation_name:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**variables:** `typing.Optional[typing.Dict[str, typing.Any]]` 
    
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

## REST
<details><summary><code>client.rest.<a href="src/arlemi_postman/rest/client.py">post_acrs_groups_search</a>()</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from arlemi_postman import ArlemiPostmanApi

client = ArlemiPostmanApi(
    api_key="<value>",
    api_key="<x-api-key>",
    base_url="https://yourhost.com/path/to/api",
)

client.rest.post_acrs_groups_search()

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

<details><summary><code>client.rest.<a href="src/arlemi_postman/rest/client.py">get_acrs_retrieve_groups_by_group_cf_number</a>(...)</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from arlemi_postman import ArlemiPostmanApi

client = ArlemiPostmanApi(
    api_key="<value>",
    api_key="<x-api-key>",
    base_url="https://yourhost.com/path/to/api",
)

client.rest.get_acrs_retrieve_groups_by_group_cf_number(
    group_cf_number="groupCfNumber",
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

**group_cf_number:** `str` 
    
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

<details><summary><code>client.rest.<a href="src/arlemi_postman/rest/client.py">post_booking_room_create</a>()</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from arlemi_postman import ArlemiPostmanApi

client = ArlemiPostmanApi(
    api_key="<value>",
    api_key="<x-api-key>",
    base_url="https://yourhost.com/path/to/api",
)

client.rest.post_booking_room_create()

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

<details><summary><code>client.rest.<a href="src/arlemi_postman/rest/client.py">get_booking_room_user_by_pm_id</a>(...)</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from arlemi_postman import ArlemiPostmanApi

client = ArlemiPostmanApi(
    api_key="<value>",
    api_key="<x-api-key>",
    base_url="https://yourhost.com/path/to/api",
)

client.rest.get_booking_room_user_by_pm_id(
    pm_id="pmId",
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

**pm_id:** `str` 
    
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

<details><summary><code>client.rest.<a href="src/arlemi_postman/rest/client.py">get_booking_room_by_tars_id</a>(...)</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from arlemi_postman import ArlemiPostmanApi

client = ArlemiPostmanApi(
    api_key="<value>",
    api_key="<x-api-key>",
    base_url="https://yourhost.com/path/to/api",
)

client.rest.get_booking_room_by_tars_id(
    tars_id="tarsId",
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

**tars_id:** `str` 
    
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

<details><summary><code>client.rest.<a href="src/arlemi_postman/rest/client.py">post_booking_create</a>()</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from arlemi_postman import ArlemiPostmanApi

client = ArlemiPostmanApi(
    api_key="<value>",
    api_key="<x-api-key>",
    base_url="https://yourhost.com/path/to/api",
)

client.rest.post_booking_create()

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

<details><summary><code>client.rest.<a href="src/arlemi_postman/rest/client.py">get_booking_user_by_pm_id</a>(...)</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from arlemi_postman import ArlemiPostmanApi

client = ArlemiPostmanApi(
    api_key="<value>",
    api_key="<x-api-key>",
    base_url="https://yourhost.com/path/to/api",
)

client.rest.get_booking_user_by_pm_id(
    pm_id="pmId",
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

**pm_id:** `str` 
    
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

<details><summary><code>client.rest.<a href="src/arlemi_postman/rest/client.py">get_booking_by_tars_id</a>(...)</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from arlemi_postman import ArlemiPostmanApi

client = ArlemiPostmanApi(
    api_key="<value>",
    api_key="<x-api-key>",
    base_url="https://yourhost.com/path/to/api",
)

client.rest.get_booking_by_tars_id(
    tars_id="tarsId",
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

**tars_id:** `str` 
    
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

<details><summary><code>client.rest.<a href="src/arlemi_postman/rest/client.py">post_distribution_booking_update</a>()</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from arlemi_postman import ArlemiPostmanApi

client = ArlemiPostmanApi(
    api_key="<value>",
    api_key="<x-api-key>",
    base_url="https://yourhost.com/path/to/api",
)

client.rest.post_distribution_booking_update()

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

<details><summary><code>client.rest.<a href="src/arlemi_postman/rest/client.py">post_distribution_rfp_update</a>()</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from arlemi_postman import ArlemiPostmanApi

client = ArlemiPostmanApi(
    api_key="<value>",
    api_key="<x-api-key>",
    base_url="https://yourhost.com/path/to/api",
)

client.rest.post_distribution_rfp_update()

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

<details><summary><code>client.rest.<a href="src/arlemi_postman/rest/client.py">get_healthcheck</a>()</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from arlemi_postman import ArlemiPostmanApi

client = ArlemiPostmanApi(
    api_key="<value>",
    api_key="<x-api-key>",
    base_url="https://yourhost.com/path/to/api",
)

client.rest.get_healthcheck()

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

<details><summary><code>client.rest.<a href="src/arlemi_postman/rest/client.py">get_rfp_parent_by_rfp_parent_id</a>(...)</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from arlemi_postman import ArlemiPostmanApi

client = ArlemiPostmanApi(
    api_key="<value>",
    api_key="<x-api-key>",
    base_url="https://yourhost.com/path/to/api",
)

client.rest.get_rfp_parent_by_rfp_parent_id(
    rfp_parent_id="rfpParentId",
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

**rfp_parent_id:** `str` 
    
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

<details><summary><code>client.rest.<a href="src/arlemi_postman/rest/client.py">get_rfp_user</a>()</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from arlemi_postman import ArlemiPostmanApi

client = ArlemiPostmanApi(
    api_key="<value>",
    api_key="<x-api-key>",
    base_url="https://yourhost.com/path/to/api",
)

client.rest.get_rfp_user()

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

<details><summary><code>client.rest.<a href="src/arlemi_postman/rest/client.py">get_rfp_by_rfp_id</a>(...)</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from arlemi_postman import ArlemiPostmanApi

client = ArlemiPostmanApi(
    api_key="<value>",
    api_key="<x-api-key>",
    base_url="https://yourhost.com/path/to/api",
)

client.rest.get_rfp_by_rfp_id(
    rfp_id="rfpId",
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

**rfp_id:** `str` 
    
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

<details><summary><code>client.rest.<a href="src/arlemi_postman/rest/client.py">post_rfps</a>()</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from arlemi_postman import ArlemiPostmanApi

client = ArlemiPostmanApi(
    api_key="<value>",
    api_key="<x-api-key>",
    base_url="https://yourhost.com/path/to/api",
)

client.rest.post_rfps()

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

<details><summary><code>client.rest.<a href="src/arlemi_postman/rest/client.py">get_rfps_parent_by_rfp_parent_id</a>(...)</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from arlemi_postman import ArlemiPostmanApi

client = ArlemiPostmanApi(
    api_key="<value>",
    api_key="<x-api-key>",
    base_url="https://yourhost.com/path/to/api",
)

client.rest.get_rfps_parent_by_rfp_parent_id(
    rfp_parent_id="rfpParentId",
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

**rfp_parent_id:** `str` 
    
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

<details><summary><code>client.rest.<a href="src/arlemi_postman/rest/client.py">get_rfps_user</a>()</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from arlemi_postman import ArlemiPostmanApi

client = ArlemiPostmanApi(
    api_key="<value>",
    api_key="<x-api-key>",
    base_url="https://yourhost.com/path/to/api",
)

client.rest.get_rfps_user()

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

<details><summary><code>client.rest.<a href="src/arlemi_postman/rest/client.py">get_rfps_by_rfp_id</a>(...)</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from arlemi_postman import ArlemiPostmanApi

client = ArlemiPostmanApi(
    api_key="<value>",
    api_key="<x-api-key>",
    base_url="https://yourhost.com/path/to/api",
)

client.rest.get_rfps_by_rfp_id(
    rfp_id="rfpId",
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

**rfp_id:** `str` 
    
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

<details><summary><code>client.rest.<a href="src/arlemi_postman/rest/client.py">get_version</a>()</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from arlemi_postman import ArlemiPostmanApi

client = ArlemiPostmanApi(
    api_key="<value>",
    api_key="<x-api-key>",
    base_url="https://yourhost.com/path/to/api",
)

client.rest.get_version()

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

