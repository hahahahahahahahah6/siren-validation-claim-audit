# French company number claim audit

This offline tool audits documented French company-number claims against static Python source evidence. It examines root README and Markdown files under docs, excluding fenced blocks. It does not execute source code or access the network.

```text
siren-validation-claim-audit
```

Install and run:

```sh
python3 -m pip install .
siren-validation-claim-audit audit . --json
python3 -m siren_validation_claim_audit audit . --fail-on medium
```

The audit reports high severity for unsupported positive claims and for negative claims contradicted by production evidence. Evidence in tests alone produces a medium finding. The default threshold is high; `--ignore PREFIX` may be repeated. Exit status is 0 for pass, 2 for a finding at the selected threshold, and 1 for usage or I/O errors.

```text
documented-siren-validation-claim-false
documented-no-siren-validation-claim-false
```

## Matched phrases

```
validate siren
validates siren
validating siren
siren validation
siren validations
siren validator
siren validation check
validate siren number
validates siren number
validating siren number
siren number validation
siren number validator
siren number check
check siren number
verify siren number
siren number verification
siren check
check siren
checks siren
checking siren
siren checker
verify siren
verifies siren
verifying siren
siren verification
siren is valid
siren is invalid
valid siren
invalid siren
siren validity
siren format validation
validate siren format
siren length validation
siren character validation
is valid siren
is siren valid
siren validation library
siren validation function
siren validation tool
siren number is valid
valid siren number
invalid siren number
siren number validity
validate siren number format
siren number format validation
siren number validation check
checks siren number
checking siren number
verifies siren number
verifying siren number
no siren validation
does not validate siren
no siren validator
no siren validation check
does not support siren validation
without siren validation
siren validation not supported
siren validation not available
cannot validate siren
cannot check siren
does not check siren
no siren check
does not verify siren
no siren verification
siren validation not implemented
does not validate siren format
does not check siren number
no siren number validation
does not validate siren number
no siren number check
does not verify siren number
no siren number verification
does not validate siren number format
cannot validate siren number
```

## Differentiation

