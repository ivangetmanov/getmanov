# Underlying exports and UI extracts

Prepared Dec 4, 2026 for the R1 Session Saver acquisition baseline. These are source captures and compact derived tables; interpretation is in the sibling `report.md`.

## Native GA4 CSV files

- `ga4_website_events_native.csv` — downloaded from Getmanov Marketing / Getmanov.com, property `383304139`; Events report; Nov 5–Dec 2 compared with Oct 8–Nov 4. Includes outbound `chrome_store_click` and `session_saver_cta_click` rows.
- `ga4_website_traffic_acquisition_native.csv` — downloaded from Getmanov Marketing / Getmanov.com, property `383304139`; Traffic acquisition with source/medium; Nov 5–Dec 2 compared with Oct 8–Nov 4.
- `ga4_store_acquisition_native.csv` — downloaded from Chrome Web Store developer properties / property `negkdfmbiophoipcalliiemalkghlidj`; Traffic acquisition; same windows.
- `ga4_store_events_native.csv` — downloaded from the same Store property; Events report; same windows. Includes page_view, session_start, first_visit, and install.

The exports are preserved byte-for-byte from the browser download, except for new descriptive filenames. They include the account/property and period headers. The Store GA4 property itself displayed a warning that filtering is on and data may be removed. Website GA4 prior-period source/medium rows sum to 380 versus the report total of 381; the one-session variance is left unassigned.

## Other CSVs

- `gsc_matched_sitewide.csv` — compact UI capture; impressions are rounded as displayed.
- `gsc_saver_pages.csv` — visible article URL row sums and product-page URL filter; article sums may be partial.
- `gsc_ai_summary.csv` and `gsc_ai_pages_28d.csv` — AI Search appearance UI totals and visible URL rows; no query dimension was available.
- `gsc_query_snapshot.csv` — visible example queries from a filtered Sep 3–Dec 2 Web view; not a matched 90-day period and not a complete query export.
- `ga4_website_channels_28d.csv`, `ga4_website_ai_referrals.csv`, `ga4_website_events_28d.csv`, `ga4_website_anomaly.csv`, and `ga4_store_channels_28d.csv` — compact tabulations from authenticated GA4 reports. Source and landing rows are kept separate if GA4 did not expose a join. The GA4 anomaly CSV records an Analytics-generated insight, not an independently verified cause.
- `ga4_install_velocity_release_windows.csv` — Store GA4 install event comparisons: matched 15-day windows around the public v2.65 date and matched 28-day windows around v2.67. The v2.67 baseline contains the v2.65 post window. Descriptive only.
- `indexing_recheck.csv` — ten article URLs submitted Nov 26 and read-only inspected Dec 4.
- `crawler_access.csv` — robots-permission and verified-visit classification; “not verified” means no request logs were available.

## Search Console export limitation

The native GSC export action was attempted once in the authenticated browser and returned a browser-side `ERR_BLOCKED_BY_CLIENT`. It was not retried. GSC rows here are UI-captured summaries. Do not treat rounded impression values, filtered page sums, or small query rows as complete raw exports. Country/device details did not reconcile, so no device/country split is inferred.

## Stable provenance

- Research date: 2026-12-04 (Europe/Belgrade context).
- GSC and GA4 latest report date: 2026-12-02.
- All periods are inclusive local report dates as shown in the authenticated UI.
- No raw identity, account email, authentication material, or customer-level record is included.
