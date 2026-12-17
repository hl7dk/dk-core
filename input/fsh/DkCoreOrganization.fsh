Profile: DkCoreOrganization
Parent: Organization
Id: dk-core-organization
Title: "Danish Core Organization Profile"
Description: "HL7 Denmark core profile for a danish health organization"
* identifier 1..
  * ^slicing.discriminator.type = #value
  * ^slicing.discriminator.path = "system"
  * ^slicing.rules = #open
* identifier contains
    SOR-ID 0..1 and
    KOMBIT-ORG-ID 0..1 and
    Ydernummer 0..1 and
    CVR-ID 0..1 and
    Kommunekode 0..1 and
    Regionskode 0..1 and
    ProducentID 0..1
* identifier[SOR-ID] only SORIdentifier
  * ^short = "[DA] SOR-id"
* identifier[KOMBIT-ORG-ID] only KombitOrgIdentifier
  * ^short = "[DA] Organisationsenheds-id som specificeret af FK-ORG"
* identifier[Ydernummer] ^short = "[DA] Ydernummer"
  * system 1..
  * system = "urn:oid:1.2.208.176.1.4" (exactly)
  * value 1..
* identifier[CVR-ID] only CVRIdentifier
  * ^short = "VAT identification number, [DA] CVR-nummer"
* identifier[Kommunekode] ^short = "[DA] Kommunekode"
  * system 1..
  * system = "http://hl7.dk/fhir/core/CodeSystem/dk-core-municipality-codes" (exactly)
  * value 1..
  * value from MunicipalityCodes (required)
* identifier[Regionskode] ^short = "[DA] Regionskode"
  * system 1..
  * system = "urn:iso:std:iso:3166:-2" (exactly)
  * value 1..
* identifier[ProducentID] only ProducentId
  * ^short = "[DA] Producent Id"
* type from $sor-organization-type (preferred)


Instance: CenterForDiabetes
InstanceOf: DkCoreOrganization
Title: "Center for Diabetes og Hjertesygdomme, Københavns Kommune"
Description: "Municipal health center in Copenhagen, as defined by SOR (an organizational unit below Københavns Kommune). The CVR number is the one registered on the owner, Københavns Kommune."
Usage: #example
* identifier[0].system = "urn:oid:1.2.208.176.1.1"
* identifier[=].value = "633271000016006"
* identifier[+].system = "http://cvr.dk"
* identifier[=].value = "64942212"
* name = "Center for Diabetes og Hjertesygdomme, Københavns Kommune"
* telecom.system = #phone
* telecom.value = "35302400"
* type = $sct#264361005

Instance: CenterForDiabetesDrift1
InstanceOf: DkCoreOrganization
Title: "Center for Diabetes og Hjertesygdomme Drift 1"
Description: "Sub-unit of Center for Diabetes og Hjertesygdomme, as defined by SOR"
Usage: #example
* identifier[0].system = "urn:oid:1.2.208.176.1.1"
* identifier[=].value = "1133181000016000"
* identifier[+].system = "http://cvr.dk"
* identifier[=].value = "64942212"
* name = "Center for Diabetes og Hjertesygdomme Drift 1"
* telecom.system = #phone
* telecom.value = "35302400"
* type = $sct#264361005
* partOf.reference = "Organization/CenterForDiabetes"

Instance: CenterForDiabetesDrift2
InstanceOf: DkCoreOrganization
Title: "Center for Diabetes og Hjertesygdomme Drift 2"
Description: "Sub-unit of Center for Diabetes og Hjertesygdomme, as defined by SOR"
Usage: #example
* identifier[0].system = "urn:oid:1.2.208.176.1.1"
* identifier[=].value = "1133191000016003"
* identifier[+].system = "http://cvr.dk"
* identifier[=].value = "64942212"
* name = "Center for Diabetes og Hjertesygdomme Drift 2"
* telecom.system = #phone
* telecom.value = "35302400"
* type = $sct#264361005
* partOf.reference = "Organization/CenterForDiabetes"

Instance: LaegerneHasserisBymidte
InstanceOf: DkCoreOrganization
Title: "Lægerne Hasseris Bymidte"
Description: "Praktiserende læger i Hasseris, som defineret af SOR"
Usage: #example
* identifier[0].value = "61741000016007"
* identifier[=].system = "urn:oid:1.2.208.176.1.1"
* identifier[+].system = "urn:oid:1.2.208.176.1.4"
* identifier[=].value = "077410"
* name = "Lægerne Hasseris Bymidte"
* telecom.value = "98182233"
* telecom.system = #phone
* type = $sct#394761003