The following neighbouring families are outside this audit:

  - checking whether input is checked at all (the generic validation family)
  - checking whether a bank account number passes the IBAN check digit (the IBAN-validation family)
  - checking whether a version string is a well-formed semantic version (the semver-validation family)
  - checking whether a hardware address string is well-formed (the MAC-address-validation family)
  - checking whether a business identifier code string is well-formed (the BIC-validation family)
  - checking whether a cron-expression string is well-formed (the cron-expression-validation family)
  - turning a cron-expression string into a human-readable sentence (the cron-expression-description family)
  - checking whether anything runs on a schedule (the scheduled-execution family)
  - checking whether a date string is well-formed (the date-validation family)
  - checking whether a call times out (the timeout family)
  - checking whether a payment is processed (the payment-processing family)
  - reading a card number out of a document (the credit-card-extraction family)
  - checking whether a user is authenticated (the auth family)
  - hashing a password (the password-hashing family)
  - generating a password (the password-generation family)
  - encrypting a PDF (the PDF-encryption family)
  - sending an email (the email-sending family)
  - sending a text message (the SMS-sending family)
  - reading data out of a document (the document-extraction family)
  - scanning a barcode (the barcode-scanning family)
  - checking whether a password is strong (the password-strength family)
  - checking whether a document matches a JSON Schema (the JSON-Schema-validation family)
  - checking whether a card number is a well-formed, Luhn-valid number of a recognised card brand (the credit-card-validation family)
  - checking whether a domain name is well-formed (the domain-validation family)
  - checking whether a web address is well-formed (the URL-validation family)
  - checking whether an IP address is well-formed (the IP-validation family)
  - parsing JSON (the JSON-parsing family)
  - matching a regular expression (the regex family)
  - parsing a URL (the URL-parsing family)
  - fetching a URL (the URL-fetching family)
  - resolving a domain name (the DNS family)
  - generating a barcode (the barcode-generation family)
  - reading an account number out of a document (the account-extraction family)
  - reading a vehicle identification number out of a document (the VIN-extraction family)
  - decoding a vehicle identification number (the VIN-decoding family)
  - looking up a vehicle identification number's history (the VIN-history-lookup family)
  - checking whether a hex color string is well-formed (the hex-color-validation family)
  - checking whether a chemical registry number string is well-formed (the CASRN-validation family)
  - checking whether a security identifier string is well-formed (the CUSIP-validation family — a CUSIP is a 9-character security identifier with a mod-10 check digit, and judging one says nothing about a 9-digit French company number)
  - checking whether a securities identifier string is well-formed (the ISIN-validation family — an ISIN is a 12-character identifier with a two-letter country code, and judging one says nothing about a 9-digit French company number)
  - looking up a securities identifier's record (the ISIN-record-query family)
  - reading a securities identifier out of a document (the ISIN-extraction family)
  - checking whether a security identifier string is well-formed (the SEDOL-validation family — a SEDOL is a 7-character UK identifier with a weighted check digit, and judging one says nothing about a 9-digit French company number)
  - checking whether a device identifier string is well-formed (the IMEI-validation family)
  - checking whether a mobile equipment identifier string is well-formed (the MEID-validation family)
  - checking whether a legacy mobile equipment identifier string is well-formed (the ESN-validation family)
  - checking whether a music number string is well-formed (the ISMN-validation family)
  - checking whether an audiovisual number string is well-formed (the ISAN-validation family)
  - checking whether a release identifier string is well-formed (the GRid-validation family)
  - checking whether a serial number string is well-formed (the generic-serial-number family)
  - checking whether a financial instrument identifier string is well-formed (the FIGI-validation family)
  - looking up a financial instrument identifier's record (the FIGI-record-query family)
  - reading a financial instrument identifier out of a document (the FIGI-extraction family)
  - checking whether a recording code string is well-formed (the ISRC-validation family)
  - checking whether an Ethereum address string is well-formed (the Ethereum-address-validation family)
  - checking whether a Binance Smart Chain address string is well-formed (the Binance-Smart-Chain-address-validation family)
  - checking whether a Tron address string is well-formed (the Tron-address-validation family)
  - checking whether a Litecoin address string is well-formed (the Litecoin-address-validation family)
  - checking whether a Dogecoin address string is well-formed (the Dogecoin-address-validation family)
  - checking whether a bitcoin address string is well-formed (the bitcoin-address-validation family)
  - checking whether a transaction hash string is well-formed (the transaction-hash-validation family)
  - checking whether a private key string is well-formed (the private-key-validation family)
  - looking up a balance or transactions on a block explorer (the block-explorer family)
  - generating an address (the address-generation family)
  - reading an address out of a document (the address-extraction family)
  - confirming receipt of a payment (the payment-receipt family)
  - reading a spreadsheet (the spreadsheet-reading family)
  - generating a spreadsheet (the spreadsheet-generation family)
  - reading a Word document (the Word-reading family)
  - generating a Word document (the Word-generation family)
  - reading a presentation (the presentation-reading family)
  - generating a presentation (the presentation-generation family)
  - extracting text from a PDF (the PDF-extraction family)
  - generating a PDF (the PDF-generation family)
  - merging PDFs (the PDF-merging family)
  - splitting a PDF (the PDF-splitting family)
  - rotating a PDF (the PDF-rotation family)
  - filling a PDF form (the PDF-form-filling family)
  - watermarking a PDF (the PDF-watermarking family)
  - redacting a PDF (the PDF-redaction family)
  - compressing a PDF (the PDF-compression family)
  - annotating a PDF (the PDF-annotation family)
  - checking whether a container number string is well-formed (the container-number-validation family)
  - checking whether a ship number string is well-formed (the IMO-validation family)
  - checking whether a subscriber identity string is well-formed (the IMSI-validation family)
  - checking whether a tax identifier string is well-formed (the VATIN-validation family)
  - checking whether a structured creditor reference string is well-formed (the creditor-reference-validation family)
  - checking whether a classification string is well-formed (the classification-validation family)
  - checking whether a six-character classification string is well-formed (the CFI-validation family)
  - checking whether a string is a well-formed digital object identifier string (the doi family)
  - checking whether a string is a well-formed handle-system string (the handle family)
  - checking whether a string is a well-formed archival resource key (the ark family)
  - checking whether a string is a well-formed preprint identifier string (the arxiv family)
  - checking whether a string is a well-formed bare decimal integer string (the pmid family — is_pmid matches any 9-digit numeric string, so a bare PMID call accepts a numeric French company number without judging anything about it)
  - checking whether a string is a well-formed PubMed Central ID string (the pmcid family)
  - checking whether a string is a well-formed researcher identifier string (the orcid family)
  - checking whether a serial number passes the ISSN check digit (the issn family)
  - checking whether a book number passes the ISBN-10 / ISBN-13 check digit (the isbn family)
  - checking whether a URL is well-formed (the url family)
  - checking whether a string is a well-formed ror string (the ror family — is_ror matches the all-zero 9-digit string '000000000', so a bare ROR call accepts a French company number shape without judging anything about it)
  - checking whether a string is a well-formed virtual authority file identifier string (the viaf family — is_viaf returns True for 9-digit numeric strings such as '732829320', so a bare VIAF call accepts a numeric French company number without judging anything about it)
  - checking whether a string is a well-formed wikidata identifier string (the wikidata family)
  - checking whether a string is a well-formed integrated authority file identifier string (the gnd family)
  - checking whether a string is a well-formed software-heritage string (the swh family)
  - checking whether a string is a well-formed openalex identifier string (the openalex family)
  - checking whether a string is a well-formed name identifier string (the isni family)
  - checking whether a library identifier string is well-formed (the isil family)
  - checking whether a string is a well-formed text-content string (the istc family)
  - checking whether a string is a well-formed science-resource string (the cstr family)
  - checking whether a string is a well-formed research-resource string (the rrid family)
  - checking whether a string is a well-formed uniform resource name string (the urn family)
  - checking whether a string is a well-formed life science identifier string (the lsid family)
  - checking whether a string is a well-formed ads bibliographic code string (the ads family)
  - checking whether a string is a well-formed ascl identifier string (the ascl family)
  - checking whether a string is a well-formed sha-1 digest string (the sha1 family)
  - checking whether a string is a well-formed persistent uniform resource locator string (the purl family)
  - checking whether a barcode number string is well-formed (the ean family)
  - checking whether a barcode number string is well-formed (the gtin family)
  - checking whether a card number is well-formed (the credit-card family)
  - checking whether an email address is well-formed (the email family)
  - checking whether a phone number is well-formed (the phone family)
  - checking whether a universally unique identifier string is well-formed (the uuid family)
  - checking whether a string is a well-formed six-letter classification string (the cfi family)
  - checking whether a creditor-reference string is well-formed (the creditor-reference family)
  - reading a classification string out of a document (the classification-code-extraction family)
  - looking a string up by its classification code (the classification-code-lookup family)
  - assigning a new classification code to a string (the classification-code-assignment family)
  - checking whether a string is a well-formed hal identifier string (the hal family)
  - checking whether a currency code string is well-formed (the currency-code-validation family)
  - checking whether a string is a well-formed UniProt accession string (the uniprot family)
  - checking whether a string passes the Luhn check digit on its own (the Luhn-algorithm family — Luhn is an algorithm, not an identifier judgement, and any digit string of any length can pass it)
  - checking whether a 14-digit French company identifier string is well-formed (the SIRET-validation family — a SIRET is a 14-digit identifier whose first 9 digits are a French company number, and judging one says nothing about the 9-digit number on its own; vetoed this round as a thin duplicate)
  - checking whether a French VAT number string is well-formed (the French-VAT-validation family — a French VAT number is an 11-digit number computed from a French company number, and judging one says nothing about the 9-digit number on its own)
  - checking whether a French business identifier string is well-formed (the other-French-business-identifiers family — RCS numbers and other French registry identifiers are different identifiers from a 9-digit French company number)
  - checking whether a six-character German securities identifier string is well-formed (the WKN-validation family — a WKN is a 6-character identifier with no check digit, and judging one says nothing about a 9-digit French company number)
  - checking whether a legal entity identifier string is well-formed (the LEI-validation family)
  - checking whether a Brazilian personal identifier string is well-formed (the CPF-validation family)
  - checking whether an Italian personal tax code string is well-formed (the codice-fiscale-validation family)
  - checking whether a Polish personal identifier string is well-formed (the PESEL-validation family)
  - checking whether a Dutch personal identifier string is well-formed (the BSN-validation family)
  - checking whether a Swedish personal identity number string is well-formed (the personnummer-validation family)
  - checking whether a Spanish national identity document string is well-formed (the DNI-validation family)
  - checking whether a Mexican personal identifier string is well-formed (the CURP-validation family)
  - checking whether a UK National Health Service number string is well-formed (the NHS-number-validation family)
  - looking a company up by its French identifier (the record-lookup family)
  - reading a French identifier out of text or a document (the extraction family)
  - turning a French identifier into its French VAT number (the conversion family)

