# Pet-sitting P0 SEO, indexing, and GA4 execution report

**Date:** 24 November 2026  
**Scope:** Existing RU, EN, and SR pet-sitting pages on getmanov.com. This private workspace report contains account-specific evidence; none of it was published to the site.  
**Production commit:** 37b3618 fix(pet-sitting): track accepted enquiries safely

## Executive result

- No confirmed technical indexing defect was found. All 27 localized cluster URLs are live, self-canonical, indexable, connected by reciprocal hreflang, present in the current sitemap, and linked in server-rendered HTML. The observed pattern best fits delayed discovery/crawl prioritization and Search Console reporting lag.
- The obsolete failed /sitemap.xml submission was removed. The current sitemap-index.xml was resubmitted successfully; the active child sitemap remains successful.
- Google Search Console accepted 11 indexing requests. A twelfth request, for the RU cat-alone guide, was refused because the daily quota was exhausted. Requests are crawl-queue submissions, not indexing guarantees.
- The production fix separates submission attempts from accepted enquiries and tracks Telegram, WhatsApp, and Viber link clicks with a shared privacy-safe event. Both accepted-enquiry events are configured as GA4 key events.
- GA4 now has a private exploration with a conversion-event view and a pet-sitting landing-page/session-source view. In the 27 October–23 November 2026 range, the latter shows 31 pet-sitting sessions, including 2 attributed to chatgpt.com / ai-assistant on the EN home-visits page. This is referral attribution only; it does not measure all AI recommendations.
- npm run verify passed and commit 37b3618 is pushed to origin/main. Production returned HTTP 200 and served the deployed JavaScript asset matching the verified local build.

## Discovery and indexing diagnosis

### Technical checks

The production review found:

- All 27 RU/EN/SR pet-sitting sitemap URLs returned HTTP 200, with canonical URLs matching their deployed paths.
- Pages are indexable: no page-level noindex and no X-Robots-Tag exclusion was found.
- The current robots file points to the active sitemap index.
- Reciprocal localized hreflang and server-rendered page content are present.
- Important localized cross-links are ordinary crawlable HTML anchors, including links from existing boarding/service pages and support articles to related money pages.
- RU home-visits passed the GSC live test on 24 November: “URL is available to Google” and “Page can be indexed.” No separate live-test result was captured for EN or SR; their indexing-request flows were accepted.

### Diagnosis

No confirmed technical defect explains the delayed crawl. At the time of these checks, the most plausible explanation was discovery/crawl prioritization for recently added localized pages, combined with GSC status lag. The previous RCA also showed the active child sitemap’s last-read date was 14 November; after resubmission, GSC confirmed the current sitemap submission. The available evidence does not establish that delayed sitemap reading is the only cause.

## Sitemap and Search Console actions

- Removed the obsolete failed https://getmanov.com/sitemap.xml submission from Search Console.
- Resubmitted https://getmanov.com/sitemap-index.xml using the full URL. GSC reported “Sitemap submitted successfully.”
- The active sitemap-0.xml entry remained **Success**, last read **14 November 2026**, with **56 discovered pages**.
- The current sitemap-index.xml entry remained **Success**, last read **14 June 2026**, with **56 discovered pages**. GSC’s submitted-sitemap page did not yet show a refreshed last-read date for the new submission.
- The 27 pet-sitting URLs below were inventoried from the current child sitemap. The larger discovered-page count includes other site sections.

### URL Inspection snapshot

These are the latest observed GSC indexing statuses during the 24 November review. Statuses may change as Google processes the sitemap and crawl queue.

