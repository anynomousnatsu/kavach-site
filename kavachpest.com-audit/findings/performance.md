# Performance

Audit date: 21 October 2026 (Asia/Katmandu). Scope: live homepage browser diagnostics plus mobile contact rendering.

**Performance score: not scored.** Google's PageSpeed API returned HTTP 429 for mobile and desktop; no Lighthouse, CrUX, GSC or field INP data was obtained. A local browser diagnostic does not establish a sitewide Core Web Vitals pass.

## Measured browser diagnostics

Chrome 155.0.8059.85, headless, fresh browser contexts, cache disabled, device scale factor 1. Desktop viewport 1920x1080; mobile 375x812. No external measurement-service score was substituted.

| Test | LCP | CLS | Notes |
|---|---:|---:|---|
| Desktop, normal connection | 0.736 s | 0.0013 | Single local run |
| Mobile, normal connection | 0.564 s | 0 | Single local run |
| Mobile, throttled run 1 | 2.196 s | 0 | 1.6 Mbps down, 0.75 Mbps up, 150 ms configured latency; 4x CPU slowdown |
| Mobile, throttled run 2 | 1.600 s | 0 | Same settings, new context |
| Mobile, throttled run 3 | 1.620 s | 0 | Same settings, new context |
| Contact, mobile normal | 0.396 s | 0 | Single local run |

Throttled mobile median LCP: **1.620 s**. These are synthetic observations from this machine, not a Lighthouse score, Nepal-user sample, 75th-percentile field metric or measured INP. There were zero recorded JavaScript page exceptions across eight browser visits. At normal CPU no long tasks were observed; throttled runs recorded long tasks, which would need a trace and interaction test before attributing them to site JavaScript or claiming an INP failure.

Initial resource-body transfer was approximately 383,562 bytes desktop and 235,262 bytes mobile, excluding the main HTML and excluding images not yet loaded. Four mobile font files total 160,236 bytes. Largest initial desktop image was the 79,954-byte responsive hero WebP; mobile hero was 37,852 bytes. CSS and site JavaScript were small compressed transfers. Do not use original JPEG/PNG fallback size as the modern browser's delivered size.

## Priorities

1. **Medium, measurement:** establish a CrUX/GSC or real-user baseline for LCP, INP and CLS before declaring a CWV pass or funding performance changes. Dependency: owner access/API availability. Validation: capture supported page/origin data and collection dates; if traffic is insufficient, use consent-appropriate real-user measurement and clearly labeled lab tests. Leading indicator: field p75 trends and quote completion, not just local load time.
2. **Low, optional:** profile font loading on representative low-end mobile devices if field data points to slow rendering. Four faces dominate initial mobile bytes; preserve needed Nepali coverage and design. Dependency: field or trace evidence. Failure check: defer the optimization if it does not improve repeatable rendering/interaction or causes font/layout regressions.

Evidence: [browser.json](../evidence/browser.json), [mobile PSI error](../evidence/psi-mobile.json), [desktop PSI error](../evidence/psi-desktop.json). Google defines the three metrics and p75 thresholds in [Core Web Vitals thresholds](https://web.dev/articles/defining-core-web-vitals-thresholds); see [Google's Search guidance](https://developers.google.com/search/docs/appearance/core-web-vitals).
