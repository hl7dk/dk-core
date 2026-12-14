### Scope and usage
The Danish Core Organization profile is intended to encapsulate the most common and basic data model of organizations in Danish healthcare system, covering both primary sector, secondary sector (medical specialists ([DA] speciallæger) and hospitals) and municipality cases. As such the profile should be usable in most Danish contexts. Organization is broardly defined (just as it is in the original FHIR ressource) and may be used to define all organizations directly or indirectly involved in citizen and patient care. 

Please notice, that an organization shall always have at least one identifier. Some identifiers are common in a Danish context, why they are included in the profile, see the list below. However, it is allowed to add a new identifier for a special usage. 
- *SOR identifier*: a register for Danish health care organizations which contains information about organizations and their location. 
- *KOMBIT organization identifier*: holding the organization code. This is issued by KOMBIT.
- *Ydernummer identifier*: an identifier for private health professionals like general practitioners or physiotherapists. 
- *CVR identifier*: an official company identifier for Danish companies.
- *Kommunal identifier*: the official identifier for a Danish municipality.
- *Regional identifier*: the official organization identifier for a Danish region.
- *Producent identifier*: the identifier used for the producer of laboratory result, maintained by MedCom. 

#### Representing a general practitioner

When using the Danish Core Organization profile for representing a general practitioner, it is recommended to use both a [SOR identifier](https://hl7.dk/fhir/core/StructureDefinition-dk-core-organization-definitions.html#Organization.identifier:SOR-ID) and an [ydernummer identifier](https://hl7.dk/fhir/core/StructureDefinition-dk-core-organization-definitions.html#Organization.identifier:Ydernummer.id). 
Registration practices for general practitioners in SOR vary. In some cases, multiple physicians working at the same clinic are registered using the same provider number (ydernummer).
In FHIR, a shared provider number is interpreted as belonging to the clinic rather than to the individual physicians, even if this does not reflect how the information is registered in SOR.
Therefore, when a single provider number is shared by multiple physicians, it is recommended to reference the SOR identifier of the clinic rather than the identifiers of the individual physicians.
 

#### GLN (EAN) numbers
The Global Location Number (GLN, [DA] EAN-nummer / lokationsnummer) is not an identifier of the Organization, since the same GLN may be used for several entities in Danish healthcare (e.g. in SOR). It is instead carried as an identifier on the [DkCoreEndpoint](StructureDefinition-dk-core-endpoint.html) resource, which references the Organization through `Endpoint.managingOrganization`.

#### Cross-boarder exchange
When exchanging organization data across European borders, be aware that [HL7 EU Core Organization](https://hl7.eu/fhir/base/2.0.0-ballot/StructureDefinition-organization-eu-core.html) requires `Organization.name`.
