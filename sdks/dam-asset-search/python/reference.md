# Reference
<details><summary><code>client.<a href="src/arlemi_postman/client.py">search_assets</a>(...) -> AssetSearchResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve assets in the DAM with matching metadata properties.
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

client.search_assets()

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

**brand:** `typing.Optional[str]` — Target brand for asset search
    
</dd>
</dl>

<dl>
<dd>

**offset:** `typing.Optional[str]` — Number of assets to skip
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[str]` — Maximum number of assets to return
    
</dd>
</dl>

<dl>
<dd>

**orderby:** `typing.Optional[SearchAssetsRequestOrderby]` — Metadata property to sort by
    
</dd>
</dl>

<dl>
<dd>

**sort:** `typing.Optional[SearchAssetsRequestSort]` — Sort order for assets
    
</dd>
</dl>

<dl>
<dd>

**is_dm_url_present:** `typing.Optional[SearchAssetsRequestIsDmUrlPresent]` — Get only assets with a Master Dynamic Media URL
    
</dd>
</dl>

<dl>
<dd>

**ace_alt_text_ar:** `typing.Optional[str]` — ace:altTextAR
    
</dd>
</dl>

<dl>
<dd>

**ace_alt_text_cn:** `typing.Optional[str]` — ace:altTextCN
    
</dd>
</dl>

<dl>
<dd>

**ace_alt_text_de:** `typing.Optional[str]` — ace:altTextDE
    
</dd>
</dl>

<dl>
<dd>

**ace_alt_text_en:** `typing.Optional[str]` — ace:altTextEN
    
</dd>
</dl>

<dl>
<dd>

**ace_alt_text_fr:** `typing.Optional[str]` — ace:altTextFR
    
</dd>
</dl>

<dl>
<dd>

**ace_alt_text_ko:** `typing.Optional[str]` — ace:altTextKO
    
</dd>
</dl>

<dl>
<dd>

**ace_alt_text_nl:** `typing.Optional[str]` — ace:altTextNL
    
</dd>
</dl>

<dl>
<dd>

**ace_alt_text_ru:** `typing.Optional[str]` — ace:altTextRU
    
</dd>
</dl>

<dl>
<dd>

**ace_alt_text_th:** `typing.Optional[str]` — ace:altTextTH
    
</dd>
</dl>

<dl>
<dd>

**ace_alt_text_tr:** `typing.Optional[str]` — ace:altTextTR
    
</dd>
</dl>

<dl>
<dd>

**ace_alt_text_zh:** `typing.Optional[str]` — ace:altTextZH
    
</dd>
</dl>

<dl>
<dd>

**ace_asset_id:** `typing.Optional[str]` — ace:assetId
    
</dd>
</dl>

<dl>
<dd>

**ace_asset_position:** `typing.Optional[str]` — ace:assetPosition
    
</dd>
</dl>

<dl>
<dd>

**ace_asset_signature:** `typing.Optional[bool]` — ace:assetSignature
    
</dd>
</dl>

<dl>
<dd>

**ace_audio_language:** `typing.Optional[str]` — ace:audioLanguage
    
</dd>
</dl>

<dl>
<dd>

**ace_author_company:** `typing.Optional[str]` — ace:authorCompany
    
</dd>
</dl>

<dl>
<dd>

**ace_author_job:** `typing.Optional[SearchAssetsRequestAceAuthorJob]` — ace:authorJob
    
</dd>
</dl>

<dl>
<dd>

**ace_brands_transferability:** `typing.Optional[SearchAssetsRequestAceBrandsTransferability]` — ace:brandsTransferability
    
</dd>
</dl>

<dl>
<dd>

**ace_business_domain:** `typing.Optional[SearchAssetsRequestAceBusinessDomain]` — ace:businessDomain
    
</dd>
</dl>

<dl>
<dd>

**ace_category:** `typing.Optional[str]` — ace:category. Works together with aceBusinessDomain: aceCategory cannot be provided without aceBusinessDomain, otherwise the API returns 400 Bad Request. Values come from the ace:category referential and may evolve without contract change (not exhaustive, do not hardcode).
    
</dd>
</dl>

<dl>
<dd>

**ace_caption_ar:** `typing.Optional[str]` — ace:captionAR
    
</dd>
</dl>

<dl>
<dd>

**ace_caption_cn:** `typing.Optional[str]` — ace:captionCN
    
</dd>
</dl>

<dl>
<dd>

**ace_caption_de:** `typing.Optional[str]` — ace:captionDE
    
</dd>
</dl>

<dl>
<dd>

**ace_caption_en:** `typing.Optional[str]` — ace:captionEN
    
</dd>
</dl>

<dl>
<dd>

**ace_caption_fr:** `typing.Optional[str]` — ace:captionFR
    
</dd>
</dl>

<dl>
<dd>

**ace_caption_ko:** `typing.Optional[str]` — ace:captionKO
    
</dd>
</dl>

<dl>
<dd>

**ace_caption_nl:** `typing.Optional[str]` — ace:captionNL
    
</dd>
</dl>

<dl>
<dd>

**ace_caption_ru:** `typing.Optional[str]` — ace:captionRU
    
</dd>
</dl>

<dl>
<dd>

**ace_caption_th:** `typing.Optional[str]` — ace:captionTH
    
</dd>
</dl>

<dl>
<dd>

**ace_caption_tr:** `typing.Optional[str]` — ace:captionTR
    
</dd>
</dl>

<dl>
<dd>

**ace_channels:** `typing.Optional[SearchAssetsRequestAceChannels]` — ace:channels
    
</dd>
</dl>

<dl>
<dd>

**ace_complementary_info:** `typing.Optional[str]` — ace:complementaryInfo
    
</dd>
</dl>

<dl>
<dd>

**ace_confidential:** `typing.Optional[str]` — ace:confidential
    
</dd>
</dl>

<dl>
<dd>

**ace_contributor_localization:** `typing.Optional[SearchAssetsRequestAceContributorLocalization]` — ace:contributorLocalization
    
</dd>
</dl>

<dl>
<dd>

**ace_copy_right_name:** `typing.Optional[str]` — ace:copyRightName
    
</dd>
</dl>

<dl>
<dd>

**ace_creation_date:** `typing.Optional[str]` — ace:creationDate
    
</dd>
</dl>

<dl>
<dd>

**ace_deactivation_date:** `typing.Optional[str]` — ace:deactivationDate
    
</dd>
</dl>

<dl>
<dd>

**ace_description:** `typing.Optional[str]` — ace:description
    
</dd>
</dl>

<dl>
<dd>

**ace_descriptors:** `typing.Optional[str]` — ace:descriptors
    
</dd>
</dl>

<dl>
<dd>

**ace_document_typology:** `typing.Optional[SearchAssetsRequestAceDocumentTypology]` — ace:documentTypology
    
</dd>
</dl>

<dl>
<dd>

**ace_geo_city:** `typing.Optional[str]` — ace:geoCity
    
</dd>
</dl>

<dl>
<dd>

**ace_geo_continent:** `typing.Optional[str]` — ace:geoContinent
    
</dd>
</dl>

<dl>
<dd>

**ace_geo_country:** `typing.Optional[str]` — ace:geoCountry
    
</dd>
</dl>

<dl>
<dd>

**ace_geo_graphical_scope:** `typing.Optional[SearchAssetsRequestAceGeoGraphicalScope]` — ace:geographicalScope
    
</dd>
</dl>

<dl>
<dd>

**ace_geolocalization:** `typing.Optional[str]` — ace:geolocalization
    
</dd>
</dl>

<dl>
<dd>

**ace_getty_id:** `typing.Optional[str]` — ace:gettyId
    
</dd>
</dl>

<dl>
<dd>

**ace_grade_details:** `typing.Optional[str]` — ace:gradeDetails
    
</dd>
</dl>

<dl>
<dd>

**ace_grade_score:** `typing.Optional[SearchAssetsRequestAceGradeScore]` — ace:gradeScore
    
</dd>
</dl>

<dl>
<dd>

**ace_hide_portal:** `typing.Optional[str]` — ace:hidePortal
    
</dd>
</dl>

<dl>
<dd>

**ace_ip_rights:** `typing.Optional[str]` — ace:iprights
    
</dd>
</dl>

<dl>
<dd>

**ace_ip_warranty:** `typing.Optional[SearchAssetsRequestAceIpWarranty]` — ace:ipwarranty
    
</dd>
</dl>

<dl>
<dd>

**ace_localization:** `typing.Optional[str]` — ace:localization
    
</dd>
</dl>

<dl>
<dd>

**ace_marketing_info:** `typing.Optional[str]` — ace:marketingInfo
    
</dd>
</dl>

<dl>
<dd>

**ace_old_name:** `typing.Optional[str]` — ace:oldName
    
</dd>
</dl>

<dl>
<dd>

**ace_origin:** `typing.Optional[SearchAssetsRequestAceOrigin]` — ace:origin
    
</dd>
</dl>

<dl>
<dd>

**ace_periode_from:** `typing.Optional[str]` — ace:periodeFrom
    
</dd>
</dl>

<dl>
<dd>

**ace_periode_to:** `typing.Optional[str]` — ace:periodeTo
    
</dd>
</dl>

<dl>
<dd>

**ace_portal_public:** `typing.Optional[str]` — ace:portalPublic
    
</dd>
</dl>

<dl>
<dd>

**ace_product_code:** `typing.Optional[str]` — ace:productCode
    
</dd>
</dl>

<dl>
<dd>

**ace_recognized_talent:** `typing.Optional[str]` — ace:recognizedTalent
    
</dd>
</dl>

<dl>
<dd>

**ace_reference:** `typing.Optional[str]` — ace:reference
    
</dd>
</dl>

<dl>
<dd>

**ace_rights:** `typing.Optional[str]` — ace:rights
    
</dd>
</dl>

<dl>
<dd>

**ace_rights_type:** `typing.Optional[str]` — ace:rightsType
    
</dd>
</dl>

<dl>
<dd>

**ace_shooting_date:** `typing.Optional[str]` — ace:shootingDate
    
</dd>
</dl>

<dl>
<dd>

**ace_subtitle_language:** `typing.Optional[str]` — ace:subtitleLanguage
    
</dd>
</dl>

<dl>
<dd>

**ace_title:** `typing.Optional[str]` — ace:title
    
</dd>
</dl>

<dl>
<dd>

**ace_video_encoding:** `typing.Optional[str]` — ace:videoEncoding
    
</dd>
</dl>

<dl>
<dd>

**jcr_uuid:** `typing.Optional[str]` — jcr:uuid
    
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

