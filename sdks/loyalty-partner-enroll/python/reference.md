# Reference
<details><summary><code>client.<a href="src/arlemi_postman/client.py">partner_enroll</a>(...) -> PartnerEnrollResponse</code></summary>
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
    api_key="<value>",
    environment=ArlemiPostmanApiEnvironment.DEFAULT,
)

client.partner_enroll(
    external_id="$uniqueId",
    civility="MS",
    last_name="McClane",
    first_name="John",
    country="US",
    language="en",
    email="john.mcclane@aol.com",
    accepted_tand_c=True,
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

**external_id:** `str` — This ID is used as a primary key in the system. Please provide the unique ID of the customer in your system.
    
</dd>
</dl>

<dl>
<dd>

**civility:** `PartnerEnrollRequestBodyCivility` — Possible values are 'MS' (Miss), 'MR' (Sir), 'PRO' (Professor), 'MRS' (Madam), and 'DOC' (Doctor).
    
</dd>
</dl>

<dl>
<dd>

**last_name:** `str` — Last name of the customer to enroll. Must not exceed 25 characters.
    
</dd>
</dl>

<dl>
<dd>

**first_name:** `str` — First name of the customer to enroll. Must not exceed 25 characters.
    
</dd>
</dl>

<dl>
<dd>

**country:** `str` — Customer's country code in [ISO 639-1 alpha-2 format](https://fr.wikipedia.org/wiki/Liste_des_codes_ISO_639-1).
    
</dd>
</dl>

<dl>
<dd>

**language:** `str` — Customer's preferred language for communications in [ISO 639-1 format](https://en.wikipedia.org/wiki/List_of_ISO_639-1_codes).
    
</dd>
</dl>

<dl>
<dd>

**email:** `str` — Customer's email.
    
</dd>
</dl>

<dl>
<dd>

**accepted_tand_c:** `bool` — Whether the loyalty program's T&Cs have been accepted by the contact during enrollment. If false, the contact will need to accept T&Cs while accessing their online account on all.accor.com for the first time before being able to benefit from member rates. If true, T&C accepted OK.
    
</dd>
</dl>

<dl>
<dd>

**phone_prefix:** `typing.Optional[str]` — International prefix defined in [wikipedia](https://en.wikipedia.org/wiki/List_of_country_calling_codes). Fill only if the phone is verified; otherwise, leave undefined.
    
</dd>
</dl>

<dl>
<dd>

**phone_number:** `typing.Optional[str]` — Customer's telephone number. Fill only if the phone is verified; otherwise, leave undefined.
    
</dd>
</dl>

<dl>
<dd>

**opt_ins:** `typing.Optional[typing.List[str]]` — Array of newsletter codes to which the guest wants to subscribe. Please ask Accor dev team for the values to use (can be empty).
    
</dd>
</dl>

<dl>
<dd>

**hotel_code:** `typing.Optional[str]` — ID of the hotel. Please ask Accor dev team for the values to use (can be undefined).
    
</dd>
</dl>

<dl>
<dd>

**channel:** `typing.Optional[str]` — Channel used by the customer to enroll. Please ask Accor dev team for the values to use (can be undefined).
    
</dd>
</dl>

<dl>
<dd>

**promotion_code:** `typing.Optional[str]` — If the customer has a promotion code. Please ask Accor dev team for the values to use (can be undefined).
    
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