## Limitations

```
validate siren
```

The bare wording above is deliberately a SIRENVALIDATION phrase: in tool docs it almost always names judging whether a French company-number string is a well-formed SIREN. But the wording above can also name a manual step in a runbook (the wording above), not code. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
siren validation
```

The bare wording above is deliberately a SIRENVALIDATION phrase: in tool docs it almost always names judging whether a French company-number string is a well-formed SIREN. But the wording above can also name a validation feature listed in a roadmap, not one the tool implements. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
siren validator
```

The bare wording above is deliberately a SIRENVALIDATION phrase: it almost always names code that judges whether French company-number strings are well-formed SIRENs. But the wording above can also name a hosted web page that checks a pasted value, not the tool's own code. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
siren check
```

The bare wording above is deliberately a SIRENVALIDATION phrase: it almost always names judging whether a French company-number string is a well-formed SIREN. But the wording above can also name a submission-system lint rule that only checks that an identifier field is present, not that it is well-formed. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
check siren
```

The bare wording above is deliberately a SIRENVALIDATION phrase: it almost always names judging whether a French company-number string is a well-formed SIREN. But the wording above can also name a manual step in a runbook, not code. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
verify siren
```

The bare wording above is deliberately a SIRENVALIDATION phrase: it almost always names judging whether a French company-number string is a well-formed SIREN. But the wording above can also name confirming that a displayed identifier belongs to the right company, a visual step rather than a judgement about the string. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
siren verification
```

