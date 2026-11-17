# Reference
## PartnerBurnPoints
<details><summary><code>client.partner_burn_points.<a href="src/arlemi_postman/partner_burn_points/client.py">burn_points_using_post</a>(...) -> PartnerBurnPointResponse</code></summary>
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
    token="<token>",
    apikey="<apikey>",
    environment=ArlemiPostmanApiEnvironment.DEFAULT,
)

client.partner_burn_points.burn_points_using_post(
    traceid="GUID",
    idempotencykey="request_unique_ID",
    points_debit_date="2022-11-14",
    partner_code="511",
    pmid="1949404A",
    amount_of_points=1.1,
    gross_amount=1.1,
    tax_excluded_price=1.1,
    currency="USD",
    partner_operation_id="transaction_ID",
    transaction_label="Burn ALL Mobility services or Burn ALL Experiences= SupplierName or FleetName or ActivityName – Trip ID or OrderID= Partner Display TripID or OrderID.(mandatory => Description of the transaction made by the ALL member. Max 164 characters.)",
    transaction_type="ADJ",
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

**traceid:** `str` — use a recognizable, unique id from your own system - for debugging purposes
    
</dd>
</dl>

<dl>
<dd>

**idempotencykey:** `str` — Request unique ID / Unique UUID key for each request.
    
</dd>
</dl>

<dl>
<dd>

**points_debit_date:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**partner_code:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**pmid:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**amount_of_points:** `float` 
    
</dd>
</dl>

<dl>
<dd>

**gross_amount:** `float` 
    
</dd>
</dl>

<dl>
<dd>

**tax_excluded_price:** `float` 
    
</dd>
</dl>

<dl>
<dd>

**currency:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**partner_operation_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**transaction_label:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**transaction_type:** `PartnerBurnPointRequestTransactionType` 
    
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

## RefundBurnPoints
<details><summary><code>client.refund_burn_points.<a href="src/arlemi_postman/refund_burn_points/client.py">refund_burn_points_using_post</a>(...) -> PartnerBurnPointResponse</code></summary>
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
    token="<token>",
    apikey="<apikey>",
    environment=ArlemiPostmanApiEnvironment.DEFAULT,
)

client.refund_burn_points.refund_burn_points_using_post(
    traceid="GUID",
    partner_code="512",
    pmid="0883662A",
    request_unique_id="12eb8ec2-dcc3-4f6b-9fad-8eaed9c1bc2b",
    transaction_id="D9C1-BC2B",
    transaction_label="Burn Regularization ALL Mobility services or Burn Regularization ALL Experiences= SupplierName or FleetName or ActivityName – Trip ID or OrderID= Partner Display TripID or OrderID.",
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

**traceid:** `str` — use a recognizable, unique id from your own system - for debugging purposes
    
</dd>
</dl>

<dl>
<dd>

**partner_code:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**pmid:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**transaction_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_unique_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**transaction_label:** `typing.Optional[str]` 
    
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

## PartnerReleasePoints
<details><summary><code>client.partner_release_points.<a href="src/arlemi_postman/partner_release_points/client.py">release_points_post</a>(...) -> PartnerBurnPointResponse</code></summary>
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
    token="<token>",
    apikey="<apikey>",
    environment=ArlemiPostmanApiEnvironment.DEFAULT,
)

client.partner_release_points.release_points_post(
    traceid="GUID",
    partner_code="512",
    partner_operationid="D9C1-BC2B",
    transaction_type="RLS",
    cancellation_rate=50,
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

**traceid:** `str` — use a recognizable, unique id from your own system - for debugging purposes
    
</dd>
</dl>

<dl>
<dd>

**partner_code:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**partner_operationid:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**transaction_type:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**cancellation_rate:** `typing.Optional[float]` 
    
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

## PartnerBurnEligibility
<details><summary><code>client.partner_burn_eligibility.<a href="src/arlemi_postman/partner_burn_eligibility/client.py">is_eligible_using_get</a>(...) -> IsEligibleResponseEntity</code></summary>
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
    token="<token>",
    apikey="<apikey>",
    environment=ArlemiPostmanApiEnvironment.DEFAULT,
)

