Profile: DkCoreEndpoint
Parent: Endpoint
Id: dk-core-endpoint
Title: "Danish Core Endpoint Profile"
Description: "HL7 Denmark core profile for an endpoint of a danish health organization. Carries the GLN ([DA] EAN-nummer / lokationsnummer), which identifies a point of communication rather than the organization itself."
* identifier 1..
  * ^slicing.discriminator.type = #value
  * ^slicing.discriminator.path = "system"
  * ^slicing.rules = #open
* identifier contains GLN-ID 0..1
* identifier[GLN-ID] only GLNIdentifier
  * ^short = "GLN identifier, [DA] EAN-nummer"
* managingOrganization only Reference(DkCoreOrganization)

Instance: OrthopedicDepartmentEndpoint
InstanceOf: DkCoreEndpoint
Title: "Example hospital department endpoint"
Description: "Endpoint identified by GLN, managed by the example hospital department"
Usage: #example
* identifier[0].system = "http://www.gs1.org/gln"
* identifier[=].value = "5798002472264"
* status = #active
* connectionType = http://terminology.hl7.org/CodeSystem/endpoint-connection-type#hl7-fhir-rest
* name = "Ortopædkirurgisk sengeafdeling"
* managingOrganization = Reference(8510eec9-180b-4e9c-95b6-02fad9f853d3)
* payloadType = http://terminology.hl7.org/CodeSystem/endpoint-payload-type#any
* address = "https://example.org/fhir"
