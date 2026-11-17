# Reference
## Attribution
<details><summary><code>client.attribution.<a href="src/arlemi_postman/attribution/client.py">attribute_traffic</a>(...) -> AttributionResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Performs attribution qualification based on the provided identifiers
and existing attribution cookies.

## How It Works

1. **Web Applications**: Automatically use HttpOnly `affcookie` from browser
2. **Mobile Applications**: Send `affcookieApp` in request body
3. **Cross-Platform**: Send both cookies for unified attribution

## Attribution Sources (Three-Way Comparison)

The API compares up to three attribution sources:

| Source | Origin | Description |
|--------|--------|-------------|
| **Current Lever** | URL parameters | `currentSourceId` and `currentMerchantId` from current visit |
| **Web Cookie** | Browser cookie | `affcookie` - encrypted attribution from previous web visits |
| **Mobile App Cookie** | Request body | `affcookieApp` - encrypted attribution from app |

## Selection Algorithm

The API applies the following priority rules:

1. **All Different Categories**: Select source with maximum lever category
2. **All Same Category**: Keep current visit
3. **Current = Web Category**: Keep current visit
4. **Current = App Category**: Keep current visit
5. **Web = App (no current)**: Keep web attribution
6. **Legacy (2-way)**: Current >= Web → Current wins

## Lever Categories

Traffic sources are classified by strategic value:

- **Category 5**: Premium partnerships
- **Category 4**: High-value acquisition (SEO, SEM, paid search)
- **Category 3**: Marketing relationships (email, CRM)
- **Category 2**: Low-value channels (direct access)
- **Category 1**: Non-qualified or errors

Higher categories take precedence in attribution.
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

client.attribution.attribute_traffic(
    current_source_id="googleads",
    current_merchant_id="campaign-summer-2026",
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

**affcookie:** `typing.Optional[str]` 

Encrypted attribution cookie for web applications.

Optional. Usually retrieved automatically from the HttpOnly
Cookie header by the API.

Backend consumers may explicitly provide this value.
    
</dd>
</dl>

<dl>
<dd>

**current_source_id:** `typing.Optional[str]` — Current source identifier.
    
</dd>
</dl>

<dl>
<dd>

**current_merchant_id:** `typing.Optional[str]` — Current merchant identifier.
    
</dd>
</dl>

<dl>
<dd>

**affcookie_app:** `typing.Optional[str]` 

Mobile application attribution cookie.

Used by native mobile applications when browser cookies
are not available.

When both affcookie and affcookieApp are provided, the API
performs a three-way comparison to determine the best attribution.
    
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