client.partner_burn_eligibility.is_eligible_using_get(
    pmid="0883662A",
    partner_code="partnerCode",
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

**pmid:** `str` — The ALL Loyalty Personal Member ID
    
</dd>
</dl>

<dl>
<dd>

**partner_code:** `str` — The partner code
    
</dd>
</dl>

<dl>
<dd>

**origin:** `typing.Literal` — use a recognizable name - for debugging purposes
    
</dd>
</dl>

<dl>
<dd>

**traceid:** `str` — use a recognizable, unique id from your own system - for debugging purposes
    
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

## CurrencyRate
<details><summary><code>client.currency_rate.<a href="src/arlemi_postman/currency_rate/client.py">currency_rate_list_using_get11</a>() -> CurrencyRateListResponseEntity</code></summary>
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
    token="<token>",
    apikey="<apikey>",
    environment=ArlemiPostmanApiEnvironment.DEFAULT,
)

client.currency_rate.currency_rate_list_using_get11()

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

<details><summary><code>client.currency_rate.<a href="src/arlemi_postman/currency_rate/client.py">currency_rate_using_get11</a>(...) -> CurrencyRateResponseEntity</code></summary>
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
    token="<token>",
    apikey="<apikey>",
    environment=ArlemiPostmanApiEnvironment.DEFAULT,
)

client.currency_rate.currency_rate_using_get11(
    currency="COP",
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

**currency:** `str` — The ISO4217 code for currency used. There is three-digit code number assigned to each currency. The rate at which one currency will be exchanged for another.
    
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

## PartnerConversionRate
<details><summary><code>client.partner_conversion_rate.<a href="src/arlemi_postman/partner_conversion_rate/client.py">conversion_rate_using_get</a>(...) -> EarnBurnPointsRatio</code></summary>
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
    token="<token>",
    apikey="<apikey>",
    environment=ArlemiPostmanApiEnvironment.DEFAULT,
)

client.partner_conversion_rate.conversion_rate_using_get(
    partner_code="partnerCode",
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

**partner_code:** `str` — The partner code
    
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

## BrandBurnPoints
<details><summary><code>client.brand_burn_points.<a href="src/arlemi_postman/brand_burn_points/client.py">brand_burn_using_post</a>(...) -> BrandBurnPointResponse</code></summary>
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
    token="<token>",
    apikey="<apikey>",
    environment=ArlemiPostmanApiEnvironment.DEFAULT,
)

client.brand_burn_points.brand_burn_using_post(
    traceid="GUID",
    idempotencykey="request_unique_ID",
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

**traceid:** `str` — use a recognizable, unique id from your own system - for debugging purposes
    
</dd>
</dl>

<dl>
<dd>

**idempotencykey:** `str` — Request unique ID / Unique UUID key for each request.
    
</dd>
</dl>

<dl>
<dd>

**transaction_information:** `typing.Optional[TransactionInformation]` 
    
</dd>
</dl>

<dl>
<dd>

**tracking_information:** `typing.Optional[TrackingInformation]` 
    
</dd>
</dl>

<dl>
<dd>

**booking_information:** `typing.Optional[BookingInformation]` 
    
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

## BrandBurnEligibility
<details><summary><code>client.brand_burn_eligibility.<a href="src/arlemi_postman/brand_burn_eligibility/client.py">check_eligibility_using_get</a>(...) -> BurnEligibleResponse</code></summary>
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
    token="<token>",
    apikey="<apikey>",
    environment=ArlemiPostmanApiEnvironment.DEFAULT,
)

client.brand_burn_eligibility.check_eligibility_using_get(
    pmid="0883662A",
    brand_code="NOV",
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

**pmid:** `str` — The ALL Loyalty Personal Member ID
    
</dd>
</dl>

<dl>
<dd>

**brand_code:** `str` — The brand code
    
</dd>
</dl>

<dl>
<dd>

**origin:** `typing.Literal` — use a recognizable name - for debugging purposes
    
</dd>
</dl>

<dl>
<dd>

**traceid:** `str` — use a recognizable, unique id from your own system - for debugging purposes
    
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

## BrandConversionRate
<details><summary><code>client.brand_conversion_rate.<a href="src/arlemi_postman/brand_conversion_rate/client.py">burn_rates_using_get</a>(...) -> BurnPointsRatio</code></summary>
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
    token="<token>",
    apikey="<apikey>",
    environment=ArlemiPostmanApiEnvironment.DEFAULT,
)

client.brand_conversion_rate.burn_rates_using_get(
    brand_code="NOV",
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

**brand_code:** `str` — The brand code
    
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

## BrandReleasePoints
<details><summary><code>client.brand_release_points.<a href="src/arlemi_postman/brand_release_points/client.py">release_points_using_post</a>(...) -> BrandReleasePointResponse</code></summary>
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
    token="<token>",
    apikey="<apikey>",
    environment=ArlemiPostmanApiEnvironment.DEFAULT,
)