| Locale | URL path | GSC indexing status at review |
|---|---|---|
| EN | /en/novi-sad/pet-sitting/ | Indexed |
| EN | /en/novi-sad/pet-sitting/can-cat-stay-alone-for-a-week/ | Discovered – currently not indexed |
| EN | /en/novi-sad/pet-sitting/cats/ | Indexed |
| EN | /en/novi-sad/pet-sitting/dogs/ | Indexed |
| EN | /en/novi-sad/pet-sitting/home-visits/ | URL unknown to Google; live test was not separately captured |
| EN | /en/novi-sad/pet-sitting/pet-sitter-vs-boarding/ | Indexed |
| EN | /en/novi-sad/pet-sitting/prepare-cat-for-boarding/ | Indexed |
| EN | /en/novi-sad/pet-sitting/prepare-dog-for-boarding/ | URL unknown to Google |
| EN | /en/novi-sad/pet-sitting/prices/ | URL unknown to Google |
| RU | /ru/novi-sad/pet-sitting/ | Indexed |
| RU | /ru/novi-sad/pet-sitting/can-cat-stay-alone-for-a-week/ | Crawled – currently not indexed |
| RU | /ru/novi-sad/pet-sitting/cats/ | Indexed |
| RU | /ru/novi-sad/pet-sitting/dogs/ | Indexed |
| RU | /ru/novi-sad/pet-sitting/home-visits/ | URL unknown to Google; live test said available and indexable |
| RU | /ru/novi-sad/pet-sitting/pet-sitter-vs-boarding/ | Indexed |
| RU | /ru/novi-sad/pet-sitting/prepare-cat-for-boarding/ | Crawled – currently not indexed |
| RU | /ru/novi-sad/pet-sitting/prepare-dog-for-boarding/ | Crawled – currently not indexed |
| RU | /ru/novi-sad/pet-sitting/prices/ | URL unknown to Google |
| SR | /sr/novi-sad/pet-sitting/ | URL unknown to Google |
| SR | /sr/novi-sad/pet-sitting/can-cat-stay-alone-for-a-week/ | URL unknown to Google |
| SR | /sr/novi-sad/pet-sitting/cats/ | URL unknown to Google |
| SR | /sr/novi-sad/pet-sitting/dogs/ | URL unknown to Google |
| SR | /sr/novi-sad/pet-sitting/home-visits/ | URL unknown to Google |
| SR | /sr/novi-sad/pet-sitting/pet-sitter-vs-boarding/ | URL unknown to Google |
| SR | /sr/novi-sad/pet-sitting/prepare-cat-for-boarding/ | URL unknown to Google |
| SR | /sr/novi-sad/pet-sitting/prepare-dog-for-boarding/ | URL unknown to Google |
| SR | /sr/novi-sad/pet-sitting/prices/ | URL unknown to Google |

### Accepted indexing requests

GSC confirmed “URL was added to a priority crawl queue” for each of these 11 URLs:

1. RU home visits: /ru/novi-sad/pet-sitting/home-visits/
2. EN home visits: /en/novi-sad/pet-sitting/home-visits/
3. SR home visits: /sr/novi-sad/pet-sitting/home-visits/
4. SR main pet-sitting page: /sr/novi-sad/pet-sitting/
5. SR dog boarding: /sr/novi-sad/pet-sitting/dogs/
6. SR cat boarding: /sr/novi-sad/pet-sitting/cats/
7. RU pricing guide: /ru/novi-sad/pet-sitting/prices/
8. EN pricing guide: /en/novi-sad/pet-sitting/prices/
9. SR pricing guide: /sr/novi-sad/pet-sitting/prices/
10. EN cat-alone guide: /en/novi-sad/pet-sitting/can-cat-stay-alone-for-a-week/
11. EN prepare-dog guide: /en/novi-sad/pet-sitting/prepare-dog-for-boarding/

The RU cat-alone guide was the next eligible support URL. GSC refused that request with: “Quota exceeded — Sorry, we couldn't process this request because you've exceeded your daily quota. Please try submitting this again tomorrow.” No more requests were attempted after that warning. Not requested before quota reset: RU prepare-cat, RU prepare-dog, SR pet-sitter-vs-boarding, SR cat-alone, SR prepare-cat, and SR prepare-dog.

## Production analytics changes

### Event inventory and trigger rules

| Event | Meaning | Trigger |
|---|---|---|
| pet_sitting_enquiry_submit | Boarding enquiry attempt | User submits a valid boarding enquiry form |
| pet_sitting_enquiry_success | Accepted boarding enquiry | Backend responds successfully with { ok: true, accepted: true } |
| pet_sitting_enquiry_error | Boarding enquiry failure | Request fails or backend response is not accepted |
| home_visits_form_start | Home-visits form start | Visitor first interacts with the form |
| home_visits_form_submit | Home-visits submission attempt | Valid form is submitted, before the network result |
| home_visits_form_success | Accepted home-visits enquiry | Backend responds successfully with { ok: true, accepted: true } |
| pet_sitting_direct_contact_click | Messaging micro-conversion | Visitor clicks a pet-sitting Telegram, WhatsApp, or Viber link |

