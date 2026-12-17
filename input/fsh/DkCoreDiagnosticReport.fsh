Profile: DkCoreDiagnosticReport
Parent: DiagnosticReport
Id: dk-core-diagnostic-report
Description: "HL7 Denmark profile for diagnostic reports."
Title: "Danish Core Diagnostic Report Profile"

* category 0..*
* category ^slicing.discriminator.type = #value
  * ^slicing.discriminator.path = "$this"
  * ^slicing.rules = #open
* category contains
    studyType 0..* and
    specialty 0..* and
    danishSpecialty 0..*
* category[studyType] from LoincLabStudyTypes (required)
  * ^short = "The way of grouping of the test results into clinically meaningful domains (e.g. hematology study, microbiology study, etc.)"
* category[specialty] from dk-core-SCTLaboratorySpecialities (required)
  * ^short = "The clinical domain of the laboratory performing the observation (e.g. microbiology, toxicology, chemistry)"
* category[danishSpecialty] from dk-core-practice-setting-exclude-lab-code (required)
  * ^short = "The clinical domain of a Danish practise setting in which a DiagnosticReport is produced" 
* code 1..1 
* code from dk-core-LoincDiagnosticDocumentTypes (extensible)

* subject only Reference(DkCorePatient or Group or DkCoreLocation or Device)
* subject 1..1
* performer only Reference(DkCorePractitioner or DkCoreOrganization or DkCorePractitionerRole or CareTeam)
* resultsInterpreter only Reference(DkCorePractitioner or DkCoreOrganization or DkCorePractitionerRole or CareTeam)
* basedOn only Reference(CarePlan or ImmunizationRecommendation or MedicationRequest or NutritionOrder or DkCorePersonServiceRequest)
* encounter only Reference(DkCoreEncounter)
* result only Reference(DkCoreObservation)

Instance: ElseHomeNursingMeasurements
InstanceOf: DkCoreDiagnosticReport
Title: "Else's TOBS measurements and urin stix"
Description: "An example of urin stix and TOBS (Danish: Tidlig opsporing af begyndende sygdom) organized as a DiagnosticReport."
Usage: #example
* language = #da
* status = 	http://hl7.org/fhir/diagnostic-report-status#final
* code = $LOINC#11506-3 "Progress note"
* subject = Reference(else)
* category[danishSpecialty] = $sct#658161000005107 "hjemmesygepleje"
* result[0] = Reference(ElseConsciousness)
* result[+] = Reference(ElseBloodPressure)
* result[+] = Reference(ElseBodyTemperature)
* result[+] = Reference(ElseHeartRate)
* result[+] = Reference(ElseRespirationRate)
* result[+] = Reference(ElsesTOBSscore)
* result[+] = Reference(ElseUrinStix)
* performer = Reference(SidselSygeplejerske)
* conclusion = "Elses lidt høje TOBS og leukocytter i urin gør det nødvendigt med lægetilsyn snarest."
* effectiveDateTime = "2023-09-12T17:45:00.000Z"

Instance: ElseLaboratoryReport
InstanceOf: DkCoreDiagnosticReport
Title: "Else's Laboratory report using EHDS value sets"
Description: "An example of clinical chemistry report."
Usage: #example
* language = #da
* status = 	http://hl7.org/fhir/diagnostic-report-status#final
* code = $LOINC#11502-2 "Laboratory report"
* subject = Reference(else)
* category[specialty] = $sct#394596001 "klinisk biokemi"
* category[studyType] = $LOINC#18719-5	"Chemistry studies (set)"
* result[0] = Reference(ElseINR)
* result[+] = Reference(ElseKalium)
* result[+] = Reference(ElseNatrium)
* performer = Reference(KliniskBiokemiAalborg)
* effectiveDateTime = "2023-09-15T10:00:00.000Z"

Instance: ElseINR
InstanceOf: DkCoreObservation
Title: "Else's INR"
Description: "Example of an INR laboratory result for the patient Else"
Usage: #example
* status = #final
* subject = Reference(else)
* effectiveDateTime = "2023-09-15T09:15:00.000Z"
* code.coding = $NPU#NPU01685 "P—Coagulation, tissue factor-induced; rel.time(actual/norm;INR;IRP 67/40;proc.) = ?"
* valueQuantity.value = 1.00
* valueQuantity.code = #1
* valueQuantity.system = $ucum
* performer = Reference(KliniskBiokemiAalborg)

Instance: ElseKalium
InstanceOf: DkCoreObservation
Title: "Else's potassium"
Description: "Example of a potassium (kalium) laboratory result for the patient Else"
Usage: #example
* status = #final
* subject = Reference(else)
* effectiveDateTime = "2023-09-15T09:15:00.000Z"
* code.coding = $NPU#NPU03230 "P—Potassium ion; subst.c. = ? mmol/L"
* valueQuantity.value = 3.0
* valueQuantity.code = #mmol/L
* valueQuantity.system = $ucum
* performer = Reference(KliniskBiokemiAalborg)

Instance: ElseNatrium
InstanceOf: DkCoreObservation
Title: "Else's sodium"
Description: "Example of a sodium (natrium) laboratory result for the patient Else"
Usage: #example
* status = #final
* subject = Reference(else)
* effectiveDateTime = "2023-09-15T09:15:00.000Z"
* code.coding = $NPU#NPU03429 "P—Sodium ion; subst.c. = ? mmol/L"
* valueQuantity.value = 150
* valueQuantity.code = #mmol/L
* valueQuantity.system = $ucum
* performer = Reference(KliniskBiokemiAalborg)
