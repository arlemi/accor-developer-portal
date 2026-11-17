# Reference
## GetAccorContactNumbers
<details><summary><code>client.get_accor_contact_numbers.<a href="src/arlemi_postman/get_accor_contact_numbers/client.py">get_contact_number</a>(...) -> GetContactNumberResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve hotel contact number based on customer's country and language.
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

client.get_accor_contact_numbers.get_contact_number(
    country="country",
    language="language",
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

**country:** `str` — Customer's country (e.g., Brazil, France).
    
</dd>
</dl>

<dl>
<dd>

**language:** `str` — Customer's language (e.g., EN, FR).
    
</dd>
</dl>

<dl>
<dd>

**touchpoint:** `typing.Optional[str]` — touchpoint codes (e.g., X1, 4N, ZH).
    
</dd>
</dl>

<dl>
<dd>

**card_types:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Card Type (e.g., A1, A2, etc).
    
</dd>
</dl>

<dl>
<dd>

**context_site:** `typing.Optional[str]` — Context Site (e.g., Accor, etc).
    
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

