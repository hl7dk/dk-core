### Scope and usage
The Danish Core Endpoint profile represents a point of communication for a Danish health organization. The GLN ([DA] EAN-nummer / lokationsnummer) is carried here as an identifier, and not on [Organization](StructureDefinition-dk-core-organization.html), because a GLN is not guaranteed to identify a single organization in Danish healthcare (e.g. in SOR). This follows the modelling in [EHMI EER](https://build.fhir.org/ig/medcomdk/dk-ehmi-eer/SOR-EER-mapping.html).

The Endpoint is linked to its organization through `Endpoint.managingOrganization`.
