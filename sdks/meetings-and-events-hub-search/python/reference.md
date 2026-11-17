# Reference
## GraphQL
<details><summary><code>client.graph_ql.<a href="src/arlemi_postman/graph_ql/client.py">search_graphql</a>(...) -> typing.Dict[str, typing.Any]</code></summary>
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

client.graph_ql.search_graphql()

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

<details><summary><code>client.rest.<a href="src/arlemi_postman/rest/client.py">get_property_list</a>()</code></summary>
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

client.rest.get_property_list()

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

<details><summary><code>client.rest.<a href="src/arlemi_postman/rest/client.py">post_property_search_bestoffers</a>()</code></summary>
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

client.rest.post_property_search_bestoffers()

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

<details><summary><code>client.rest.<a href="src/arlemi_postman/rest/client.py">get_property_by_id</a>(...)</code></summary>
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

client.rest.get_property_by_id(
    id="id",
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

**id:** `str` 
    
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

<details><summary><code>client.rest.<a href="src/arlemi_postman/rest/client.py">get_property_by_id_amenities</a>(...)</code></summary>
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

client.rest.get_property_by_id_amenities(
    id="id",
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

**id:** `str` 
    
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

<details><summary><code>client.rest.<a href="src/arlemi_postman/rest/client.py">get_property_by_id_facilities</a>(...)</code></summary>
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

client.rest.get_property_by_id_facilities(
    id="id",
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

**id:** `str` 
    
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

<details><summary><code>client.rest.<a href="src/arlemi_postman/rest/client.py">get_property_by_id_media_details</a>(...)</code></summary>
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

client.rest.get_property_by_id_media_details(
    id="id",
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

**id:** `str` 
    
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

<details><summary><code>client.rest.<a href="src/arlemi_postman/rest/client.py">post_property_by_id_meeting_rooms</a>(...)</code></summary>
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

client.rest.post_property_by_id_meeting_rooms(
    id="id",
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

**id:** `str` 
    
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

<details><summary><code>client.rest.<a href="src/arlemi_postman/rest/client.py">post_property_by_id_options</a>(...)</code></summary>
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

client.rest.post_property_by_id_options(
    id="id",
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

**id:** `str` 
    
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

<details><summary><code>client.rest.<a href="src/arlemi_postman/rest/client.py">get_property_by_id_reviews</a>(...)</code></summary>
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

client.rest.get_property_by_id_reviews(
    id="id",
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

**id:** `str` 
    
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

<details><summary><code>client.rest.<a href="src/arlemi_postman/rest/client.py">post_property_by_id_rooms</a>(...)</code></summary>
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

client.rest.post_property_by_id_rooms(
    id="id",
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

**id:** `str` 
    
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

<details><summary><code>client.rest.<a href="src/arlemi_postman/rest/client.py">get_referentials_accommodation_assets</a>()</code></summary>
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

client.rest.get_referentials_accommodation_assets()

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

<details><summary><code>client.rest.<a href="src/arlemi_postman/rest/client.py">get_referentials_accommodation_beddings</a>()</code></summary>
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

client.rest.get_referentials_accommodation_beddings()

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

<details><summary><code>client.rest.<a href="src/arlemi_postman/rest/client.py">get_referentials_accommodation_extras</a>()</code></summary>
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

client.rest.get_referentials_accommodation_extras()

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

<details><summary><code>client.rest.<a href="src/arlemi_postman/rest/client.py">get_referentials_accommodation_views</a>()</code></summary>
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

client.rest.get_referentials_accommodation_views()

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

<details><summary><code>client.rest.<a href="src/arlemi_postman/rest/client.py">get_referentials_amenities</a>()</code></summary>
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

client.rest.get_referentials_amenities()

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

<details><summary><code>client.rest.<a href="src/arlemi_postman/rest/client.py">get_referentials_brands</a>()</code></summary>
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

client.rest.get_referentials_brands()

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

<details><summary><code>client.rest.<a href="src/arlemi_postman/rest/client.py">get_referentials_civilities</a>()</code></summary>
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

client.rest.get_referentials_civilities()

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

<details><summary><code>client.rest.<a href="src/arlemi_postman/rest/client.py">get_referentials_countries</a>()</code></summary>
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

client.rest.get_referentials_countries()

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

<details><summary><code>client.rest.<a href="src/arlemi_postman/rest/client.py">get_referentials_currencies</a>()</code></summary>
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

client.rest.get_referentials_currencies()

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

<details><summary><code>client.rest.<a href="src/arlemi_postman/rest/client.py">get_referentials_drinks</a>()</code></summary>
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

client.rest.get_referentials_drinks()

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

<details><summary><code>client.rest.<a href="src/arlemi_postman/rest/client.py">get_referentials_meal_plans</a>()</code></summary>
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

client.rest.get_referentials_meal_plans()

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

<details><summary><code>client.rest.<a href="src/arlemi_postman/rest/client.py">get_referentials_meeting_room_amenities</a>()</code></summary>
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

client.rest.get_referentials_meeting_room_amenities()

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

<details><summary><code>client.rest.<a href="src/arlemi_postman/rest/client.py">get_referentials_payment_means</a>()</code></summary>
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

client.rest.get_referentials_payment_means()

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

<details><summary><code>client.rest.<a href="src/arlemi_postman/rest/client.py">post_referentials_phone_validate</a>()</code></summary>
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

client.rest.post_referentials_phone_validate()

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

<details><summary><code>client.rest.<a href="src/arlemi_postman/rest/client.py">get_referentials_snacks</a>()</code></summary>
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

client.rest.get_referentials_snacks()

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

<details><summary><code>client.rest.<a href="src/arlemi_postman/rest/client.py">post_webhooks_meeting_package_property_created</a>()</code></summary>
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

client.rest.post_webhooks_meeting_package_property_created()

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

<details><summary><code>client.rest.<a href="src/arlemi_postman/rest/client.py">post_webhooks_property_referential_app_property_upserted</a>()</code></summary>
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

client.rest.post_webhooks_property_referential_app_property_upserted()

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

