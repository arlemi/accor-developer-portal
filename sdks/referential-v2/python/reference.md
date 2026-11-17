# Reference
## ReferentialsList
<details><summary><code>client.referentials_list.<a href="src/arlemi_postman/referentials_list/client.py">referential_categories</a>(...) -> ReferentialMiddleware</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Listing of all (or subset) referentials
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
    api_key="<value>",
    environment=ArlemiPostmanApiEnvironment.DEFAULT,
)

client.referentials_list.referential_categories(
    expand=[
        "all"
    ],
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

**expand:** `typing.Optional[typing.Union[GetReferentialsV2ListsRequestExpandItem, typing.Sequence[GetReferentialsV2ListsRequestExpandItem]]]` — list of referential to return.
    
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

## ReferentialAmenities
<details><summary><code>client.referential_amenities.<a href="src/arlemi_postman/referential_amenities/client.py">referential_amenity</a>(...) -> ReferentialAmenity</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Amenities referential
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
    api_key="<value>",
    environment=ArlemiPostmanApiEnvironment.DEFAULT,
)

client.referential_amenities.referential_amenity()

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

**html_output:** `typing.Optional[bool]` — Transform markdown description to html format. Currently only applicable for eco_certified amenity for its description only
    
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

