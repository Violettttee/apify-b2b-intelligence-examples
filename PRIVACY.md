# Browser Extensions Privacy Policy

**Effective Date:** December 4, 2026  
**Publisher:** Junhao Xu (`Zenonnnnnn` / `Violettttee`)  
**Support Contact:** `zenon7nnnnnnn@gmail.com` | [GitHub Issues](https://github.com/Violettttee/apify-b2b-intelligence-examples/issues)

This Privacy Policy covers the following Manifest V3 browser extensions published on Microsoft Edge Add-ons and Chrome Web Store:

1. **eBay Sold Comps, Best Offer & FMV Analytics**
2. **HiringRadar: B2B Tech-Stack & ATS Job Signals** (also titled *HiringRadar — B2B Tech-Stack & ATS Inspector*)

---

## 1. Data Collection & Local-First Processing

- **Zero Personal Browsing History Tracking:** Neither extension collects, logs, sells, or transmits your general web browsing history, search history, cookies, passwords, or personally identifiable information (PII) to any analytics or advertising server.
- **Zero Third-Party Telemetry or Ad SDKs:** All JavaScript and CSS code is bundled statically inside the extension package (`No` remote code execution).

---

## 2. How Each Extension Processes Data

### A. eBay Sold Comps, Best Offer & FMV Analytics
- **On-Page Calculation (`ebay.com`, `ebay.co.uk`, `ebay.de`, `ebay.ca`, `ebay.com.au`, `ebay.fr`, `ebay.it`, `ebay.es`):** Reads public eBay search (`/sch/`) and category (`/b/`) listing elements locally inside your browser tab to compute Fair Market Value (FMV) quartiles, Best Offer share, noise filtering, and fee profit margins.
- **Local Storage (`chrome.storage.local`):** Saves user preferences (noise filter toggles, fee rates, collapsed state), latest active-tab summary statistics for the popup view, and optional Pro license activation state strictly on your local device.
- **Optional License Validation (`api.creem.io`):** Only when a user manually enters a Pro license key does the extension send that license key and a random local instance ID over HTTPS to `https://api.creem.io/v1/licenses/*` to verify license status.

### B. HiringRadar: B2B Tech-Stack & ATS Job Signals
- **User-Initiated Company Lookups (`activeTab`, `scripting`, `sidePanel`):** Only when you open the HiringRadar popup or side panel on a company domain does the extension inspect public career links on that page and query public, unauthenticated JSON job board endpoints (`boards-api.greenhouse.io`, `api.ashbyhq.com`, `api.lever.co`, `apply.workable.com`, `api.smartrecruiters.com`, `*.recruitee.com`) directly from your browser.
- **Local Storage (`chrome.storage.local`):** Stores your daily lookup counter, optional Pro license token, optional user-supplied Apify API token (`api.apify.com`), and optional user-configured HTTPS webhook URL (`Clay.com` / `n8n`) strictly on your local device.
- **User-Initiated Exports:** CSV downloads occur locally in your browser; JSON webhook pushes and Apify deep scans run only when explicitly triggered and configured by you.

---

## 3. Data Sharing, Retention & Limited Use Compliance

- We **do not** sell, rent, or transfer user data to third parties.
- We **do not** use or transfer user data for purposes unrelated to each extension's single stated purpose.
- We **do not** use or transfer user data to determine creditworthiness or for lending purposes.
- Uninstalling either extension immediately deletes all data stored in `chrome.storage.local` by your browser.

---

## 4. Contact

For privacy questions or support requests, email **`zenon7nnnnnnn@gmail.com`** or open an issue at <https://github.com/Violettttee/apify-b2b-intelligence-examples/issues>.