client.brand_release_points.release_points_using_post(
    traceid="GUID",
    pmid="1856096A",
    transaction_id="TRANSA10000220",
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

**traceid:** `str` — use a recognizable, unique id from your own system - for debugging purposes
    
</dd>
</dl>

<dl>
<dd>

**pmid:** `typing.Optional[str]` — Personal Member IDentification
    
</dd>
</dl>

<dl>
<dd>

**transaction_id:** `typing.Optional[str]` — Brand transaction ID
    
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

## FnBBurnEligibility
<details><summary><code>client.fn_b_burn_eligibility.<a href="src/arlemi_postman/fn_b_burn_eligibility/client.py">check_eligibility_fn_b_using_get</a>(...) -> BurnEligibleResponse</code></summary>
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
    token="<token>",
    apikey="<apikey>",
    environment=ArlemiPostmanApiEnvironment.DEFAULT,
)

client.fn_b_burn_eligibility.check_eligibility_fn_b_using_get(
    pmid="0883662A",
    brand_code="NOV",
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

**pmid:** `str` — The ALL Loyalty Personal Member ID
    
</dd>
</dl>

<dl>
<dd>

**brand_code:** `str` — The brand code
    
</dd>
</dl>

<dl>
<dd>

**origin:** `typing.Literal` — use a recognizable name - for debugging purposes
    
</dd>
</dl>

<dl>
<dd>

**traceid:** `str` — use a recognizable, unique id from your own system - for debugging purposes
    
</dd>
</dl>

<dl>
<dd>

**currency:** `typing.Optional[str]` — the currency
    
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

## FnBConversionRate
<details><summary><code>client.fn_b_conversion_rate.<a href="src/arlemi_postman/fn_b_conversion_rate/client.py">burn_rates_fn_b_using_get</a>(...) -> BurnPointsRatio</code></summary>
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
    token="<token>",
    apikey="<apikey>",
    environment=ArlemiPostmanApiEnvironment.DEFAULT,
)

client.fn_b_conversion_rate.burn_rates_fn_b_using_get(
    hotel_code="NOV",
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

**hotel_code:** `str` — The hotel code
    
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

## FnbBurnPoints
<details><summary><code>client.fnb_burn_points.<a href="src/arlemi_postman/fnb_burn_points/client.py">fnb_burn_using_post</a>(...) -> FnbBurnPointResponse</code></summary>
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
    token="<token>",
    apikey="<apikey>",
    environment=ArlemiPostmanApiEnvironment.DEFAULT,
)

client.fnb_burn_points.fnb_burn_using_post(
    traceid="GUID",
    idempotencykey="request_unique_ID",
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

**traceid:** `str` — use a recognizable, unique id from your own system - for debugging purposes
    
</dd>
</dl>

<dl>
<dd>

**idempotencykey:** `str` — Request unique ID / Unique UUID key for each request.
    
</dd>
</dl>

<dl>
<dd>

**transaction_information:** `typing.Optional[FnbTransactionInformation]` 
    
</dd>
</dl>

<dl>
<dd>

**tracking_information:** `typing.Optional[TrackingInformation]` 
    
</dd>
</dl>

<dl>
<dd>

**restaurant_information:** `typing.Optional[RestaurantInformation]` 
    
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

## FnBReleasePoints
<details><summary><code>client.fn_b_release_points.<a href="src/arlemi_postman/fn_b_release_points/client.py">release_points_fn_b_using_post</a>(...) -> ReleasePointResponse</code></summary>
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
    token="<token>",
    apikey="<apikey>",
    environment=ArlemiPostmanApiEnvironment.DEFAULT,
)

client.fn_b_release_points.release_points_fn_b_using_post(
    traceid="GUID",
    pmid="1856096A",
    transaction_id="TRANSA10000220",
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

**traceid:** `str` — use a recognizable, unique id from your own system - for debugging purposes
    
</dd>
</dl>

<dl>
<dd>

**request:** `ReleasePointRequest` 
    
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

## BurnHotelExperiencesEligibility
<details><summary><code>client.burn_hotel_experiences_eligibility.<a href="src/arlemi_postman/burn_hotel_experiences_eligibility/client.py">check_eligibility</a>(...) -> BurnEligibleResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get burn eligibility for given hotelCode and pmid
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
    apikey="<apikey>",
    environment=ArlemiPostmanApiEnvironment.DEFAULT,
)

