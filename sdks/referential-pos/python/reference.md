# Reference
<details><summary><code>client.<a href="src/arlemi_postman/client.py">get_countries</a>(...)</code></summary>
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
    base_url="https://yourhost.com/path/to/api",
)

client.get_countries(
    site_code="siteCode",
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

**site_code:** `str` 
    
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

<details><summary><code>client.<a href="src/arlemi_postman/client.py">get_currencies</a>(...)</code></summary>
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
    base_url="https://yourhost.com/path/to/api",
)

client.get_currencies(
    group_by_continent=True,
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

**group_by_continent:** `bool` — "true" to group currencies by continent, "false" for a flat, deduplicated, alphabetically sorted list.
    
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

<details><summary><code>client.<a href="src/arlemi_postman/client.py">get_country_language_auto</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

The exact behaviour depends on `usecase`. `languageCodeFromPage` is only required for `usecase=pageWithPointOfSaleAndOrLanguage`. The `rootDomain` use case may return a reduced body (redirection only) when resolution fails. Sets the displayZone, userLocalization, contribZone, userLang, userCurrency and x-aem-variant cookies, except when resolution fails for `rootDomain`.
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

client = ArlemiPostmanApi(
    base_url="https://yourhost.com/path/to/api",
)

client.get_country_language_auto(
    usecase="rootDomain",
    iso_country_code="isoCountryCode",
    language_code="languageCode",
    site_code="siteCode",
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

**usecase:** `GetCountryLanguageAutoRequestUsecase` 
    
</dd>
</dl>

<dl>
<dd>

**iso_country_code:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**language_code:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**site_code:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**accor_country_code:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**point_of_sale_code:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**language_code_from_page:** `typing.Optional[str]` — Required only for usecase=pageWithPointOfSaleAndOrLanguage.
    
</dd>
</dl>

<dl>
<dd>

**point_of_sale_code_from_page:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**currency_code:** `typing.Optional[str]` — Overrides the currency resolved for the country (e.g. "EUR").
    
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

<details><summary><code>client.<a href="src/arlemi_postman/client.py">get_country_language_manual</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Sets the displayZone, userLocalization, contribZone, userLang, userCurrency and x-aem-variant cookies.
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

client = ArlemiPostmanApi(
    base_url="https://yourhost.com/path/to/api",
)

client.get_country_language_manual(
    accor_country_code="accorCountryCode",
    language_code="languageCode",
    site_code="siteCode",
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

**accor_country_code:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**language_code:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**site_code:** `str` 
    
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

<details><summary><code>client.<a href="src/arlemi_postman/client.py">get_currency_manual</a>(...)</code></summary>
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
    base_url="https://yourhost.com/path/to/api",
)

client.get_currency_manual(
    currency_code="currencyCode",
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

**currency_code:** `str` 
    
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

<details><summary><code>client.<a href="src/arlemi_postman/client.py">get_war_referential</a>(...)</code></summary>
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
    base_url="https://yourhost.com/path/to/api",
)

client.get_war_referential(
    site_code="siteCode",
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

**site_code:** `str` 
    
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

