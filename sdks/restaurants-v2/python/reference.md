# Reference
## Restaurants
<details><summary><code>client.restaurants.<a href="src/arlemi_postman/restaurants/client.py">get_all_restaurants</a>(...) -> typing.List[RestaurantBaseInformation]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns all the restaurants in the referential, only basic information is provided for each restaurant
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

client.restaurants.get_all_restaurants(
    fields="*",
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

**fields:** `typing.Optional[str]` — Allows to limit the size of response according to your needs by specifying the fields you want in your response. For more info on the syntax to use visit https://github.com/bohnman/squiggly#general-usage
    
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

<details><summary><code>client.restaurants.<a href="src/arlemi_postman/restaurants/client.py">get_restaurant_by_id</a>(...) -> Restaurant</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Given its id, returns a single restaurant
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

client.restaurants.get_restaurant_by_id(
    id="3434_R001",
    languages=[
        "en"
    ],
    fields="*",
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

**id:** `str` — ID of restaurant to return (case insensitive)
    
</dd>
</dl>

<dl>
<dd>

**languages:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — List of languages (using Accor languages codes) in which to return label information, if not specified all languages are returned
    
</dd>
</dl>

<dl>
<dd>

**fields:** `typing.Optional[str]` — Allows to limit the size of response according to your needs by specifying the fields you want in your response. For more info on the syntax to use visit https://github.com/bohnman/squiggly#general-usage
    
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

<details><summary><code>client.restaurants.<a href="src/arlemi_postman/restaurants/client.py">search_restaurants_by_geo_criteria</a>(...) -> RestaurantGeoSearchResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns all the restaurants in a given geographical area
# Inputs
## Definition of the geographical area to search
For the moment you can describe your search area
* as a rectangle through the use of box query parameter
* as a circle through the use of circle query parameter
* as a natural language query through the use of "query" query parameter
### Definition of a rectangle search area
You may use two points (either the top-right / bottom-left or the top-left / bottom-right in the order you choose) to define your rectangular search area. Those two points are defined through the use of "box" query parameter using the following format : "lat1,lng1|lat2,lng2" where :
* lat1,lng1 are the latitude and longitude of a first geographical point
* lat2,lng2 are the latitude and lognitude of a second geographical point

Example : "/_search/restaurants?box=45.15487,-150.45778|45.4878,-150.7845547" is a rectangle defined by
* first point : latitude=45.15487 / longitude=-150.45778
* second point : latitude=45.4878 / longitude=-150.7845547
### Definition of a circle search area
You may use one point as the center of your circle and a radius given in meters. Those two information are defined through the use of "circle" query parameter using the following format : "lat,lng|radius" where
* lat,lng are the latitude and longitude of the center of the circle
* radius is the radius (in meters) of the circle

Example : "/_search/restaurants?circle=45.15487,-150.45778|2000"
* Center point has latitude=45.15487 / longitude=-150.45778
* radius is 2000 m
### Definition of a natural language query search
You may use natural language to define your search area, using the "query" query parameter
Example : "/_search/restaurants?query=Paris, France"
## Definition of other criterias
* [query parameter] displayedCentralFAndBWebsite : boolean that allows to only return restaurants that are opened on Central FnB website
## Enlargement of search area
At one point we may support the ability to apply enlargement rules on the geographical area in input, for example if no results are returned in the search area given in input we may choose to enlarge it until a given number of result is returned.

For the moment however we do not support it so you may ignore that parameter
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

client.restaurants.search_restaurants_by_geo_criteria(
    fields="*",
    box="45.15487,-150.45778|45.4878,-150.7845547",
    circle="45.15487,-150.45778|2000",
    query="Paris, France",
    enlarge="none",
    ref_point="45.321335,-150.6211674",
    displayed_central_f_and_b_website=True,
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

**fields:** `typing.Optional[str]` — Allows to limit the size of response according to your needs by specifying the fields you want in your response. For more info on the syntax to use visit https://github.com/bohnman/squiggly#general-usage
    
</dd>
</dl>

<dl>
<dd>

**box:** `typing.Optional[str]` 

A rectangle search area defined by two sets of geographical coordinate bounding a rectangle on the map

Format: lat1,lng1|lat2,lng2
    
</dd>
</dl>

<dl>
<dd>

**circle:** `typing.Optional[str]` 

A circle search area defined by a set of geographical coordinates as its center and a radius in meter

Format: lat,lng|radius
    
</dd>
</dl>

<dl>
<dd>

**query:** `typing.Optional[str]` — A natural language query
    
</dd>
</dl>

<dl>
<dd>

**enlarge:** `typing.Optional[str]` 

Enlarge mode to choose between :
* none: no enlargement of search area will be done
    
</dd>
</dl>

<dl>
<dd>

**ref_point:** `typing.Optional[str]` 

Reference point defined by geographical coordinates to use as a reference for distance to each restaurant in the results.

If not defined it will be inferred from the search area.
    
</dd>
</dl>

<dl>
<dd>

**displayed_central_f_and_b_website:** `typing.Optional[bool]` — Search criteria on whether the restaurant is displayed on Accor Central FnB Website, if set to true allows to only return restaurants that are displayed on Accor Central FnB Website
    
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