client.burn_hotel_experiences_eligibility.check_eligibility(
    hotel_code="hotelCode",
    pmid="pmid",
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

**hotel_code:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**pmid:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**currency:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**xp_type:** `typing.Optional[str]` 
    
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

## HotelExperiencesConversionRate
<details><summary><code>client.hotel_experiences_conversion_rate.<a href="src/arlemi_postman/hotel_experiences_conversion_rate/client.py">burn_rates_hotel_xp_using_get</a>(...) -> BurnPointsRatio</code></summary>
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
    token="<token>",
    apikey="<apikey>",
    environment=ArlemiPostmanApiEnvironment.DEFAULT,
)

client.hotel_experiences_conversion_rate.burn_rates_hotel_xp_using_get(
    hotel_code="NOV",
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

**hotel_code:** `str` — The hotel code
    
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

## HotelExperiencesBurnPoints
<details><summary><code>client.hotel_experiences_burn_points.<a href="src/arlemi_postman/hotel_experiences_burn_points/client.py">hotel_xp_burn</a>(...) -> HotelXpBurnPointResponse</code></summary>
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
    token="<token>",
    apikey="<apikey>",
    environment=ArlemiPostmanApiEnvironment.DEFAULT,
)

client.hotel_experiences_burn_points.hotel_xp_burn()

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

**transaction_information:** `typing.Optional[TransactionInformation]` 
    
</dd>
</dl>

<dl>
<dd>

**tracking_information:** `typing.Optional[TrackingInformation]` 
    
</dd>
</dl>

<dl>
<dd>

**hotel_xp_information:** `typing.Optional[HotelXpInformation]` 
    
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

<details><summary><code>client.hotel_experiences_burn_points.<a href="src/arlemi_postman/hotel_experiences_burn_points/client.py">update_hotel_xp_burn_debit_date</a>(...) -> UpdateDebitDateResponse</code></summary>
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
    token="<token>",
    apikey="<apikey>",
    environment=ArlemiPostmanApiEnvironment.DEFAULT,
)

client.hotel_experiences_burn_points.update_hotel_xp_burn_debit_date(
    transaction_id="TR_BURN_APIGEE_20260722_100000",
    traceid="GUID",
    new_xp_debit_date="newXpDebitDate",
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

**transaction_id:** `str` — Id of the Hotel Experiences burn transaction to update
    
</dd>
</dl>

<dl>
<dd>

**origin:** `typing.Literal` — use a recognizable name - for debugging purposes
    
</dd>
</dl>

<dl>
<dd>

**traceid:** `str` — use a recognizable, unique id from your own system - for debugging purposes
    
</dd>
</dl>

<dl>
<dd>

**request:** `UpdateDebitDateRequest` 
    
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

## PartnerExperiencesBurnEligibility
<details><summary><code>client.partner_experiences_burn_eligibility.<a href="src/arlemi_postman/partner_experiences_burn_eligibility/client.py">check_eligibility_partner_xp_using_get</a>(...) -> BurnEligibleResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve a Partner Experiences Burn eligibility to redeem Accor Loyalty Points in a payment service. You are calling with a Bearer Token (OIDC JWT with PMID claim) and an Apigee API key.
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
    apikey="<apikey>",
    environment=ArlemiPostmanApiEnvironment.DEFAULT,
)

client.partner_experiences_burn_eligibility.check_eligibility_partner_xp_using_get(
    pmid="0883662A",
    currency="EUR",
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

**pmid:** `str` — The ALL Loyalty Personal Member ID
    
</dd>
</dl>

<dl>
<dd>

**origin:** `typing.Literal` — use a recognizable name - for debugging purposes
    
</dd>
</dl>

<dl>
<dd>

**traceid:** `str` — use a recognizable, unique id from your own system - for debugging purposes
    
</dd>
</dl>

<dl>
<dd>

**currency:** `typing.Optional[str]` — The currency code
    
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

## PartnerExperiencesConversionRate
<details><summary><code>client.partner_experiences_conversion_rate.<a href="src/arlemi_postman/partner_experiences_conversion_rate/client.py">burn_rates_partner_xp_using_get</a>() -> BurnPointsRatio</code></summary>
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
    token="<token>",
    apikey="<apikey>",
    environment=ArlemiPostmanApiEnvironment.DEFAULT,
)

client.partner_experiences_conversion_rate.burn_rates_partner_xp_using_get()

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

## PartnerExperiencesBurnPoints
<details><summary><code>client.partner_experiences_burn_points.<a href="src/arlemi_postman/partner_experiences_burn_points/client.py">partnerxp_burn_using_post</a>(...) -> PartnerXpBurnPointResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from arlemi_postman import ArlemiPostmanApi, TransactionInformation, TrackingInformation, PartnerXpInformation
from arlemi_postman.environment import ArlemiPostmanApiEnvironment

