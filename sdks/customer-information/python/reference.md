# Reference
## GetContactWithoutOidcBearerToken
<details><summary><code>client.get_contact_without_oidc_bearer_token.<a href="src/arlemi_postman/get_contact_without_oidc_bearer_token/client.py">get_pmid</a>(...) -> GetContactResponseBody</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

The purpose of this service is to consult all information for an existing guest<br />When you are calling from a backend (non authenticated mode) - This mode will be submitted to approval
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

client.get_contact_without_oidc_bearer_token.get_pmid(
    pmid="5206183B",
    traceid="$sessionId",
    origin="PartnerName.com",
    wcc_operator="source_system_login_f_lastname",
    wcc_hotel="0785",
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

**pmid:** `str` — Personal Member Identification number<br />The only Id to be used and recognized across all Accor's IT ecosystem
    
</dd>
</dl>

<dl>
<dd>

**traceid:** `typing.Optional[str]` — use a recognizable, unique id from your own system - for debugging purposes
    
</dd>
</dl>

<dl>
<dd>

**origin:** `typing.Optional[str]` — use a recognizable, unique name - for debugging purposes
    
</dd>
</dl>

<dl>
<dd>

**wcc_operator:** `typing.Optional[str]` — for operators that perform modifications on behalf of final guest<br />Important for tracability
    
</dd>
</dl>

<dl>
<dd>

**wcc_hotel:** `typing.Optional[str]` — for operators that perform modifications on behalf of final guest<br />Important for tracability
    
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

## GetContactWithOidcBearerToken
<details><summary><code>client.get_contact_with_oidc_bearer_token.<a href="src/arlemi_postman/get_contact_with_oidc_bearer_token/client.py">get_me</a>(...) -> GetContactResponseBody</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

The purpose of this service is to consult all information for an existing guest<br />When you are calling with a customer's OIDC bearer token (customer authenticated mode)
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

client.get_contact_with_oidc_bearer_token.get_me(
    traceid="$sessionId",
    origin="PartnerName.com",
    wcc_operator="source_system_login_f_lastname",
    wcc_hotel="0785",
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

**traceid:** `typing.Optional[str]` — use a recognizable, unique id from your own system - for debugging purposes
    
</dd>
</dl>

<dl>
<dd>

**origin:** `typing.Optional[str]` — use a recognizable, unique name - for debugging purposes
    
</dd>
</dl>

<dl>
<dd>

**wcc_operator:** `typing.Optional[str]` — for operators that perform modifications on behalf of final guest<br />Important for tracability
    
</dd>
</dl>

<dl>
<dd>

**wcc_hotel:** `typing.Optional[str]` — for operators that perform modifications on behalf of final guest<br />Important for tracability
    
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

## SearchContactWithoutOidcBearerToken
<details><summary><code>client.search_contact_without_oidc_bearer_token.<a href="src/arlemi_postman/search_contact_without_oidc_bearer_token/client.py">search_contact</a>(...) -> typing.List[GetContactResponseBody]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Searching for customers from outside of ACCOR's information system will be submitted to the security team's approval and will require a strong business use case. All search criterias are case insensitive. All search criterias are limited to 1 value. (1 email, 1 name, 1 cardnumber, 1 externalId) All searches have been limited to a maximum of 100 results in output.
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

client.search_contact_without_oidc_bearer_token.search_contact(
    traceid="GUID",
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

**origin:** `typing.Literal` — use a recognizable name - for debugging purposes
    
</dd>
</dl>

<dl>
<dd>

**email:** `typing.Optional[str]` — Search a contact by his email address. Exclusive search term, cannot be use with other criterias
    
</dd>
</dl>

<dl>
<dd>

**contact_id:** `typing.Optional[str]` — Search a contact by his contactId (old identifier, use if you know what you are doing). Exclusive search term, cannot be use with other criterias
    
</dd>
</dl>

<dl>
<dd>

**lastname:** `typing.Optional[str]` — Search a contact by his lastname. can be used with firstname, city and countrycode to filter results
    
</dd>
</dl>

<dl>
<dd>

**firstname:** `typing.Optional[str]` — Search a contact by his lastname and filter results using firstname
    
</dd>
</dl>

<dl>
<dd>

**city:** `typing.Optional[str]` — Search a contact by his lastname and filter results using city
    
</dd>
</dl>

<dl>
<dd>

**countrycode:** `typing.Optional[str]` — Search a contact by his lastname and filter results using countrycode
    
</dd>
</dl>

<dl>
<dd>

**cardnumber:** `typing.Optional[str]` — Search a contact by his member's loyalty or subscription cardnumber. Exclusive search term, cannot be use with other criterias
    
</dd>
</dl>

<dl>
<dd>

**externalid:** `typing.Optional[str]` — Search a contact by his externalId. Must be used with systemCode. Can be used to retrieve contacts created or updated from outside of ACCOR's information system
    
</dd>
</dl>

<dl>
<dd>

**systemcode:** `typing.Optional[str]` — Search a contact by his systemCode. Must be used with externalId.
    
</dd>
</dl>

<dl>
<dd>

**phone:** `typing.Optional[str]` — Search a contact by his phone number. Exclusive search term, cannot be use with other criterias
    
</dd>
</dl>

<dl>
<dd>

**q:** `typing.Optional[str]` — Fuzzy search accepting (in no particular order) :pmid,firstName,lastName,addresse,city,postalCode,country,cardNumber,email
    
</dd>
</dl>

<dl>
<dd>

**delegate:** `typing.Optional[bool]` — for B2B apps only.<br/>Indicates whether a third party will be acting on behalf of the customer (true), or if the customer is using the service/application himself (false). When true, the operator will not be able to burn points online on behalf of the loyalty member if his terms and conditions have not been accepted.In this particular case, loyalty.memberInfo.displayBurnOnline will be false instead of true.<br/>false by default.
    
</dd>
</dl>

<dl>
<dd>

**fields:** `typing.Optional[str]` — Fields can be used to show or exclude the desired objects from the api's output.<br/><a href="https://developer.accor.com/api-portfolio/easy-customer/get-customer#masks" target="_blank
    
</dd>
</dl>

<dl>
<dd>

**filter:** `typing.Optional[str]` — Filters can be used when retrieving contacts to eliminate certain values within lists.<br/><a href="https://developer.accor.com/api-portfolio/easy-customer/get-customer#filters" target="_blank">Documentation</a>
    
</dd>
</dl>

<dl>
<dd>

**geocoding:** `typing.Optional[str]` — Country codes and State codes will be returned in ISO or GEO format<br/>ISO by default
    
</dd>
</dl>

<dl>
<dd>

**language:** `typing.Optional[str]` — Labels will be returned in the specified languages<br/> Example labels are newsletters susbscriptions, preferences...<br/> possible languages in <a href="https://developer.accor.com/api-portfolio/easy-customer/referentials#languages" target="_blank">Documentation</a><br/>en by default
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — limit is 100 max. Can be reduced with this param
    
</dd>
</dl>

<dl>
<dd>

**reachable_filter:** `typing.Optional[bool]` — When true, Will return an empty response if the contact  isReachable = false.<br/> isReachable = false means the contact has been created in MDM via booking information. The contact did not explicitly enroll in MDM and should not be considered as an explicit contact.<br/> default false
    
</dd>
</dl>

<dl>
<dd>

**traceid:** `typing.Optional[str]` — use a recognizable, unique id from your own system - for debugging purposes
    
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

