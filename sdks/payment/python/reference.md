# Reference
## Payment
<details><summary><code>client.payment.<a href="src/arlemi_postman/payment/client.py">initialize_a_payment_session_by_transmitting_the_content_of_the_basket</a>(...) -> PostPaymentV2SessionsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This service communicates to the payment domain the content of the order. 
Depending the order content, payment may split the items into one or several sub-groups of items to process the payment session into one or several payment transactions.

The session content may be splitted into several groups of items depending 
* they are linked to different customerId 
* they are linked to different merchantCode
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
from arlemi_postman.payment import PostPaymentV2SessionsRequestItemsItem, PostPaymentV2SessionsRequestClient
import datetime

client = ArlemiPostmanApi(
    token="<token>",
    client_id="<clientId>",
    apikey="<apikey>",
    environment=ArlemiPostmanApiEnvironment.DEFAULT,
)

client.payment.initialize_a_payment_session_by_transmitting_the_content_of_the_basket(
    external_reference="ORD-230504-0014543",
    items=[
        PostPaymentV2SessionsRequestItemsItem(
            item_id="123456",
            customer_id="1060242A",
            transaction_type="PP",
            merchant_code="5802",
            amount=150.5,
            burnable_amount=120.5,
            cancellation_fee_amount=50,
            currency="EUR",
            date_in=datetime.date.fromisoformat("2024-12-30"),
            date_out=datetime.date.fromisoformat("2024-12-31"),
        )
    ],
    client=PostPaymentV2SessionsRequestClient(
        first_name="John",
        last_name="doe",
        email="john.doe@accor.com",
        address="1 Rue de Paris",
        city="Paris",
        zip_code="75001",
        state="Paris",
        country="FR",
        phone_number="0147200001",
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

**items:** `typing.List[PostPaymentV2SessionsRequestItemsItem]` — The list of the items of the basket.
    
</dd>
</dl>

<dl>
<dd>

**client:** `PostPaymentV2SessionsRequestClient` — The client billing informations. Providing these informations improve fraud detection and 3DS performance. Some of the fields below are mandatory to process a payment transaction.
    
</dd>
</dl>

<dl>
<dd>

**external_reference:** `typing.Optional[str]` — external partner reference. Can be usefull to payment for reconciliation or debug purpose.
    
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

<details><summary><code>client.payment.<a href="src/arlemi_postman/payment/client.py">retrieve_all_the_elements_necessary_to_the_checkout_page_to_initialize_a_payment_transaction_related_to_a_list_of_items</a>(...) -> PostPaymentV2TransactionsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This service retrieves informations about available payment methods according a list of items, card patterns for bin detection and surface controls and available stored card in ACCOR Wallet.

At this stage, the consumer decides the list of items for which the payment transaction is demanded. 
The item list can be a partial list of the items of the session. 
The consumer can address the items in one or several payment transactions.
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

client.payment.retrieve_all_the_elements_necessary_to_the_checkout_page_to_initialize_a_payment_transaction_related_to_a_list_of_items(
    payment_session_id="se_27a65186d2ca46b9b5a8e5",
    items=[
        "123457",
        "123459"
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

**payment_session_id:** `str` — The paymentSessionID represents the payment unique identifier linked to the global payment session.
    
</dd>
</dl>

<dl>
<dd>

**items:** `typing.List[str]` 
    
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

<details><summary><code>client.payment.<a href="src/arlemi_postman/payment/client.py">retrieve_all_the_elements_necessary_to_the_checkout_page_to_initialize_a_payment_transaction_related_to_a_current_transaction</a>(...) -> GetPaymentV2TransactionsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This service retrieves informations about available payment methods, card patterns for bin detection and surface controls and available stored card in ACCOR Wallet related to an existing transaction.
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

client.payment.retrieve_all_the_elements_necessary_to_the_checkout_page_to_initialize_a_payment_transaction_related_to_a_current_transaction(
    payment_session_id="se_27a65186d2ca46b9b5a8e5",
    payment_transaction_id="tr_27a65186d2ca46b9b5a8e5_01",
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

**payment_session_id:** `str` — The paymentSessionID represents the payment unique identifier linked to the global payment session.
    
</dd>
</dl>

<dl>
<dd>

**payment_transaction_id:** `str` — The paymentTransactionId refers to a payment transaction linked to the initial session. This id is mandatory to call any payment API. In addition to the paymentSessionId, it allows payment to reconciliate ani API call with an initial payment session. 
    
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

<details><summary><code>client.payment.<a href="src/arlemi_postman/payment/client.py">cancel_a_transaction</a>(...) -> DeletePaymentV2TransactionsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This service allows to cancel a transaction. 
Cancelation on a processing or terminated transaction is not allowed.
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

client.payment.cancel_a_transaction(
    payment_session_id="se_27a65186d2ca46b9b5a8e5",
    payment_transaction_id="tr_27a65186d2ca46b9b5a8e5_01",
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

**payment_session_id:** `str` — The paymentSessionID represents the payment unique identifier linked to the global payment session.
    
</dd>
</dl>

<dl>
<dd>

**payment_transaction_id:** `str` — The paymentTransactionId refers to a payment transaction linked to the initial session. This id is mandatory to call any payment API. In addition to the paymentSessionId, it allows payment to reconciliate ani API call with an initial payment session. 
    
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

<details><summary><code>client.payment.<a href="src/arlemi_postman/payment/client.py">tokenize_a_credit_card</a>(...) -> PostPaymentV2TokenizationResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This WS allows a font-end consumer to tokenize credit card Data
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

client.payment.tokenize_a_credit_card(
    payment_transaction_id="tr_27a65186d2ca46b9b5a8e5_01",
    card_type="VI",
    holder_name="John Doe",
    card_number="4111111111111111",
    exp_m="12",
    exp_y="25",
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

**payment_transaction_id:** `str` — The paymentTransactionId refers to a payment transaction linked to the initial session. This id is mandatory to call any payment API. In addition to the paymentSessionId, it allows payment to reconciliate ani API call with an initial payment session. 
    
</dd>
</dl>

<dl>
<dd>

**card_type:** `str` 

Credit Card Payment method code
      
Non exhaustive possible values: 
* AX: American Express
* BC: Bancontact
* CA: Mastercard
* CB: Carte Bancaire
* CU: China UnionPay
* DC: Diners Club
* DS: Discover
* EL: Elo
* JC: JCB
* MK: Maestro
* VI: Visa
    
</dd>
</dl>

<dl>
<dd>

**holder_name:** `str` — Card Holder Name
    
</dd>
</dl>

<dl>
<dd>

**card_number:** `str` — Card PAN number
    
</dd>
</dl>

<dl>
<dd>

**exp_m:** `str` — Card expiry month
    
</dd>
</dl>

<dl>
<dd>

**exp_y:** `str` — Card expiry year
    
</dd>
</dl>

<dl>
<dd>

**cvv:** `typing.Optional[str]` — Card Validation Value
    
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

<details><summary><code>client.payment.<a href="src/arlemi_postman/payment/client.py">tokenize_a_wallet_credit_card</a>(...) -> PostPaymentV2WalletTokenizationResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This WS allows a font-end consumer to tokenize credit card Data which origin is a wallet token.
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

client.payment.tokenize_a_wallet_credit_card(
    payment_transaction_id="tr_27a65186d2ca46b9b5a8e5_01",
    customer_id="1060242A",
    wallet_token="QHwM5Xn2WhLDmgzew1rS8ynTH...",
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

**payment_transaction_id:** `str` — The paymentTransactionId refers to a payment transaction linked to the initial session. This id is mandatory to call any payment API. In addition to the paymentSessionId, it allows payment to reconciliate ani API call with an initial payment session. 
    
</dd>
</dl>

<dl>
<dd>

**customer_id:** `str` — Technical Code of the customer to his Accor Customer Account.
    
</dd>
</dl>

<dl>
<dd>

**wallet_token:** `str` — This value is the ACCOR Wallet token if the client has chosen card from ACCOR WALLET.
    
</dd>
</dl>

<dl>
<dd>

**cvv:** `typing.Optional[str]` — Card Validation Value
    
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

<details><summary><code>client.payment.<a href="src/arlemi_postman/payment/client.py">try_a_payment_intent_with_or_without_payment_facilities</a>(...) -> PostPaymentV2IntentResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This WS allows a font-end consumer to try a payment intent with or without payment facilities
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

client.payment.try_a_payment_intent_with_or_without_payment_facilities(
    payment_transaction_id="tr_27a65186d2ca46b9b5a8e5_01",
    payment_method="VI",
    amount=150.55,
    success_url="failed.accor.com",
    failed_url="success.accor.com",
    remote_ip_address="10.10.255.255",
    payment_device_data_collections="ewoJImh0dHBBY2NlcHQiOiAidGV4dC9odG1sLGFwcGxpY2F0aW9uL3hodG1sK3htbCxhcHBsaWNhdGlvbi94bWw7cT0wLjksKi8qO3E9MC44IiwKCSJ1c2VyQWdlbnQiOiAiTW96aWxsYS81LjAgKFgxMTsgVTsgTGludXggaTY4NjsgZW4tVVM7IHJ2OjEuOSkgR2Vja28vMjAwODA1MjkxMiBGaXJlZm94LzMuMCIsCiAgICDigIMiYnJvd3Nlckxhbmd1YWdlIjogImVuIiwKCSJicm93c2VySmF2YUVuYWJsZWQiOiB0cnVlLAoJImJyb3dzZXJKYXZhU2NyaXB0RW5hYmxlZCI6IHRydWUsCiAgICDigIMiYnJvd3NlckNvbG9yRGVwdGgiOiAxMCwKCSJicm93c2VyU2NyZWVuSGVpZ2h0IjogMjAwMCwKCSJicm93c2VyU2NyZWVuV2lkdGgiOiAzMDAwLAoJImJyb3dzZXJUaW1lRGlmZmVyZW5jZSI6IDUKfQ==",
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

**payment_transaction_id:** `str` — The paymentTransactionId refers to a payment transaction linked to the initial session. This id is mandatory to call any payment API. In addition to the paymentSessionId, it allows payment to reconciliate ani API call with an initial payment session. 
    
</dd>
</dl>

<dl>
<dd>

**amount:** `float` 

Decimal number rounded to two digits only.

The total amount of the prepaid items (PP, FP) of the transaction, including surcharge and potential payment facilities used. 

The guaranteed items (GU, MP) must not be part of the calculation of the transaction amount.  

The expected value for the transaction amount is :
* Amount = (sum (prepaid items<amount>) - facilities amount) * (1 + surcharge)
    
</dd>
</dl>

<dl>
<dd>

**payment_method:** `typing.Optional[str]` 

Payment method code. 

This value is MANDATORY if a monetary payment transaction with a credit card or Alternative payment method is required.
      
Non exhaustive possible values: 
* AL: Alipay
* APPPAY: Apple Pay
* AX: Amex
* AX2X: American Express Parcelamento 2x
* AX3X: American Express Parcelamento 3x
* AX4X: American Express Parcelamento 4x
* AX5X: American Express Parcelamento 5x
* AX6X: American Express Parcelamento 6x
* BC: Bancontact MisterCash
* CA: Mastercard
* CA2X: Mastercard Parcelamento 2x
* CA3X: Mastercard Parcelamento 3x
* CA4X: Mastercard Parcelamento 4x
* CA5X: Mastercard Parcelamento 5x
* CA6X: Mastercard Parcelamento 6x
* CU: China UnionPay
* DC: Diners Club
* DS: Discover
* EL: Elo
* EL2X: ELO Parcelamento 2x
* EL3X: ELO Parcelamento 3x
* EL4X: ELO Parcelamento 4x
* EL5X: ELO Parcelamento 5x
* EL6X: ELO Parcelamento 6x
* GIR: Girocard
* ID: iDeal
* JC: JCB
* KL: Klarna
* KLPL: Klarna Pay Later
* KLSI: Klarna Slice It
* MK: Maestro
* PF: PostFinance Card
* POLI: POLi
* PP: Paypal
* PR: P24
* SU: Sofort Banking
* VI: Visa
* VI2X: Visa Parcelamento 2x
* VI3X: Visa Parcelamento 3x
* VI4X: Visa Parcelamento 4x
* VI5X: Visa Parcelamento 5x
* VI6X: Visa Parcelamento 6x
* WC: WeChat Pay
* WCSDK: WeChat Pay SDK- WCMP
    
</dd>
</dl>

<dl>
<dd>

**selected_network:** `typing.Optional[str]` 

Indicates if the card has to be processed with a network specific to co-branded cards.

Non exhaustive possible values: 
* CB: Carte Bancaire
    
</dd>
</dl>

<dl>
<dd>

**register_wallet:** `typing.Optional[bool]` — Indicates if the client wants to register the card into ACCOR Wallet.
    
</dd>
</dl>

<dl>
<dd>

**payment_facilities:** `typing.Optional[typing.List[PostPaymentV2IntentRequestPaymentFacilitiesItem]]` — This block is informed if the transaction is made using payment facilities
    
</dd>
</dl>

<dl>
<dd>

**wallet:** `typing.Optional[PostPaymentV2IntentRequestWallet]` — This block is informed only if the transaction is made with an ACCOR Wallet card.
    
</dd>
</dl>

<dl>
<dd>

**payment_method_details:** `typing.Optional[typing.List[PostPaymentV2IntentRequestPaymentMethodDetailsItem]]` 

List of payment-method-specific data provided as generic key/value pairs.
This structure allows consumers and middleware layers to remain agnostic of the fields required by each payment method.
    
</dd>
</dl>

<dl>
<dd>

**external_wallet_token:** `typing.Optional[str]` — This value is the external Wallet token if the client has chosen card from an external  WALLET (eg. Apple Pay, Wechat Pay).
    
</dd>
</dl>

<dl>
<dd>

**success_url:** `typing.Optional[str]` 

The returnUrl in case of successfull payment with redirection.

This value is MANDATORY if a monetary payment transaction is required on online sales channel.
    
</dd>
</dl>

<dl>
<dd>

**failed_url:** `typing.Optional[str]` 

The returnUrl in case of failed payment with redirection

This value is MANDATORY if a monetary payment transaction is required on online sales channel. 
    
</dd>
</dl>

<dl>
<dd>

**remote_ip_address:** `typing.Optional[str]` 

The device IP address of the client. 

This value is MANDATORY if a monetary payment transaction by card (only) is required on online sales channel.
    
</dd>
</dl>

<dl>
<dd>

**payment_device_data_collections:** `typing.Optional[str]` 

The device data collections encoded in Base 64.  

This value is MANDATORY if a monetary payment transaction by card (only) is required on online sales channel.

List of data in JSON format that must be sent to payment to process properly a payment transaction in the area of DSP2 or Strong Customer Authentication requirements (SCA). 
Providing as much as possible these data can enhance fraud detection and improve the frictionless payment.

List of values to be sent : 
- httpAccept (1): The accept header value of the shopper's browser.
- userAgent (1): The user agent value of the shopper's browser.
- browserLanguage (2): The name of the browser language used by the shopper. This is the navigator.language value of the shopper's browser as defined in IETF BCP 47.Examples:nl-NL,fr-FR,en-US.
- browserJavaEnabled (2): Boolean value indicating if the shopper's browser is able to execute Java.
- browserJavaScriptEnabled (2): Boolean value indicating if the shopper's browser is able to execute JavaScript. A default 'true' value is assumed if the field is not present.
- browserColorDepth (2): The color depth of the shopper's browser in bits per pixel. Use the browser's screen.colorDepth property to obtain the value. Accepted values: 1, 4, 8, 15, 16, 24, 32, or 48 bit.
- browserScreenHeight (2): the browser screen height, in the case of a WEB transaction
- browserScreenWidth (2): the browser screen width, in the case of a WEB transaction 
- browserTimeDifference (2): Time difference between UTC time and the shopper's browser local time, in minutes.

(1) required for web and Mobile
(2) required for web
    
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

<details><summary><code>client.payment.<a href="src/arlemi_postman/payment/client.py">try_a_payment_intent_without_payment_facilities</a>(...) -> PostPaymentV2IntentWithoutFacilitiesResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This WS allows a font-end consumer to try a payment intent without payment facilities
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

client.payment.try_a_payment_intent_without_payment_facilities(
    payment_transaction_id="tr_27a65186d2ca46b9b5a8e5_01",
    payment_method="VI",
    amount=150.55,
    success_url="failed.accor.com",
    failed_url="success.accor.com",
    remote_ip_address="10.10.255.255",
    payment_device_data_collections="ewoJImh0dHBBY2NlcHQiOiAidGV4dC9odG1sLGFwcGxpY2F0aW9uL3hodG1sK3htbCxhcHBsaWNhdGlvbi94bWw7cT0wLjksKi8qO3E9MC44IiwKCSJ1c2VyQWdlbnQiOiAiTW96aWxsYS81LjAgKFgxMTsgVTsgTGludXggaTY4NjsgZW4tVVM7IHJ2OjEuOSkgR2Vja28vMjAwODA1MjkxMiBGaXJlZm94LzMuMCIsCiAgICDigIMiYnJvd3Nlckxhbmd1YWdlIjogImVuIiwKCSJicm93c2VySmF2YUVuYWJsZWQiOiB0cnVlLAoJImJyb3dzZXJKYXZhU2NyaXB0RW5hYmxlZCI6IHRydWUsCiAgICDigIMiYnJvd3NlckNvbG9yRGVwdGgiOiAxMCwKCSJicm93c2VyU2NyZWVuSGVpZ2h0IjogMjAwMCwKCSJicm93c2VyU2NyZWVuV2lkdGgiOiAzMDAwLAoJImJyb3dzZXJUaW1lRGlmZmVyZW5jZSI6IDUKfQ==",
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

**payment_transaction_id:** `str` — The paymentTransactionId refers to a payment transaction linked to the initial session. This id is mandatory to call any payment API. In addition to the paymentSessionId, it allows payment to reconciliate ani API call with an initial payment session. 
    
</dd>
</dl>

<dl>
<dd>

**payment_method:** `str` 

Payment method code.
      
Non exhaustive possible values: 
* AL: Alipay
* APPPAY: Apple Pay
* AX: Amex
* AX2X: American Express Parcelamento 2x
* AX3X: American Express Parcelamento 3x
* AX4X: American Express Parcelamento 4x
* AX5X: American Express Parcelamento 5x
* AX6X: American Express Parcelamento 6x
* BC: Bancontact MisterCash
* CA: Mastercard
* CA2X: Mastercard Parcelamento 2x
* CA3X: Mastercard Parcelamento 3x
* CA4X: Mastercard Parcelamento 4x
* CA5X: Mastercard Parcelamento 5x
* CA6X: Mastercard Parcelamento 6x
* CU: China UnionPay
* DC: Diners Club
* DS: Discover
* EL: Elo
* EL2X: ELO Parcelamento 2x
* EL3X: ELO Parcelamento 3x
* EL4X: ELO Parcelamento 4x
* EL5X: ELO Parcelamento 5x
* EL6X: ELO Parcelamento 6x
* GIR: Girocard
* ID: iDeal
* JC: JCB
* KL: Klarna
* KLPL: Klarna Pay Later
* KLSI: Klarna Slice It
* MK: Maestro
* PF: PostFinance Card
* POLI: POLi
* PP: Paypal
* PR: P24
* SU: Sofort Banking
* VI: Visa
* VI2X: Visa Parcelamento 2x
* VI3X: Visa Parcelamento 3x
* VI4X: Visa Parcelamento 4x
* VI5X: Visa Parcelamento 5x
* VI6X: Visa Parcelamento 6x
* WC: WeChat Pay
* WCSDK: WeChat Pay SDK- WCMP
    
</dd>
</dl>

<dl>
<dd>

**amount:** `float` 

Decimal number rounded to two digits only.

The total amount of the prepaid items (PP, FP) of the transaction, including surcharge and potential payment facilities used. 
The guaranteed items (GU, MP) must not be part of the calculation of the transaction amount.  

The expected value for the transaction amount is :
* Amount = (sum (prepaid items<amount>) - facilities amount) * (1 + surcharge)
    
</dd>
</dl>

<dl>
<dd>

**success_url:** `str` — The returnUrl in case of successfull payment with redirection.
    
</dd>
</dl>

<dl>
<dd>

**failed_url:** `str` — The returnUrl in case of failed payment with redirection
    
</dd>
</dl>

<dl>
<dd>

**selected_network:** `typing.Optional[str]` 

Indicates if the card has to be processed with a network specific to co-branded cards.

Non exhaustive possible values: 
* CB: Carte Bancaire
    
</dd>
</dl>

<dl>
<dd>

**register_wallet:** `typing.Optional[bool]` — Indicates if the client wants to register the card into ACCOR Wallet.
    
</dd>
</dl>

<dl>
<dd>

**wallet:** `typing.Optional[PostPaymentV2IntentWithoutFacilitiesRequestWallet]` — This block is informed only if the transaction is made with an ACCOR Wallet card.
    
</dd>
</dl>

<dl>
<dd>

**payment_method_details:** `typing.Optional[typing.List[PostPaymentV2IntentWithoutFacilitiesRequestPaymentMethodDetailsItem]]` 

List of payment-method-specific data provided as generic key/value pairs.
This structure allows consumers and middleware layers to remain agnostic of the fields required by each payment method.
    
</dd>
</dl>

<dl>
<dd>

**external_wallet_token:** `typing.Optional[str]` — This value is the external Wallet token if the client has chosen card from an external  WALLET (eg. Apple Pay, Wechat Pay).
    
</dd>
</dl>

<dl>
<dd>

**remote_ip_address:** `typing.Optional[str]` 

The device IP address of the client. 

This value is MANDATORY if a monetary payment transaction by card (only) is required on online sales channel.
    
</dd>
</dl>

<dl>
<dd>

**payment_device_data_collections:** `typing.Optional[str]` 

The device data collections encoded in Base 64.  

This value is MANDATORY if a monetary payment transaction by card (only) is required on online sales channel.

List of data in JSON format that must be sent to payment to process properly a payment transaction in the area of DSP2 or Strong Customer Authentication requirements (SCA). 
Providing as much as possible these data can enhance fraud detection and improve the frictionless payment.

List of values to be sent : 
- httpAccept (1): The accept header value of the shopper's browser.
- userAgent (1): The user agent value of the shopper's browser.
- browserLanguage (2): The name of the browser language used by the shopper. This is the navigator.language value of the shopper's browser as defined in IETF BCP 47.Examples:nl-NL,fr-FR,en-US.
- browserJavaEnabled (2): Boolean value indicating if the shopper's browser is able to execute Java.
- browserJavaScriptEnabled (2): Boolean value indicating if the shopper's browser is able to execute JavaScript. A default 'true' value is assumed if the field is not present.
- browserColorDepth (2): The color depth of the shopper's browser in bits per pixel. Use the browser's screen.colorDepth property to obtain the value. Accepted values: 1, 4, 8, 15, 16, 24, 32, or 48 bit.
- browserScreenHeight (2): the browser screen height, in the case of a WEB transaction
- browserScreenWidth (2): the browser screen width, in the case of a WEB transaction 
- browserTimeDifference (2): Time difference between UTC time and the shopper's browser local time, in minutes.

(1) required for web and Mobile
(2) required for web
    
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

<details><summary><code>client.payment.<a href="src/arlemi_postman/payment/client.py">retrieve_a_payment_transaction_status</a>(...) -> GetPaymentV2StatusResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This WS allows a consumer to get information about the order and the final status of the transaction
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

client.payment.retrieve_a_payment_transaction_status(
    payment_transaction_id="tr_27a65186d2ca46b9b5a8e5_01",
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

**payment_transaction_id:** `str` — The paymentTransactionId refers to a payment transaction linked to the initial session. This id is mandatory to call any payment API. In addition to the paymentSessionId, it allows payment to reconciliate ani API call with an initial payment session. 
    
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

<details><summary><code>client.payment.<a href="src/arlemi_postman/payment/client.py">retrieve_the_list_of_available_payment_methods_for_a_merchant</a>(...) -> GetPaymentV2MerchantsPaymentMeansResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This service retrieves the list of available payment methods configured for a merchant and a desired transaction type list (tarification).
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

client.payment.retrieve_the_list_of_available_payment_methods_for_a_merchant(
    merchant_code="5801",
    transaction_type_list="PP,GU",
    customer_billing_country="FR",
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

**merchant_code:** `str` — merchants id related to the current transaction. 
    
</dd>
</dl>

<dl>
<dd>

**transaction_type_list:** `str` 

List of transaction type(s) related to the current transaction. Indicates what type of transaction(s) is/are required for the current transaction. 
      
Possible values: 
* PP: Mandatory Deposit. An online Prepayment is required for the item. 
* GU: Mandatory Guarantee. The item is guaranteed with a credit card. The credit card is not charged.  
* MP: Manual Prepayment. The item is guaranteed with a credit card. The credit card is charged manually by the merchant after the end of the payment session.
* FP: Future dated prepayment. While the client will put a credit card as a guarantee, the amount will be whithdrown automatically at a future date.
example: PP
    
</dd>
</dl>

<dl>
<dd>

**customer_billing_country:** `typing.Optional[str]` — Customer Billing country. This value, if provided will impact the list of available payment methods depending the customer billing country.
    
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

<details><summary><code>client.payment.<a href="src/arlemi_postman/payment/client.py">refund_a_transaction</a>(...) -> PostPaymentV2RefundResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This service refunds a transaction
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

client.payment.refund_a_transaction(
    payment_transaction_id="tr_27a65186d2ca46b9b5a8e5_01",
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

**payment_transaction_id:** `str` — The paymentTransactionId refers to a payment transaction linked to the initial session. This id is mandatory to call any payment API. In addition to the paymentSessionId, it allows payment to reconciliate ani API call with an initial payment session. 
    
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

<details><summary><code>client.payment.<a href="src/arlemi_postman/payment/client.py">process_a_mit_transaction_for_no_show_or_extra_purpose</a>(...) -> PostPaymentV2NoShowExtraResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This service allows to process a MIT transaction for No-Show or Extra purpose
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

client.payment.process_a_mit_transaction_for_no_show_or_extra_purpose(
    payment_transaction_id="tr_27a65186d2ca46b9b5a8e5_01",
    operation_type="NS",
    amount=100,
    currency="EUR",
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

**payment_transaction_id:** `str` — The paymentTransactionId refers to a payment transaction linked to the initial session. This id is mandatory to call any payment API. In addition to the paymentSessionId, it allows payment to reconciliate ani API call with an initial payment session. 
    
</dd>
</dl>

<dl>
<dd>

**operation_type:** `str` 

MIT Operation Type

Possible values : 
* NS : No-Show Operation
* EX : Extra Payment Operation
    
</dd>
</dl>

<dl>
<dd>

**amount:** `float` — Decimal number rounded to two digits only. MIT Operation amount.
    
</dd>
</dl>

<dl>
<dd>

**currency:** `str` — The currency of the item. Accepted values according to ISO 4217 norm
    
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

<details><summary><code>client.payment.<a href="src/arlemi_postman/payment/client.py">returns_the_list_of_operations_associated_with_a_transaction</a>(...) -> GetPaymentV2OperationsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This service allows to return the list of operations associated with a transaction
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

client.payment.returns_the_list_of_operations_associated_with_a_transaction(
    payment_transaction_id="tr_27a65186d2ca46b9b5a8e5_01",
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

**payment_transaction_id:** `str` — The paymentTransactionId refers to a payment transaction linked to the initial session. This id is mandatory to call any payment API. In addition to the paymentSessionId, it allows payment to reconciliate ani API call with an initial payment session. 
    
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

<details><summary><code>client.payment.<a href="src/arlemi_postman/payment/client.py">retrieve_all_credit_card_patterns_for_surface_controls</a>() -> GetPaymentV2ReferentialCards</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This WS allows a consumer to get all the cards payment methods patterns available on ACCOR Payment. It is used by front-end for surface controls and display purpose. 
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

client.payment.retrieve_all_credit_card_patterns_for_surface_controls()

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

<details><summary><code>client.payment.<a href="src/arlemi_postman/payment/client.py">tokenize_a_credit_card_into_accor_vault</a>(...) -> PostPaymentV2CardsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This service allows to tokenize a credit card Data into ACCOR Vault in margin of a payment transaction.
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
from arlemi_postman.payment import PostPaymentV2CardsRequestItemsItem
import datetime

client = ArlemiPostmanApi(
    token="<token>",
    client_id="<clientId>",
    apikey="<apikey>",
    environment=ArlemiPostmanApiEnvironment.DEFAULT,
)

client.payment.tokenize_a_credit_card_into_accor_vault(
    card_number="4111111111111111",
    exp_m="12",
    exp_y="25",
    items=[
        PostPaymentV2CardsRequestItemsItem(
            item_id="123456",
            merchant_code="5802",
            date_out=datetime.date.fromisoformat("2023-12-31"),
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

**card_number:** `str` — Card PAN number
    
</dd>
</dl>

<dl>
<dd>

**exp_m:** `str` — Card expiry month
    
</dd>
</dl>

<dl>
<dd>

**exp_y:** `str` — Card expiry year
    
</dd>
</dl>

<dl>
<dd>

**items:** `typing.List[PostPaymentV2CardsRequestItemsItem]` — The list of the items of the basket.
    
</dd>
</dl>

<dl>
<dd>

**card_type:** `typing.Optional[str]` 

Brand Code of the card

Non exhaustive possible values: 
* AX: Amex
* BC: Bancontact
* CA: Mastercard
* CB: Carte Bancaire
* CU: China UnionPay
* DC: Diners Club
* DS: Discover
* EL: Elo
* GIR: Girocard
* JC: JCB
* MK: Maestro
* VI: Visa
    
</dd>
</dl>

<dl>
<dd>

**holder_name:** `typing.Optional[str]` — Card Holder Name
    
</dd>
</dl>

<dl>
<dd>

**cvv:** `typing.Optional[str]` — Card verification value
    
</dd>
</dl>

<dl>
<dd>

**external_reference:** `typing.Optional[str]` — external partner reference. Can be usefull to payment for reconciliation or debug purpose.
    
</dd>
</dl>

<dl>
<dd>

**client:** `typing.Optional[PostPaymentV2CardsRequestClient]` 

The client billing informations. Providing these informations
improve fraud detection and 3DS performance in case of later usage of the card through payment APIs. 
It is also usefull for search and log purpose.
    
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

<details><summary><code>client.payment.<a href="src/arlemi_postman/payment/client.py">retrieve_the_credit_card_data_from_accor_vault</a>(...) -> GetPaymentV2CardsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This service is dedicated to retrieve the credit card data registered into ACCOR Credit Card Storage manager 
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

client.payment.retrieve_the_credit_card_data_from_accor_vault(
    payment_transaction_id="tr_27a65186d2ca46b9b5a8e5_01",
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

**payment_transaction_id:** `str` — The paymentTransactionId refers to a payment transaction linked to the initial session. This id is mandatory to call any payment API. In addition to the paymentSessionId, it allows payment to reconciliate ani API call with an initial payment session. 
    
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

<details><summary><code>client.payment.<a href="src/arlemi_postman/payment/client.py">delete_a_credit_card_from_accor_vault</a>(...) -> PutPaymentV2CardsPurgeResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This service is dedicated to mark a credit card for purge. It will be purged after the next purge batch launch.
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

client.payment.delete_a_credit_card_from_accor_vault(
    payment_transaction_id="tr_27a65186d2ca46b9b5a8e5_01",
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

**payment_transaction_id:** `str` — The paymentTransactionId refers to a payment transaction linked to the initial session. This id is mandatory to call any payment API. In addition to the paymentSessionId, it allows payment to reconciliate ani API call with an initial payment session. 
    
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

## Wallet
<details><summary><code>client.wallet.<a href="src/arlemi_postman/wallet/client.py">retrieve_the_customer_credit_cards_registered_into_accor_wallet</a>(...) -> GetWalletV2CardsTokensResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This service retrieve all the credit cards registered into the ACCOR Wallet for a dedicated customer. 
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

client.wallet.retrieve_the_customer_credit_cards_registered_into_accor_wallet(
    customer_id="1060242A",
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

**customer_id:** `str` — Technical Code of the customer to his Accor Customer Account.
    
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

<details><summary><code>client.wallet.<a href="src/arlemi_postman/wallet/client.py">register_a_credit_card_into_the_accor_wallet</a>(...) -> PostWalletV2CardsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This service allows a customer to create a credit card into his ACCOR Wallet. This WS automatically creates the wallet at the same time.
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

client.wallet.register_a_credit_card_into_the_accor_wallet(
    customer_id="1060242A",
    payment_method="VI",
    card_holder_name="John Doe",
    pan="4532761823456263",
    exp_m="12",
    exp_y="25",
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

**customer_id:** `str` — Technical Code of the customer to his Accor Customer Account.
    
</dd>
</dl>

<dl>
<dd>

**payment_method:** `str` 

Credit Card Payment method code

Non exhaustive possible values: 
* AX: American Express
* BC: Bancontact
* CA: Mastercard
* CB: Carte Bancaire
* CU: China UnionPay
* DC: Diners Club
* DS: Discover
* EL: Elo
* JC: JCB
* MK: Maestro
* VI: Visa
    
</dd>
</dl>

<dl>
<dd>

**card_holder_name:** `str` — Card Holder Name
    
</dd>
</dl>

<dl>
<dd>

**pan:** `str` — Card plain value PAN.
    
</dd>
</dl>

<dl>
<dd>

**exp_m:** `str` — Card epiry month
    
</dd>
</dl>

<dl>
<dd>

**exp_y:** `str` — Card epiry year
    
</dd>
</dl>

<dl>
<dd>

**selected_network:** `typing.Optional[str]` 

Indicates if the card has to be processed with a network specific to co-branded cards.

Non exhaustive possible values: 
* CB: Carte Bancaire
    
</dd>
</dl>

<dl>
<dd>

**type:** `typing.Optional[str]` — Category defined of the registered card. This value is retrieved only if it has been setup by the client during enrollment
    
</dd>
</dl>

<dl>
<dd>

**label:** `typing.Optional[str]` — Personalized label of the registered card. This value is retrieved only if it has been setup by the client during enrollment
    
</dd>
</dl>

<dl>
<dd>

**is_payer_default:** `typing.Optional[bool]` — Indicates if this is the default client payment method
    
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

<details><summary><code>client.wallet.<a href="src/arlemi_postman/wallet/client.py">delete_a_credit_card_from_the_accor_wallet</a>(...) -> DeleteWalletV2CardsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This service allows a customer to delete a credit card from the Accor Wallet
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

client.wallet.delete_a_credit_card_from_the_accor_wallet(
    customer_id="1060242A",
    wallet_card_token="QHwM5Xn2WhLDmgzew1rS8ynTHZ8aws57gtU...",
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

**customer_id:** `str` — Technical Code of the customer to his Accor Customer Account.
    
</dd>
</dl>

<dl>
<dd>

**wallet_card_token:** `str` — Encrypted Wallet card token of a credit card registered into the ACCOR Wallet.
    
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

<details><summary><code>client.wallet.<a href="src/arlemi_postman/wallet/client.py">modify_an_active_credit_card_from_the_accor_wallet</a>(...) -> PatchWalletV2CardsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This service allows a customer to modify specific informations related to an ACTIVE registered credit card from the Accor Wallet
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

client.wallet.modify_an_active_credit_card_from_the_accor_wallet(
    customer_id="1060242A",
    wallet_card_token="QHwM5Xn2WhLDmgzew1rS8ynTHZ8aws57gtU...",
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

**customer_id:** `str` — Technical Code of the customer to his Accor Customer Account.
    
</dd>
</dl>

<dl>
<dd>

**wallet_card_token:** `str` — Encrypted Wallet card token of a credit card registered into the ACCOR Wallet.
    
</dd>
</dl>

<dl>
<dd>

**type:** `typing.Optional[str]` — Category defined of the registered card. This value is retrieved only if it has been setup by the client during enrollment
    
</dd>
</dl>

<dl>
<dd>

**label:** `typing.Optional[str]` — Personalized label of the registered card. This value is retrieved only if it has been setup by the client during enrollment
    
</dd>
</dl>

<dl>
<dd>

**is_payer_default:** `typing.Optional[bool]` — Indicates if this is the default client payment method
    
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