The bare wording above is deliberately a SIRENVALIDATION phrase: it almost always names judging whether a French company-number string is a well-formed SIREN. But the wording above can also name a sentence produced by a platform that runs the check — an external service showing a validity result at ingest time — not by the tool's own code. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
validate siren number
```

The bare wording above is deliberately a SIRENVALIDATION phrase: it almost always names judging whether a French company-number string is a well-formed SIREN. But the wording above can also name a manual step in a runbook, not code. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
siren number validation
```

The bare wording above is deliberately a SIRENVALIDATION phrase: it almost always names judging whether a French company-number string is a well-formed SIREN. But the wording above can also name a spec section with no validation code behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
valid siren
```

The bare wording above is deliberately a SIRENVALIDATION phrase: it almost always names a French company-number string that passed a validity judgement. But the wording above can also name example output text in docs, with no validation call behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
siren is valid
```

The bare wording above is deliberately a SIRENVALIDATION phrase: it almost always names the outcome of a validity judgement. But the wording above can also name example output text in docs, with no validation call behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
siren is invalid
```

The bare wording above is deliberately a SIRENVALIDATION phrase: it almost always names the outcome of a validity judgement. But the wording above can also name example error text in docs, with no validation call behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
siren validity
```

The bare wording above is deliberately a SIRENVALIDATION phrase: it almost always names whether a French company-number string is a well-formed SIREN. But the wording above can also name a config flag or a column name, with no validation call behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
siren format validation
```

The bare wording above is deliberately a SIRENVALIDATION phrase: it almost always names judging whether a French company-number string has the right shape. But the wording above can also name a format description in docs, with no validation code behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
validate siren format
```

The bare wording above is deliberately a SIRENVALIDATION phrase: it almost always names judging whether a French company-number string has the right shape. But the wording above can also name a format description in docs, with no validation code behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
siren number check
```

The bare wording above is deliberately a SIRENVALIDATION phrase: it almost always names judging whether a French company-number string is a well-formed SIREN. But the wording above can also name a checklist item in a company onboarding guide, with no validation call behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
check siren number
```

The bare wording above is deliberately a SIRENVALIDATION phrase: it almost always names judging whether a French company-number string is a well-formed SIREN. But the wording above can also name a manual step in a runbook, not code. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
verify siren number
```

The bare wording above is deliberately a SIRENVALIDATION phrase: it almost always names judging whether a French company-number string is a well-formed SIREN. But the wording above can also name confirming that a displayed identifier belongs to the right company, a visual step rather than a judgement about the string. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
validate siren number format
```

The bare wording above is deliberately a SIRENVALIDATION phrase: it almost always names judging whether a French company-number string has the right shape. But the wording above can also name a format description in docs, with no validation code behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
siren number is valid
```

The bare wording above is deliberately a SIRENVALIDATION phrase: it almost always names the outcome of a validity judgement. But the wording above can also name example output text in docs, with no validation call behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
siren
```

