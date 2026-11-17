# Reference
## HotelInventory
<details><summary><code>client.hotel_inventory.<a href="src/arlemi_postman/hotel_inventory/client.py">get_hotels_inventory</a>(...) -> HotelInventoryList</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Find hotels inventory by status or last update date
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

client.hotel_inventory.get_hotels_inventory()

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

**last_update:** `typing.Optional[str]` — The date after which we want to list all the hotels whose status has been updated, the only accepted format is yyyy-MM-dd (example: 2021-05-17)
    
</dd>
</dl>

<dl>
<dd>

**status:** `typing.Optional[str]` — The hotel status, available values : closed, deleted, pre_opening and open
    
</dd>
</dl>

<dl>
<dd>

**crs:** `typing.Optional[str]` — The hotel crs, available values : TARS and ACRS
    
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