Attempt events remain available for funnel analysis. Success events do not fire for validation failures, network errors, HTTP/backend errors, unaccepted responses, or duplicate submissions. A messaging click is a micro-conversion and is not counted as a confirmed enquiry.

The shared messaging event carries only these non-personal parameters: source_page, locale, service_type, messaging_platform, and cta_location. It excludes destination URLs, CTA text, usernames, phone numbers, dates, comments, addresses, and coordinates. The production click handler was checked with RU Telegram, EN WhatsApp, and SR Viber links; their original link behavior remains intact.

GA4 automatic Enhanced Measurement outbound clicks was turned off so outbound messaging URLs and their query values are not automatically sent as click events. Page views and the other enabled enhanced measurements remain active.

### GA4 configuration

- Key events: pet_sitting_enquiry_success and home_visits_form_success.
- Event-scoped custom dimensions added without duplicates:
  - **Source page** → source_page
  - **Locale** → locale
  - **Service type** → service_type
  - **Messaging platform** → messaging_platform
  - **CTA location** → cta_location

The new success events had no recent stream data at configuration time; creating them as key events does not retroactively mark historical events. Current event-table rows show no key-event counts and custom dimensions are “(not set)” for the observed historical events, so production parameter population still needs a real post-deploy event and reporting delay. No test enquiry was sent to create artificial lead data.

## GA4 pet-sitting exploration

**Private exploration:** [Pet-sitting SEO and enquiries](https://analytics.google.com/analytics/web/?utm_source=OGB&utm_medium=app&authuser=0#/analysis/a273218419p383304139/edit/WdN6TttVSVa70GGA23Wf3g)

The exploration remains private; the Share control was not used.

- **Pet-sitting events by page:** filtered to page paths containing pet-sitting and the enquiry attempt/success, form-start, article-enquiry-start, and direct-messaging event names. Event count and key events are available, with dimensions for event name, source page, locale, service type, messaging platform, and CTA location.
- **Pet-sitting landing pages:** uses the GA4 landing-page dimension, session source/medium, and Sessions, filtered to landing paths containing pet-sitting. The table shows locale in the localized path prefix (/ru/, /en/, /sr/). The path-only Landing page option was unavailable in the picker, so GA4’s Landing page + query string dimension was used. The visible rows in this date range contained paths without query strings.
- Date range at review: **27 October–23 November 2026**. The pet-sitting landing-page view totaled **31 sessions**. It showed **2 chatgpt.com / ai-assistant sessions**, both on the EN home-visits page. Google organic sessions appear under google / organic by landing path. This reports sessions where GA4 attribution is available; it cannot capture all LLM recommendations or untagged visits.

## Verification and deployment

- npm run verify passed. It ran the production build and the repository’s existing link, analytics, calendar, enquiry, article, SEO, and pricing checks.
- git diff --check passed before commit.
- Existing enquiry checks confirmed that accepted responses trigger success; invalid JSON, backend/network failures, and non-accepted responses do not.
- Analytics checks confirmed the shared click event and exactly the five safe parameters on representative RU Telegram, EN WhatsApp, and SR Viber links.
- Production served HTTP 200 for the reviewed pages and a deployed JS asset matching the local build output. The new home-visits success event string was present in that deployed asset.
- Commit 37b3618 was pushed to origin/main. No routes, page titles/H1s, schema architecture, canonical/hreflang, boarding pages, or privacy protections were otherwise changed in this P0 pass.

## Remaining checkpoints

1. After the GSC daily quota resets, request indexing for the remaining eligible support URLs above, then recheck URL Inspection and sitemap last-read dates. Do not repeat requests for already indexed pages unless they change materially.
2. Recheck the 11 queued URLs over time; a queue entry does not guarantee crawling or indexing.
3. After a genuine enquiry is received, verify pet_sitting_enquiry_success or home_visits_form_success in GA4 DebugView/Realtime and confirm the safe event dimensions become populated. Do not submit a fake enquiry.
4. Continue using GSC and the private exploration to distinguish Google Search visibility, Google organic sessions, and attributed AI referrals. Do not treat referral attribution as a full LLM visibility measure.