Instance: b08997bb-4476-4dd0-84dd-2e297f809364
InstanceOf: DkCoreOrganization
Title: "MedCom - Testbrug"
Description: "MedCom's test unit in SOR (MedCom - Testbrug), with SOR, CVR and KOMBIT identifiers. The CVR number is the one registered on the owner, MedCom."
Usage: #example
* identifier[0].system = "urn:oid:1.2.208.176.1.1"
* identifier[=].value = "325431000016004"
* identifier[+].system = "http://cvr.dk"
* identifier[=].value = "26919991"
* identifier[+].system = "https://kombit.dk/sts/organisation"
* identifier[=].value = "urn:uuid:a107fd1e-9f35-422c-9d1e-add097bbf4a6"
* name = "MedCom - Testbrug"
* telecom.system = #phone
* telecom.value = "65432030"
* type = $sct#550411000005105

Instance: 154b8c96-a061-45bf-9ce4-1947c7c3c283
InstanceOf: DkCoreOrganization
Title: "Fælles Akutfunktion (FAF), Høje-Taastrup Kommune"
Description: "Municipal acute function (Fælles Akutfunktion, Høje-Taastrup Kommune) as defined by SOR, identified as producer of results with the MedCom producer id KAF (Kommunal akutfunktion)"
Usage: #example
* identifier[0].system = "urn:oid:1.2.208.176.1.1"
* identifier[=].value = "1626991000016006"
* identifier[+].system = "http://medcomfhir.dk/ig/terminology/CodeSystem/MedComProducentID"
* identifier[=].value = "KAF"
* name = "Fælles Akutfunktion (FAF)"
* telecom.system = #phone
* telecom.value = "43352516"
* type = $sct#550621000005101

Instance: 8510eec9-180b-4e9c-95b6-02fad9f853d3
InstanceOf: DkCoreOrganization
Title: "Ortopædkirurgisk sengeafdeling, Amager og Hvidovre Hospital"
Description: "Hospital department with the orthopedic surgery specialty: Ortopædkirurgisk sengeafdeling at Amager og Hvidovre Hospital, as defined by SOR"
Usage: #example
* identifier[0].system = "urn:oid:1.2.208.176.1.1"
* identifier[=].value = "589821000016009"
* name = "Ortopædkirurgisk sengeafdeling"
* telecom.system = #phone
* telecom.value = "38622244"
* type = $sct#550851000005109

Instance: 19f9ee18-7677-4caf-88fe-8f6df2f2906e
InstanceOf: DkCoreOrganization
Title: "Ortopædkirurgisk sengeafsnit 221, Amager og Hvidovre Hospital"
Description: "Hospital sub-department with the orthopedic surgery specialty: Ortopædkirurgisk sengeafsnit 221 below Ortopædkirurgisk sengeafdeling at Amager og Hvidovre Hospital, as defined by SOR"
Usage: #example
* identifier[0].system = "urn:oid:1.2.208.176.1.1"
* identifier[=].value = "589861000016003"
* name = "Ortopædkirurgisk sengeafsnit 221"
* telecom.system = #phone
* telecom.value = "38621400"
* type = $sct#550851000005109
* partOf.reference = "Organization/8510eec9-180b-4e9c-95b6-02fad9f853d3"


Instance: dk-core-organization-1
InstanceOf: DkCoreOrganization
Title: "Københavns Kommune"
Description: "Sample of a Danish organization with a CVR identifier: Københavns Kommune, as defined by SOR"
Usage: #example
* identifier[0].system = "http://cvr.dk"
* identifier[=].value = "64942212"
* identifier[+].system = "urn:oid:1.2.208.176.1.1"
* identifier[=].value = "21000016006"
* name = "Københavns Kommune"
* telecom.system = #phone
* telecom.value = "33663366"
* type = $sct#547211000005108

Instance: KliniskBiokemiAalborg
InstanceOf: DkCoreOrganization
Title: "Alb Klinisk Biokemisk Afdeling, Aalborg Universitetshospital"
Description: "Laboratory organization: Alb Klinisk Biokemisk Afdeling at Aalborg Universitetshospital, as defined by SOR"
Usage: #example
* identifier[0].value = "275871000016006"
* identifier[=].system = "urn:oid:1.2.208.176.1.1"
* name = "Alb Klinisk Biokemisk Afdeling"
* telecom.system = #phone
* telecom.value = "97664900"
* type = $sct#550811000005108