client = ArlemiPostmanApi(
    token="<token>",
    apikey="<apikey>",
    environment=ArlemiPostmanApiEnvironment.DEFAULT,
)

client.partner_experiences_burn_points.partnerxp_burn_using_post(
    traceid="GUID",
    idempotencykey="request_unique_ID",
    transaction_information=TransactionInformation(
        pmid="1234567A",
        transaction_id="6546546546",
        transaction_type="FNB",
        transaction_amount_of_points=4000,
        transaction_amount_in_euros=80,
        transaction_amount_in_currency=69.2,
        currency_id="GBP",
    ),
    tracking_information=TrackingInformation(
        channel="RESTAURANT",
        origin="PAT",
    ),
    partner_xp_information=PartnerXpInformation(
        xp_debit_date="xpDebitDate",
        xp_type="NO LIMITLESS - THIRD PARTY",
        xp_country_code="BR",
        xp_mechanism="AUCTION,PRIZE DRAWS,REDEMPTION",
    ),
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

**traceid:** `str` — use a recognizable, unique id from your own system - for debugging purposes
    
</dd>
</dl>

<dl>
<dd>

**idempotencykey:** `str` — Request unique ID / Unique UUID key for each request.
    
</dd>
</dl>

<dl>
<dd>

**transaction_information:** `TransactionInformation` 
    
</dd>
</dl>

<dl>
<dd>

**tracking_information:** `TrackingInformation` 
    
</dd>
</dl>

<dl>
<dd>

**partner_xp_information:** `PartnerXpInformation` 
    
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

<details><summary><code>client.partner_experiences_burn_points.<a href="src/arlemi_postman/partner_experiences_burn_points/client.py">update_partner_xp_burn_debit_date</a>(...) -> UpdateDebitDateResponse</code></summary>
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
    token="<token>",
    apikey="<apikey>",
    environment=ArlemiPostmanApiEnvironment.DEFAULT,
)

client.partner_experiences_burn_points.update_partner_xp_burn_debit_date(
    transaction_id="TR_BURN_APIGEE_20260722_100000",
    traceid="GUID",
    new_xp_debit_date="newXpDebitDate",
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

**transaction_id:** `str` — Id of the Partner Experiences burn transaction to update
    
</dd>
</dl>

<dl>
<dd>

**origin:** `typing.Literal` — use a recognizable name - for debugging purposes
    
</dd>
</dl>

<dl>
<dd>

**traceid:** `str` — use a recognizable, unique id from your own system - for debugging purposes
    
</dd>
</dl>

<dl>
<dd>

**request:** `UpdateDebitDateRequest` 
    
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

## HotelExperiencesReleasePoints
<details><summary><code>client.hotel_experiences_release_points.<a href="src/arlemi_postman/hotel_experiences_release_points/client.py">hotelxp_releasepoints_using_post</a>(...) -> ReleasePointResponse</code></summary>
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
    token="<token>",
    apikey="<apikey>",
    environment=ArlemiPostmanApiEnvironment.DEFAULT,
)

client.hotel_experiences_release_points.hotelxp_releasepoints_using_post(
    traceid="GUID",
    idempotencykey="request_unique_ID",
    pmid="0883662A (mandatory)",
    transaction_id="transactionId",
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

**traceid:** `str` — use a recognizable, unique id from your own system - for debugging purposes
    
</dd>
</dl>

<dl>
<dd>

**idempotencykey:** `str` — Request unique ID / Unique UUID key for each request.
    
</dd>
</dl>

<dl>
<dd>

**request:** `ReleasePointRequest` 
    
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

## PartnerExperiencesReleasePoints
<details><summary><code>client.partner_experiences_release_points.<a href="src/arlemi_postman/partner_experiences_release_points/client.py">partnerx_releasepoints_using_post</a>(...) -> ReleasePointResponse</code></summary>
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
    token="<token>",
    apikey="<apikey>",
    environment=ArlemiPostmanApiEnvironment.DEFAULT,
)

client.partner_experiences_release_points.partnerx_releasepoints_using_post(
    traceid="GUID",
    idempotencykey="request_unique_ID",
    pmid="0883662A (mandatory)",
    transaction_id="transactionId",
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

**traceid:** `str` — use a recognizable, unique id from your own system - for debugging purposes
    
</dd>
</dl>

<dl>
<dd>

**idempotencykey:** `str` — Request unique ID / Unique UUID key for each request.
    
</dd>
</dl>

<dl>
<dd>

**request:** `ReleasePointRequest` 
    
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

