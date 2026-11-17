# Reference
## Hotels
<details><summary><code>client.hotels.<a href="src/arlemi_postman/hotels/client.py">geographical_search_of_hotels</a>(...) -> HotelSearchDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns a list of hotels based on a :
- specific address search
- GPS coordinates search (based on a BBox or a radius)
- List of hotels (Maximum 300 hotels, comma separated list of hotel codes)

It is also possible to add filters to the search request by adding different filter criteria (by brand, rating, amenities and labels for example)
## <u>Caution</u>:
Be aware that the Enum list for Label & Amenity attributes may evolve from time to time by adding new programs or labels.

if code is generated using swagger, please take this into consideration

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

client.hotels.geographical_search_of_hotels(
    q="Paris",
    amenity="fitness,coffee_machine",
    media_categories="HOTEL",
    label="FASTCOM , WEDDING",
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

**lat_lng:** `typing.Optional[str]` — Latitude, longitude of gps coordinates ex: 40.714224,-73.961452
    
</dd>
</dl>

<dl>
<dd>

**radius:** `typing.Optional[float]` — Search radius in Km
    
</dd>
</dl>

<dl>
<dd>

**box_bottom_left:** `typing.Optional[str]` — The bottom left of the bounding box ex: 48.793930025,2.16276855
    
</dd>
</dl>

<dl>
<dd>

**box_top_right:** `typing.Optional[str]` — The bottom right of the bounding box ex: 48.923787875,2.53135125
    
</dd>
</dl>

<dl>
<dd>

**box_center:** `typing.Optional[str]` — The center of the bounding box ex: 40.714224,-73.961452
    
</dd>
</dl>

<dl>
<dd>

**enlarge:** `typing.Optional[bool]` — Enlarge by 4 the BBOX if true, this parameter is only available for the BBOX search
    
</dd>
</dl>

<dl>
<dd>

**id:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — A comma-separated list of hotel IDs ex: 8164,6357,5038
    
</dd>
</dl>

<dl>
<dd>

**q:** `typing.Optional[str]` — The search destination ex: Paris,Île-de-France
    
</dd>
</dl>

<dl>
<dd>

**range:** `typing.Optional[str]` — The number of hotels to retrieve ex : 0-299
    
</dd>
</dl>

<dl>
<dd>

**disable_enlargement:** `typing.Optional[bool]` — Set this to true to disable automatic enlargment for hotels requests
    
</dd>
</dl>

<dl>
<dd>

**brand:** `typing.Optional[str]` — filter hotel based on brands, comma separated values
    
</dd>
</dl>

<dl>
<dd>

**lodging:** `typing.Optional[str]` — filter hotel based on lodging, comma separated values
    
</dd>
</dl>

<dl>
<dd>

**rating_star:** `typing.Optional[str]` — filter hotel based on star rating, comma separated values
    
</dd>
</dl>

<dl>
<dd>

**rating_trustyou:** `typing.Optional[str]` — filter hotel based on trustYou rating, comma separated values
    
</dd>
</dl>

<dl>
<dd>

**rating_tripadvisor:** `typing.Optional[str]` — filter hotel based on tripAdvisor rating, comma separated values
    
</dd>
</dl>

<dl>
<dd>

**sort:** `typing.Optional[GetCatalogV1HotelsRequestSort]` — sort hotel based on a field
    
</dd>
</dl>

<dl>
<dd>

**amenity:** `typing.Optional[str]` — filter hotel based on amenity, comma separated values for "AND", and semi-colon separated for an "OR", you can use only one type separator at once
    
</dd>
</dl>

<dl>
<dd>

**media_categories:** `typing.Optional[str]` — Set the specific media categories to be taken account to calculate the media count, comma separated values. The values of mediaCategories are the same as the media categories used in the /medias service
    
</dd>
</dl>

<dl>
<dd>

**with_media_product_code:** `typing.Optional[bool]` — Set the specific media type to be taken account to calculate the media count. Only media that are wether linked to a product code or not
    
</dd>
</dl>

<dl>
<dd>

**label:** `typing.Optional[str]` — filter hotel based on label, comma separated values for "AND", and semi-colon separated for an "OR", you can use only one type separator at once
    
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

<details><summary><code>client.hotels.<a href="src/arlemi_postman/hotels/client.py">get_hotel_informations</a>(...) -> HotelDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve hotel informations by its id

## <u>Caution</u>:
Be aware that the Enum list for Label & Amenity attributes may evolve from time to time by adding new programs or labels.

if code is generated using swagger, please take this into consideration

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

client.hotels.get_hotel_informations(
    id="id",
    media_categories="HOTEL",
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

**id:** `str` — Hotel identifier
    
</dd>
</dl>

<dl>
<dd>

**media_categories:** `typing.Optional[str]` — Set the specific media categories to be taken account to calculate the media count, comma separated values. The values of mediaCategories are the same as the media categories used in the /medias service
    
</dd>
</dl>

<dl>
<dd>

**with_media_product_code:** `typing.Optional[bool]` — Set the specific media type to be taken account to calculate the media count. Only media that are wether linked to a product code or not
    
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

<details><summary><code>client.hotels.<a href="src/arlemi_postman/hotels/client.py">get_hotels_codes</a>(...) -> HotelCodesSearchDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Find hotels codes by query or coordinates or radius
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

client.hotels.get_hotels_codes()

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

**q:** `typing.Optional[str]` — The search destination ex: Paris,Île-de-France
    
</dd>
</dl>

<dl>
<dd>

**lat_lng:** `typing.Optional[str]` — Latitude, longitude of gps coordinates ex: 40.714224,-73.961452
    
</dd>
</dl>

<dl>
<dd>

**radius:** `typing.Optional[float]` — Search radius in Km
    
</dd>
</dl>

<dl>
<dd>

**disable_enlargement:** `typing.Optional[bool]` — Set this to true to disable automatic enlargment for geo requests
    
</dd>
</dl>

<dl>
<dd>

**brand:** `typing.Optional[str]` — comma separated brand filters, ex: IBS,IBB,IBI 
    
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