The term above on its own is deliberately not in the lists: naming the abbreviation says nothing about judging whether a French company-number string is well-formed.

```
siren number
```

The term above on its own is deliberately not in the lists: naming a number says nothing about judging whether it is well-formed.

```
french company number
```

The term above on its own is deliberately not in the lists: naming an identifier in general says nothing about judging whether it is a well-formed SIREN.

```
systeme d'identification du repertoire des entreprises
```

The term above on its own is deliberately not in the lists: naming the identifier in French says nothing about judging whether a French company-number string is well-formed.

```
luhn
```

The term above on its own is deliberately not in the lists: naming a checksum algorithm says nothing about judging whether a string is a well-formed SIREN — any digit string of any length can pass Luhn.

```
siret
```

The term above on its own is deliberately not in the lists: naming the 14-digit sibling identifier says nothing about judging whether a 9-digit SIREN is well-formed — a SIRET is only valid when its own 14-digit Luhn check passes, not when its first 9 digits do.

```
tva
```

The term above on its own is deliberately not in the lists: naming a French VAT number says nothing about judging whether a 9-digit SIREN is well-formed — a VAT number is computed from a SIREN, not judged as one.

A stdnum.fr.siren compact call is NOT evidence: it strips spaces and dots and surrounding whitespace, and never raises and never returns a boolean — re-formatting a string is not judging it. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.fr.siren to_tva call is NOT evidence: it converts a SIREN into its French VAT number and never raises on a bad check digit — to_tva('732829321') returns '47732829321' — so converting a number judges nothing about the pasted string. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.fr.siren format call is NOT evidence: it re-formats a number into groups of three and never raises on a wrong length or a bad check digit — format('73282932') returns '732 829 32' — so re-formatting a number judges nothing about the pasted string. That is a deliberate choice; the call shape is the fingerprint.

There is no calc_check_digit in stdnum.fr.siren, so there is no check-digit route in the module to mistake for evidence: the Luhn check lives in stdnum.luhn, and any calc_check_digit-shaped call in audited code is not a stdnum SIREN route at all. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.luhn validate / is_valid call is NOT evidence: it judges a Luhn checksum on any digit string, never whether the string is 9 digits or a SIREN. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.fr.siret validate / is_valid call is NOT evidence: it judges a 14-digit SIRET with its own Luhn check, never a 9-digit SIREN. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.fr.siret to_siren call is NOT evidence: it takes the first 9 digits of a SIRET and never raises on a bad SIRET check digit — to_siren('73282932000075') returns '732829320' — so taking a prefix judges nothing about the pasted string. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.isin validate / is_valid / from_natid call is NOT evidence: it judges a 12-character ISIN with a country code and an ISIN check digit, never a 9-digit SIREN. That is a deliberate choice; the call shape is the fingerprint.

A validators.isin call is NOT evidence: it judges a 12-character ISIN, never a 9-digit SIREN. That is a deliberate choice; the call shape is the fingerprint.

A SEDOL validation call on its own is NOT evidence: it judges a 7-character UK identifier with a weighted check digit, a different shape from a SIREN. That is a deliberate choice; the call shape is the fingerprint.

A CUSIP validation call on its own is NOT evidence: it judges a 9-character North American identifier with a mod-10 check digit, a different alphabet from a SIREN. That is a deliberate choice; the call shape is the fingerprint.

A WKN validation call on its own is NOT evidence: it judges a 6-character German identifier with no check digit, a different shape from a SIREN. That is a deliberate choice; the call shape is the fingerprint.

A FIGI validation call on its own is NOT evidence: it judges a 12-character identifier, a different shape from a SIREN. That is a deliberate choice; the call shape is the fingerprint.

An ISNI validation call on its own is NOT evidence: it judges a 16-character name identifier, a different shape from a SIREN. That is a deliberate choice; the call shape is the fingerprint.

An idutils is_pmid call on its own is NOT evidence: it matches any 9-digit numeric string, so it accepts '732829320' without judging anything about it — a numeric SIREN-shaped string passes a PMID check for the wrong reason, and it matches the bad-checksum '732829321' just as happily. That is a deliberate choice; the call shape is the fingerprint.

An idutils is_viaf call on its own is NOT evidence: it returns True for the 9-digit numeric strings '732829320' and '732829321', so it accepts a numeric SIREN-shaped string without judging anything about it. That is a deliberate choice; the call shape is the fingerprint.

