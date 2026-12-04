# Clay.com HTTP API Enrichment Playbooks (Copy-Paste Recipes)

Enrich any Clay.com account or lead table directly using Clay's native **HTTP API** column—no middleware required. Every recipe below calls Apify's synchronous `run-sync-get-dataset-items` endpoint and returns **1 deterministic enrichment object per company** (`[0]`) so you can map child properties straight into Clay columns.

---

## Prerequisites (1 Minute)

1. Grab your Apify API token from **[Apify Console -> Settings -> Integrations](https://console.apify.com/settings/integrations)**.
2. In your Clay table, ensure you have a normalized company domain column (e.g. `/domain` containing values like `stripe.com`) or legal company name column (`/company_name`).
3. Click **+ Add Column -> Add Enrichment -> HTTP API**.
4. In **Run Settings -> Only run if**, add a guard so empty rows never fire:
   - Formula: `!!{{domain}}` (or `!!{{company_name}}` for Recipe 3).

---

## Recipe 1: Multi-ATS Hiring Signals & Tech Stack (`1-Row-Per-Company`)
**Actor:** [`Zenonnnnnn/multi-ats-hiring-signals`](https://apify.com/Zenonnnnnn/multi-ats-hiring-signals)  
**Covers:** Greenhouse, Ashby, Lever, SmartRecruiters, Workable, Recruitee & Personio with automatic career-page discovery from bare company domains.

### Clay HTTP API Column Settings
- **Method:** `POST`
- **Endpoint:**
  ```text
  https://api.apify.com/v2/acts/Zenonnnnnn~multi-ats-hiring-signals/run-sync-get-dataset-items?timeout=90
  ```
- **Headers:**
  | Key | Value |
  | :--- | :--- |
  | `Authorization` | `Bearer <YOUR_APIFY_TOKEN>` |
  | `Content-Type` | `application/json` |

- **Body (JSON — replace `/domain` with your Clay domain column token):**
  ```json
  {
    "companies": [
      "/domain"
    ],
    "outputMode": "company_signals",
    "roleKeywords": [
      "AI",
      "Security",
      "Data",
      "RevOps"
    ],
    "excludeKeywords": [
      "Intern",
      "Campus"
    ],
    "postedWithinDays": 45,
    "maxJobsPerCompany": 150,
    "includeDescriptionText": false
  }
  ```

- **Field Paths to Return (Clay Child Columns):**
  - `0.isHiring` -> Active Hiring Boolean (`true` / `false`)
  - `0.atsPlatform` -> Detected ATS (`ashby`, `greenhouse`, `lever`, etc.)
  - `0.totalOpenRoles` -> Total Open Headcount
  - `0.matchedOpenRoles` -> Open Target ICP Roles
  - `0.buyingIntentSignals` -> GTM Intent Signals (`ai_transformation`, `security_compliance`, `revops_scaling`, etc.)
  - `0.salaryBenchmarkMax.maxAnnual` -> Peak Disclosed Annual Salary
  - `0.companyTechStack` -> Verified JD Tech Stack Dictionary
  - `0.topRecentRoles.0.title` -> Top Matched Role Title
  - `0.topRecentRoles.0.jobUrl` -> Direct Proof Link for Cold Email

---

## Recipe 2: Fortune 2000 Workday & Enterprise IT Migration Signals
**Actor:** [`Zenonnnnnn/enterprise-workday-migration-signals`](https://apify.com/Zenonnnnnn/enterprise-workday-migration-signals)  
**Covers:** Workday CXS (`*.myworkdayjobs.com`), Pinpoint, BambooHR, BreezyHR, Teamtailor, JazzHR, Jobvite, Rippling & Oracle Recruiting Cloud. Detects Legacy-to-Modern tech migrations (e.g., SAP ECC -> S/4HANA, Teradata/Informatica -> Snowflake/dbt, Legacy Mainframe -> AWS/Azure) and generates a ready-to-send `sdrOutreachHook`.

### Clay HTTP API Column Settings
- **Method:** `POST`
- **Endpoint:**
  ```text
  https://api.apify.com/v2/acts/Zenonnnnnn~enterprise-workday-migration-signals/run-sync-get-dataset-items?timeout=120
  ```
- **Headers:**
  | Key | Value |
  | :--- | :--- |
  | `Authorization` | `Bearer <YOUR_APIFY_TOKEN>` |
  | `Content-Type` | `application/json` |

- **Body (JSON — pass `/domain` or `/workday_career_url`):**
  ```json
  {
    "targets": [
      "/domain"
    ],
    "outputMode": "company_signals",
    "migrationCategories": [
      "DATA_WAREHOUSE_ETL_MIGRATION",
      "ERP_FINANCE_TRANSFORMATION",
      "SECURITY_SIEM_ZERO_TRUST",
      "CRM_REVOPS_CONSOLIDATION"
    ],
    "minMigrationConfidence": 40,
    "maxJobsPerCompany": 20,
    "scrubPii": true
  }
  ```

- **Field Paths to Return (Clay Child Columns):**
  - `0.atsPlatform` -> Enterprise ATS Platform (`workday`, `oracle_cloud`, `jobvite`, etc.)
  - `0.migrationJobCount` -> Open Migration Requisitions
  - `0.maxMigrationConfidenceScore` -> Peak Migration Intent Score (`0–100`)
  - `0.activeMigrationCategories` -> Active Transformation Initiatives
  - `0.legacyStackSummary` -> Detected Legacy Systems Being Replaced
  - `0.modernTargetStackSummary` -> Target Cloud / Modern Vendors
  - `0.estimatedEngineeringSpendUsd` -> Est. Hiring Payroll Spend (USD)
  - `0.sdrOutreachHook` -> Ready-to-Send Personalized Cold Email Icebreaker

---

## Recipe 3: Global KYB Entity Verification, GLEIF LEI Ownership Tree & EU VAT
**Actor:** [`Zenonnnnnn/global-kyb-new-incorporations-api`](https://apify.com/Zenonnnnnn/global-kyb-new-incorporations-api)  
**Covers:** GLEIF Global LEI Index (with direct & ultimate parent resolution), France INSEE SIRENE, Norway Brreg, Czech ARES, European Commission VIES VAT live validation, SEC EDGAR Form D, NY/CO Secretary of State, and optional UK Companies House.

### Clay HTTP API Column Settings
- **Method:** `POST`
- **Endpoint:**
  ```text
  https://api.apify.com/v2/acts/Zenonnnnnn~global-kyb-new-incorporations-api/run-sync-get-dataset-items?timeout=90
  ```
- **Headers:**
  | Key | Value |
  | :--- | :--- |
  | `Authorization` | `Bearer <YOUR_APIFY_TOKEN>` |
  | `Content-Type` | `application/json` |

- **Body (JSON — pass `/company_name`, `/lei`, or `/vat_number`):**
  ```json
  {
    "mode": "kyb_search",
    "queries": [
      "/company_name"
    ],
    "jurisdictions": [
      "GLOBAL_LEI",
      "FR",
      "NO",
      "CZ",
      "EU_VIES",
      "US_SEC",
      "US_NY"
    ],
    "resolveOwnershipTree": true,
    "validateEuVatVies": true,
    "maxResults": 3
  }
  ```

- **Field Paths to Return (Clay Child Columns):**
  - `0.legalName` -> Verified Official Legal Name
  - `0.jurisdiction` -> ISO Jurisdiction Code
  - `0.sourceRegistry` -> Authoritative Registry Source
  - `0.primaryIdentifier` -> Official LEI / SIREN / Orgnr / CIK
  - `0.identifierChecksumValid` -> Deterministic Mod-97 / Luhn / Mod-11 Checksum Valid
  - `0.derivedEuVatId` -> Derived or Confirmed EU/EEA VAT Number
  - `0.viesValidation.isValid` -> Live EC VIES VAT Active Status
  - `0.entityStatus` -> Entity Status (`ACTIVE`, `ISSUED`, etc.)
  - `0.ownershipTree.ultimateParent.legalName` -> Ultimate Corporate Parent Name
  - `0.registryUrl` -> Official Audit Trail URL

---

## Recipe 4: Protocol-Verified DNS Technographics, Minimum SaaS Spend & DMARC Risk
**Actor:** [`Zenonnnnnn/verified-dns-technographics-spend`](https://apify.com/Zenonnnnnn/verified-dns-technographics-spend)  
**Covers:** Zero-false-positive verification of 140+ enterprise SaaS tools via cryptographic DNS TXT, SPF (`1-hop` recursive), MX, DMARC, curated SaaS CNAME subdomains, and HTTP/2 script origins—plus exact `Decimal` minimum annual SaaS spend floors and MSP email-spoofing vulnerability flags.

### Clay HTTP API Column Settings
- **Method:** `POST`
- **Endpoint:**
  ```text
  https://api.apify.com/v2/acts/Zenonnnnnn~verified-dns-technographics-spend/run-sync-get-dataset-items?timeout=60
  ```
- **Headers:**
  | Key | Value |
  | :--- | :--- |
  | `Authorization` | `Bearer <YOUR_APIFY_TOKEN>` |
  | `Content-Type` | `application/json` |

- **Body (JSON — pass `/domain`):**
  ```json
  {
    "domains": [
      "/domain"
    ],
    "enableSubdomainProbes": true,
    "enableHomepageFetch": true,
    "enableSpfRecursiveLookup": true,
    "minAnnualSpendUsd": 0
  }
  ```

- **Field Paths to Return (Clay Child Columns):**
  - `0.budgetCapacityTier` -> Software Spend Tier (`ENTERPRISE_100K_PLUS`, `UPPER_MID_MARKET_30K_PLUS`, `SMB_GROWTH_5K_PLUS`, `BOOTSTRAPPED_LEAN`)
  - `0.verifiedMinAnnualSpendUsd` -> Verified Minimum Annual SaaS Spend Floor (USD)
  - `0.verifiedToolCount` -> Protocol-Verified Vendor Count
  - `0.primaryEmailProvider` -> MX Email Infrastructure (`Google Workspace`, `Microsoft 365`, `Proofpoint`, `Mimecast`)
  - `0.primaryCdnWaf` -> Edge CDN / WAF (`Cloudflare`, `AWS CloudFront`, `Fastly`, `Akamai`)
  - `0.mspSpoofingOpportunity` -> DMARC Missing or `p=none` Spoofing Vulnerability (`true` / `false`)
  - `0.verifiedVendorNames` -> Verified Enterprise SaaS Stack Array
  - `0.revopsSalesInsight` -> Ready-to-Use RevOps / MSP Sales Brief

---

## Pro Waterfall Architecture in Clay (Lowest Cost -> Highest Intent)

To maximize outbound reply rates while keeping enrichment spend tiny across 10,000+ account rows:

1. **Step 1 — Budget & Stack Gate (`Recipe 4: verified-dns-technographics-spend`)**: Run on all `/domain` rows first. Filter for `budgetCapacityTier != "BOOTSTRAPPED_LEAN"` (or `mspSpoofingOpportunity == true` for security/MSP offers).
2. **Step 2 — Growth & Tech Hiring Waterfall (`Recipe 1: multi-ats-hiring-signals`)**: Run **only if** Step 1 passed. Captures companies on Greenhouse, Ashby, Lever, SmartRecruiters, Workable, Recruitee, or Personio.
3. **Step 3 — Enterprise Workday Fallback (`Recipe 2: enterprise-workday-migration-signals`)**: Run **only if** Step 1 passed AND `{{multi_ats_atsPlatform}}` is empty—catching Fortune 2000 accounts on Workday CXS, Oracle Cloud, or Rippling and extracting `sdrOutreachHook`.
4. **Step 4 — Pre-Contract KYB & Parent Rollup (`Recipe 3: global-kyb-new-incorporations-api`)**: Run on qualified SQLs to verify legal entity status, EU VAT IDs, and GLEIF ultimate parent ownership before pushing to HubSpot / Salesforce!
