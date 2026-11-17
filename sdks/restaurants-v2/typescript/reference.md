# Reference
## Restaurants
<details><summary><code>client.restaurants.<a href="/src/api/resources/restaurants/client/Client.ts">getAllRestaurants</a>({ ...params }) -> ArlemiPostmanApi.RestaurantBaseInformation[]</code></summary>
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

```typescript
await client.restaurants.getAllRestaurants({
    fields: "*"
});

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

**request:** `ArlemiPostmanApi.GetAllRestaurantsRequest` 
    
</dd>
</dl>

<dl>
<dd>

**requestOptions:** `RestaurantsClient.RequestOptions` 
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.restaurants.<a href="/src/api/resources/restaurants/client/Client.ts">getRestaurantById</a>({ ...params }) -> ArlemiPostmanApi.Restaurant</code></summary>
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

```typescript
await client.restaurants.getRestaurantById({
    id: "3434_R001",
    languages: ["en"],
    fields: "*"
});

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

**request:** `ArlemiPostmanApi.GetRestaurantByIdRequest` 
    
</dd>
</dl>

<dl>
<dd>

**requestOptions:** `RestaurantsClient.RequestOptions` 
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.restaurants.<a href="/src/api/resources/restaurants/client/Client.ts">searchRestaurantsByGeoCriteria</a>({ ...params }) -> ArlemiPostmanApi.RestaurantGeoSearchResponse</code></summary>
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

```typescript
await client.restaurants.searchRestaurantsByGeoCriteria({
    fields: "*",
    box: "45.15487,-150.45778|45.4878,-150.7845547",
    circle: "45.15487,-150.45778|2000",
    query: "Paris, France",
    enlarge: "none",
    refPoint: "45.321335,-150.6211674",
    displayedCentralFAndBWebsite: true
});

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

**request:** `ArlemiPostmanApi.SearchRestaurantsByGeoCriteriaRequest` 
    
</dd>
</dl>

<dl>
<dd>

**requestOptions:** `RestaurantsClient.RequestOptions` 
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