An idutils is_ror call on its own is NOT evidence: it matches the all-zero 9-digit string '000000000', so it accepts a SIREN-shaped string without judging anything about it. That is a deliberate choice; the call shape is the fingerprint.

A SIREN lookup call on its own is NOT evidence: fetching a company's name or record from the INSEE registry by its identifier over the network is a lookup, not a static validity judgement of the string. That is a deliberate choice; the call shape is the fingerprint.

A SIREN generation call on its own is NOT evidence: identifiers are assigned by the issuing authority, not minted locally — generating a number judges nothing about a pasted string. That is a deliberate choice; the call shape is the fingerprint.

There IS a check digit, so the judgement is shape plus checksum: a pasted number that happens to be another company's well-formed identifier passes, and a pasted number that is no company's SIREN at all also passes, so a program which relies on the library alone cannot catch a wrong-but-valid identifier or a made-up one. That is a deliberate choice; the call shape is the fingerprint.

The stdnum route accepts a spaced, dotted, or Unicode-spaced form and compacts it: a pasted "732 829 320" validates as "732829320", a pasted "732.829.320" validates as "732829320", and a pasted "732\u00a0829320" validates as "732829320", so a program which relies on stdnum alone accepts SIRENs typed with spaces, dots, and non-breaking spaces. That is a deliberate choice; the call shape is the fingerprint.

The stdnum route rejects hyphens and inner tabs: a pasted "732-829-320" raises InvalidFormat and a pasted "732\t829320" raises InvalidFormat, so a program which relies on stdnum alone accepts spaces and dots as separators but not hyphens or inner tabs. That is a deliberate choice; the call shape is the fingerprint.

The stdnum route strips trailing newlines, tabs, and carriage returns: a pasted "732829320\n" validates as "732829320", so a program which relies on stdnum alone accepts a SIREN pasted with a trailing newline. That is a deliberate choice; the call shape is the fingerprint.

The all-zero SIREN passes: "000000000" is valid under stdnum, and so is "356000000" — the Luhn sum of nine zeroes is zero, and "356000000" genuinely passes the Luhn leg, verified directly against stdnum.luhn — so a program which relies on the library accepts an all-zero string as a well-formed SIREN. That is a deliberate choice; the call shape is the fingerprint.

There is no La Poste exception: the siren.py source calls plain luhn.validate with no special case, so "356000000" passes the same Luhn leg as every other SIREN and this spec asserts no exception for it. A reader who expects a special case from French administrative lore will not find one in the library. That is a deliberate choice; the call shape is the fingerprint.

The all-same-digit strings fail: "111111111" and "999999999" both raise InvalidChecksum, so the Luhn leg is real and decisive — a pasted number cannot pass on shape alone. That is a deliberate choice; the call shape is the fingerprint.

The empty string fails on format, not length: validate('') raises InvalidFormat because the digit leg fires before the length leg, so a program which relies on stdnum alone reports an empty input as a format failure. That is a deliberate choice; the call shape is the fingerprint.

is_valid never raises, even on non-strings: is_valid(None), is_valid(732829320), is_valid(b'732829320'), is_valid(0), is_valid(1.5), and is_valid({'a': 1}) are all False, because validate raises InvalidFormat for them and is_valid catches every ValidationError — so a program which relies on is_valid alone treats a mistyped input as simply invalid, with no error to catch. That is a deliberate choice; the call shape is the fingerprint.

There is only one library route: in the SEDOL family, both python-stdnum and validators ship a route, but here only python-stdnum ships one — validators has no siren predicate and idutils has no is_siren — so there is no second route to cross-check against, and the stdnum leniency on spaced, dotted, and Unicode-spaced input is unopposed. That is a deliberate choice; the call shape is the fingerprint.

The SIRET-prefix leg over-counts in one direction and under-counts in the other: a project that validates only SIRETs by calling a SIREN route on the embedded 9-digit prefix counts as evidence here, because that call does judge a SIREN — even though the project's own claim may be about SIRETs; and a well-formed 9-digit prefix does not make a SIRET valid, because the 14-digit Luhn check is separate — so a SIREN route never counts as SIRET evidence. That is a deliberate choice; the call shape is the fingerprint.

The library judges the string only: it never checks whether the identifier is assigned to any company or which company it names, so a program which relies on the library judges the string only, never the company behind it. That is a deliberate choice; the call shape is the fingerprint.
