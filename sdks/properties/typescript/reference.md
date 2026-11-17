# Reference
## Hotels
<details><summary><code>client.hotels.<a href="/src/api/resources/hotels/client/Client.ts">geographicalSearchOfHotels</a>({ ...params }) -> ArlemiPostmanApi.HotelSearchDto</code></summary>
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

```typescript
await client.hotels.geographicalSearchOfHotels({
    q: "Paris",
    amenity: "fitness,coffee_machine",
    mediaCategories: "HOTEL",
    label: "FASTCOM , WEDDING"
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

**request:** `ArlemiPostmanApi.GetCatalogV1HotelsRequest` 
    
</dd>
</dl>

<dl>
<dd>

**requestOptions:** `HotelsClient.RequestOptions` 
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.hotels.<a href="/src/api/resources/hotels/client/Client.ts">getHotelInformations</a>({ ...params }) -> ArlemiPostmanApi.HotelDto</code></summary>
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

```typescript
await client.hotels.getHotelInformations({
    id: "id",
    mediaCategories: "HOTEL"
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

**request:** `ArlemiPostmanApi.GetCatalogV1HotelsIdRequest` 
    
</dd>
</dl>

<dl>
<dd>

**requestOptions:** `HotelsClient.RequestOptions` 
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.hotels.<a href="/src/api/resources/hotels/client/Client.ts">getHotelsCodes</a>({ ...params }) -> ArlemiPostmanApi.HotelCodesSearchDto</code></summary>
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

```typescript
await client.hotels.getHotelsCodes();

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

**request:** `ArlemiPostmanApi.GetCatalogV1HotelsGeoRequest` 
    
</dd>
</dl>

<dl>
<dd>

**requestOptions:** `HotelsClient.RequestOptions` 
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

