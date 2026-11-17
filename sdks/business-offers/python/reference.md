# Reference
## Best Offers
<details><summary><code>client.best_offers.<a href="src/arlemi_postman/best_offers/client.py">get_availabilities_best_offers</a>(...) -> BestOfferResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This endpoint allows partners to retrieve the best available offers for a list of hotels, including the cheapest offers per hotel.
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
    token="<token>",
    client_id="<clientId>",
    apikey="<apikey>",
    environment=ArlemiPostmanApiEnvironment.DEFAULT,
)

client.best_offers.get_availabilities_best_offers(
    hotel_ids=[
        "D785",
        "7008",
        "F950",
        "FSRG1",
        "H8189"
    ],
    date_in=datetime.date.fromisoformat("2023-05-22"),
    length_of_stay_value=3,
    length_of_stay_unit="NIGHT",
    adults=1,
    currency="CAD",
    country_market="CA",
    disability=True,
    hide_member_rate=False,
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

**date_in:** `Date` — The check-in date in ISO-8601 format (YYYY-MM-DD).
    
</dd>
</dl>

<dl>
<dd>

**length_of_stay_value:** `int` — The duration of the stay in the hotel.
    
</dd>
</dl>

<dl>
<dd>

**length_of_stay_unit:** `GetAvailabilitiesBestOffersRequestLengthOfStayUnit` — The unit of the length of stay. Use 'NIGHT' for overnight stays and 'DAY' for day-use offers.
    
</dd>
</dl>

<dl>
<dd>

**adults:** `int` — The total number of adult guests staying.
    
</dd>
</dl>

<dl>
<dd>

**country_market:** `CountryMarket` — The country code representing the market from which the request originates, following the ISO 3166-1 alpha-2 standard (e.g., 'US' for the United States)."
    
</dd>
</dl>

<dl>
<dd>

**hotel_ids:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — List of hotel identifiers for which to retrieve offers. Multiple IDs should be separated by commas.
    
</dd>
</dl>

<dl>
<dd>

**children_ages:** `typing.Optional[typing.Union[int, typing.Sequence[int]]]` — A list of ages for child guests, represented as integers. Multiple ages should be separated by commas.
    
</dd>
</dl>

<dl>
<dd>

**concession_value:** `typing.Optional[int]` — The value of the concession or user advantage.
    
</dd>
</dl>

<dl>
<dd>

**concession_unit:** `typing.Optional[GetAvailabilitiesBestOffersRequestConcessionUnit]` — The unit of the concession or user advantage. Specifies any special concessions or user advantages to apply, such as free nights (Stay Plus) or Suite Night Upgrades (SNU)."
    
</dd>
</dl>

<dl>
<dd>

**currency:** `typing.Optional[Currency]` — The currency code in which monetary amounts should be displayed, following the ISO 4217 standard (e.g., 'USD' for US Dollars).
    
</dd>
</dl>

<dl>
<dd>

**disability:** `typing.Optional[Disability]` — A boolean flag to filter offers that are compliant with disability accessibility standards.
    
</dd>
</dl>

<dl>
<dd>

**pricing_context:** `typing.Optional[PricingContext]` — Specifies the pricing display context.
    
</dd>
</dl>

<dl>
<dd>

**type:** `typing.Optional[Type]` — The type of offer to retrieve.
    
</dd>
</dl>

<dl>
<dd>

**hide_member_rate:** `typing.Optional[HideMemberRate]` — Whether to hide member rate offers
    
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

<details><summary><code>client.best_offers.<a href="src/arlemi_postman/best_offers/client.py">post_availabilities_best_offers</a>(...) -> BestOfferResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This endpoint allows partners to retrieve the best available offers for a list of hotels, including the cheapest offers per hotel.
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
from arlemi_postman import ArlemiPostmanApi, LengthOfStay, Concession
from arlemi_postman.environment import ArlemiPostmanApiEnvironment
import datetime

client = ArlemiPostmanApi(
    token="<token>",
    client_id="<clientId>",
    apikey="<apikey>",
    environment=ArlemiPostmanApiEnvironment.DEFAULT,
)

client.best_offers.post_availabilities_best_offers(
    hotel_ids=[
        "0911",
        "0360"
    ],
    date_in=datetime.date.fromisoformat("2024-03-20"),
    length_of_stay=LengthOfStay(
        value=3,
        unit="NIGHT",
    ),
    adults=2,
    children_ages=[
        5,
        7
    ],
    currency="USD",
    country_market="US",
    concession=Concession(
        unit="STAY_PLUS",
        value=1,
    ),
    disability=False,
    type="ROOM",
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

**hotel_ids:** `HotelIds` 
    
</dd>
</dl>

<dl>
<dd>

**date_in:** `Date` 
    
</dd>
</dl>

<dl>
<dd>

**length_of_stay:** `LengthOfStay` 
    
</dd>
</dl>

<dl>
<dd>

**adults:** `int` — The total number of adult guests staying.
    
</dd>
</dl>

<dl>
<dd>

**country_market:** `CountryMarket` 
    
</dd>
</dl>

<dl>
<dd>

**children_ages:** `typing.Optional[ChildrenAges]` 
    
</dd>
</dl>

<dl>
<dd>

**currency:** `typing.Optional[Currency]` 
    
</dd>
</dl>

<dl>
<dd>

**pricing_context:** `typing.Optional[PricingContext]` 
    
</dd>
</dl>

<dl>
<dd>

**concession:** `typing.Optional[Concession]` 
    
</dd>
</dl>

<dl>
<dd>

**disability:** `typing.Optional[Disability]` 
    
</dd>
</dl>

<dl>
<dd>

**type:** `typing.Optional[Type]` 
    
</dd>
</dl>

<dl>
<dd>

**hide_member_rate:** `typing.Optional[HideMemberRate]` 
    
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

<details><summary><code>client.best_offers.<a href="src/arlemi_postman/best_offers/client.py">get_hotel_calendar_best_offers</a>(...) -> CalendarBestOffersResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This endpoint provides the best and cheapest daily offers with availability for a specified period to populate a pricing calendar.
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
    token="<token>",
    client_id="<clientId>",
    apikey="<apikey>",
    environment=ArlemiPostmanApiEnvironment.DEFAULT,
)

client.best_offers.get_hotel_calendar_best_offers(
    hotel_id="D785",
    from_=datetime.date.fromisoformat("2023-05-22"),
    to=datetime.date.fromisoformat("2023-05-22"),
    length_of_stay_value=3,
    length_of_stay_unit="NIGHT",
    adults=1,
    currency="CAD",
    country_market="CA",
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

**hotel_id:** `str` — Unique identifier representing a specific hotel.
    
</dd>
</dl>

<dl>
<dd>

**from:** `Date` — The earliest check-in date in ISO-8601 format (YYYY-MM-DD).
    
</dd>
</dl>

<dl>
<dd>

**to:** `Date` — The latest check-in date in ISO-8601 format (YYYY-MM-DD).
    
</dd>
</dl>

<dl>
<dd>

**length_of_stay_value:** `int` — The duration of the stay in the hotel.
    
</dd>
</dl>

<dl>
<dd>

**length_of_stay_unit:** `GetHotelCalendarBestOffersRequestLengthOfStayUnit` — The unit of the length of stay. Use 'NIGHT' for overnight stays and 'DAY' for day-use offers.
    
</dd>
</dl>

<dl>
<dd>

**adults:** `int` — The total number of adult guests staying.
    
</dd>
</dl>

<dl>
<dd>

**country_market:** `CountryMarket` — The country code representing the market from which the request originates, following the ISO 3166-1 alpha-2 standard (e.g., 'US' for the United States)."
    
</dd>
</dl>

<dl>
<dd>

**children_ages:** `typing.Optional[typing.Union[int, typing.Sequence[int]]]` — A list of ages for child guests, represented as integers. Multiple ages should be separated by commas.
    
</dd>
</dl>

<dl>
<dd>

**concession_value:** `typing.Optional[int]` — The value of the concession or user advantage.
    
</dd>
</dl>

<dl>
<dd>

**concession_unit:** `typing.Optional[GetHotelCalendarBestOffersRequestConcessionUnit]` — The unit of the concession or user advantage. Specifies any special concessions or user advantages to apply, such as free nights (Stay Plus) or Suite Night Upgrades (SNU)."
    
</dd>
</dl>

<dl>
<dd>

**currency:** `typing.Optional[Currency]` — The currency code in which monetary amounts should be displayed, following the ISO 4217 standard (e.g., 'USD' for US Dollars).
    
</dd>
</dl>

<dl>
<dd>

**pricing_context:** `typing.Optional[PricingContext]` — Specifies the pricing display context.
    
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

## Offers
<details><summary><code>client.offers.<a href="src/arlemi_postman/offers/client.py">get_hotel_availabilities_offers</a>(...) -> OffersResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This endpoint allows partners to retrieve the best available offers for a specific hotel, including the cheapest offer per product.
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
from arlemi_postman import ArlemiPostmanApi, LengthOfStay, Concession, Selection
from arlemi_postman.environment import ArlemiPostmanApiEnvironment
import datetime

client = ArlemiPostmanApi(
    token="<token>",
    client_id="<clientId>",
    apikey="<apikey>",
    environment=ArlemiPostmanApiEnvironment.DEFAULT,
)

client.offers.get_hotel_availabilities_offers(
    hotel_id="D785",
    date_in=datetime.date.fromisoformat("2023-12-01"),
    length_of_stay=LengthOfStay(
        value=3,
        unit="NIGHT",
    ),
    adults=2,
    children_ages=[
        5,
        7
    ],
    concession=Concession(
        unit="STAY_PLUS",
        value=1,
    ),
    currency="USD",
    country_market="US",
    type="ROOM",
    selection_step=1,
    include_average_amount=False,
    selection=[
        Selection(
            offer_id="Ykrcky5MhjZo0GPo5V",
            product_code="QED",
            children_ages=[
                5,
                7
            ],
            adults=2,
        )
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

**hotel_id:** `str` — Unique identifier representing a specific hotel.
    
</dd>
</dl>

<dl>
<dd>

**date_in:** `Date` 
    
</dd>
</dl>

<dl>
<dd>

**length_of_stay:** `LengthOfStay` 
    
</dd>
</dl>

<dl>
<dd>

**adults:** `int` — The total number of adult guests staying.
    
</dd>
</dl>

<dl>
<dd>

**country_market:** `CountryMarket` 
    
</dd>
</dl>

<dl>
<dd>

**children_ages:** `typing.Optional[ChildrenAges]` 
    
</dd>
</dl>

<dl>
<dd>

**concession:** `typing.Optional[Concession]` 
    
</dd>
</dl>

<dl>
<dd>

**currency:** `typing.Optional[Currency]` 
    
</dd>
</dl>

<dl>
<dd>

**pricing_context:** `typing.Optional[PricingContext]` 
    
</dd>
</dl>

<dl>
<dd>

**type:** `typing.Optional[Type]` 
    
</dd>
</dl>

<dl>
<dd>

**selection_step:** `typing.Optional[SelectionStep]` 
    
</dd>
</dl>

<dl>
<dd>

**product_codes:** `typing.Optional[ProductCodes]` 
    
</dd>
</dl>

<dl>
<dd>

**include_average_amount:** `typing.Optional[IncludeAverageAmount]` 
    
</dd>
</dl>

<dl>
<dd>

**selection:** `typing.Optional[typing.List[Selection]]` — The user's selected offers or products. Should be an array of selection objects including details such as offerId, productCode, number of adults, and children's ages.
    
</dd>
</dl>

<dl>
<dd>

**filter:** `typing.Optional[typing.List[Filter]]` — A list of filters used to include only those offers that match the specified access criteria.
    
</dd>
</dl>

<dl>
<dd>

**cancellation_policies:** `typing.Optional[typing.List[CancellationPolicyFilter]]` — A list of filters used to include only those offers that match the specified cancellation policies.
    
</dd>
</dl>

<dl>
<dd>

**meal_plans:** `typing.Optional[typing.List[MealPlanFilter]]` — A list of filters used to include only those offers that match the specified meal plans.
    
</dd>
</dl>

<dl>
<dd>

**group_by:** `typing.Optional[GroupByCriteria]` 
    
</dd>
</dl>

<dl>
<dd>

**sort:** `typing.Optional[Sort]` 
    
</dd>
</dl>

<dl>
<dd>

**hide_member_rate:** `typing.Optional[HideMemberRate]` 
    
</dd>
</dl>

<dl>
<dd>

**total_room_in_basket:** `typing.Optional[TotalRoomInBasket]` 
    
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

## Pricing Conditions
<details><summary><code>client.pricing_conditions.<a href="src/arlemi_postman/pricing_conditions/client.py">get_pricing_conditions</a>(...) -> PricingConditionsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This endpoint allows partners to retrieve pricing conditions for a specific offer.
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
    client_id="<clientId>",
    apikey="<apikey>",
    environment=ArlemiPostmanApiEnvironment.DEFAULT,
)

client.pricing_conditions.get_pricing_conditions(
    offer_id="Ykrcky5MhjZo0GPo5V",
    country_market="CA",
    currency="CAD",
    include_average_amount=False,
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

**offer_id:** `OfferId` — Unique identifier representing a specific offer.
    
</dd>
</dl>

<dl>
<dd>

**country_market:** `CountryMarket` — The country code representing the market from which the request originates, following the ISO 3166-1 alpha-2 standard (e.g., 'US' for the United States)."
    
</dd>
</dl>

<dl>
<dd>

**currency:** `typing.Optional[Currency]` — The currency code in which monetary amounts should be displayed, following the ISO 4217 standard (e.g., 'USD' for US Dollars).
    
</dd>
</dl>

<dl>
<dd>

**pricing_context:** `typing.Optional[PricingContext]` — Specifies the pricing display context.
    
</dd>
</dl>

<dl>
<dd>

**include_average_amount:** `typing.Optional[IncludeAverageAmount]` — Display the average price per night. When true, average node is included.
    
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

<details><summary><code>client.pricing_conditions.<a href="src/arlemi_postman/pricing_conditions/client.py">get_pricing_conditions_by_offer_id</a>(...) -> PricingConditionsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This endpoint allows partners to retrieve pricing conditions for a specific offer.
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
    client_id="<clientId>",
    apikey="<apikey>",
    environment=ArlemiPostmanApiEnvironment.DEFAULT,
)

client.pricing_conditions.get_pricing_conditions_by_offer_id(
    offer_id="Ykrcky5MhjZo0GPo5V",
    country_market="CA",
    currency="CAD",
    include_average_amount=False,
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

**offer_id:** `OfferId` — Unique identifier representing a specific offer.
    
</dd>
</dl>

<dl>
<dd>

**country_market:** `CountryMarket` — The country code representing the market from which the request originates, following the ISO 3166-1 alpha-2 standard (e.g., 'US' for the United States)."
    
</dd>
</dl>

<dl>
<dd>

**currency:** `typing.Optional[Currency]` — The currency code in which monetary amounts should be displayed, following the ISO 4217 standard (e.g., 'USD' for US Dollars).
    
</dd>
</dl>

<dl>
<dd>

**pricing_context:** `typing.Optional[PricingContext]` — Specifies the pricing display context.
    
</dd>
</dl>

<dl>
<dd>

**include_average_amount:** `typing.Optional[IncludeAverageAmount]` — Display the average price per night. When true, average node is included.
    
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

## Options
<details><summary><code>client.options.<a href="src/arlemi_postman/options/client.py">get_availabilities_offers_options</a>(...) -> Options</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This endpoint allows partners to retrieve available options and upsells for a list of offers, including the best available options for each offer.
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
    client_id="<clientId>",
    apikey="<apikey>",
    environment=ArlemiPostmanApiEnvironment.DEFAULT,
)

client.options.get_availabilities_offers_options(
    offer_ids=[
        "Ykrcky5MhjZo0GPo5V",
        "Zercky4MhjZo0GTo2V"
    ],
    country_market="CA",
    currency="CAD",
    total_room_in_basket=2,
    include_average_amount=False,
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

**country_market:** `CountryMarket` — The country code representing the market from which the request originates, following the ISO 3166-1 alpha-2 standard (e.g., 'US' for the United States)."
    
</dd>
</dl>

<dl>
<dd>

**offer_ids:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — List of offer identifiers. Multiple IDs should be separated by commas.
    
</dd>
</dl>

<dl>
<dd>

**currency:** `typing.Optional[Currency]` — The currency code in which monetary amounts should be displayed, following the ISO 4217 standard (e.g., 'USD' for US Dollars).
    
</dd>
</dl>

<dl>
<dd>

**total_room_in_basket:** `typing.Optional[TotalRoomInBasket]` — Total number of rooms in the client's basket. Optional, integer >= 1. If absent, the value is automatically computed from the number of offerIds (for options) or defaults to 1 (for products/offers). Value 0 is forbidden.
    
</dd>
</dl>

<dl>
<dd>

**pricing_context:** `typing.Optional[PricingContext]` — Specifies the pricing display context.
    
</dd>
</dl>

<dl>
<dd>

**include_average_amount:** `typing.Optional[IncludeAverageAmount]` — Display the average price per night. When true, average node is included.
    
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

