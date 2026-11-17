# Reference
## PreAuthorization
<details><summary><code>client.pre_authorization.<a href="src/arlemi_postman/pre_authorization/client.py">both_cp_cnp</a>(...) -> InitPreAuthResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This WS allows you to initiate a Pre-Authorization (PA) transaction. CP, Card Present with POIID = CAP / CNP, Card Not Present with POIID = AUTO.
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

client.pre_authorization.both_cp_cnp()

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

**sale_to_poi_request:** `typing.Optional[PostPaymentV1InterfaceTerminalproviderPreauthorizationRequestSaleToPoiRequest]` 
    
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

## Payment
<details><summary><code>client.payment.<a href="src/arlemi_postman/payment/client.py">both_cp_cnp</a>(...) -> PaymentResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This WS is used to initiate a payment (debit), a credit (refund - unrelated to the original transaction; negative amount), a pre-authorization completion (capture). CP, Card Present with POIID = CAP / CNP, Card Not Present with POIID = AUTO.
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

client.payment.both_cp_cnp()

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

**sale_to_poi_request:** `typing.Optional[PostPaymentV1InterfaceTerminalproviderPaymentRequestSaleToPoiRequest]` 
    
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

## CompletionCapture
<details><summary><code>client.completion_capture.<a href="src/arlemi_postman/completion_capture/client.py">only_for_card_not_present</a>(...) -> PaymentResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This service can be used by the POS Partner (Merchant) to initiate a Completion/Capture via a Payment Terminal.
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

client.completion_capture.only_for_card_not_present(
    request={
        "key": "value"
    },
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

**request:** `typing.Dict[str, typing.Any]` 
    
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

## Refund
<details><summary><code>client.refund.<a href="src/arlemi_postman/refund/client.py">both_cp_cnp</a>(...) -> PaymentResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This service can be used by the POS Partner (Merchant) to Refund a Payment via a Payment Terminal.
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

client.refund.both_cp_cnp()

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

**sale_to_poi_request:** `typing.Optional[PostPaymentV1InterfaceTerminalproviderRefundRequestSaleToPoiRequest]` 
    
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

## GetToken
<details><summary><code>client.get_token.<a href="src/arlemi_postman/get_token/client.py">only_for_card_present</a>(...) -> GetTokenResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This WS allows a token to be issued when a customer enters a card number in the POS (TPE). Use case impossible in customer not present mode (APS).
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

client.get_token.only_for_card_present()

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

**sale_to_poi_request:** `typing.Optional[PostPaymentV1InterfaceTerminalproviderTokenizeRequestSaleToPoiRequest]` 
    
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

## Cancel
<details><summary><code>client.cancel.<a href="src/arlemi_postman/cancel/client.py">only_for_card_not_present</a>(...) -> CancelResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This WS allows to cancel a payment transaction or to release a pre-authorization (release).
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

client.cancel.only_for_card_not_present()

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

**sale_to_poi_request:** `typing.Optional[PostPaymentV1InterfaceTerminalproviderCancelRequestSaleToPoiRequest]` 
    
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

## GetTotalAmount
<details><summary><code>client.get_total_amount.<a href="src/arlemi_postman/get_total_amount/client.py">only_for_card_not_present</a>(...) -> GetTotalAmountResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This WS allows to recover the total amount of all transactions that have not been remotely collected for a given scheme (card type) and currency. Telecollection > transaction sending file once a day (closing by TPE by changing pax in the hotel) bank remittance screen... Scope concerned to date > France.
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

client.get_total_amount.only_for_card_not_present()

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

**sale_to_poi_request:** `typing.Optional[PostPaymentV1InterfaceTerminalproviderReconciliationRequestSaleToPoiRequest]` 
    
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

