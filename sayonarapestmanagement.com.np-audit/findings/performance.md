# Performance

21 October 2026 · Chrome 155.0.8059.85, fresh contexts, cache disabled, device scale 1.

**Performance/CWV is unscored.** PSI API requests returned429 in both strategies. No CrUX, field INP, Lighthouse score or sitewide CWV pass was obtained.

| Test | LCP | CLS | Scope |
|---|---:|---:|---|
| Homepage1920x1080, normal network | 0.836s | 0.0013 | One local load |
| Homepage375x812, normal network | 2.144s | 0 | One local load |
| Homepage mobile throttled1 | 2.140s | 0.0019 | Configured1.6Mbps down,0.75Mbps up,150ms latency,4xCPU slowdown |
| Homepage mobile throttled2 | 1.324s | 0.0019 | Same settings/new context |
| Homepage mobile throttled3 | 1.108s | 0.0019 | Same settings/new context |
| Contact alias→contact-us mobile | 3.684s | 0.0021 | Includes a redirect; not comparable with direct homepage |

Throttled homepage medianLCP 1.324 s. Normal/throttled ordering varies with server/network/cache conditions; these small samples do not establish population performance. Largest homepage paint is the responsive CSS background photo. Field metrics require real-user p75 data. [Google/web.dev thresholds](https://web.dev/articles/defining-core-web-vitals-thresholds).

## Interaction-delayed JavaScript matters

LiteSpeed initially defers scripts until user input. Programmatic scrolling initially left counters at 0 and logos without loaded sources. After actual wheel input, counters animated to100+,100%,7Days and1,000+, and visible logo slides loaded. These are not confirmed zero-statistics or broken-image defects.

Initial-load measurements therefore do **not** cover the cost of activating all deferred widgets. The audit found roughly0.55–0.71MB uncompressed generated JavaScript bundle variants in asset responses; browsers may receive compressed transfers, and different pages use different bundles. Do not add these sizes together as the payload of one page. Profile the first menu/form/scroll interaction with a trace before assigning blame or changing optimizers.

## Actions

- **Medium, measurement:** obtain GSC/CrUX or appropriate real-user LCP/INP/CLS data; record dates and coverage. If traffic is insufficient, keep that limitation explicit and use repeated labelled lab diagnostics.
- **Medium, investigation:** test first-interaction latency on lower-end devices with the current LiteSpeed configuration. Validate menu, popup, select and form behaviour after optimization changes; no live enquiry was submitted here. Success is repeatable interaction improvement without broken widgets, not simply a smaller initial waterfall.
- **Low:** investigate contact route/server latency only if repeated direct-page/field measurements confirm a problem. The single redirect-inclusive sample is not enough to diagnose hosting failure.

Evidence: [browser measurements](../evidence/browser.json), [interaction/scroll checks](../evidence/focused-browser.json), [asset responses](../evidence/assets.json), [PSI mobile](../evidence/psi-mobile.json), [PSI desktop](../evidence/psi-desktop.json).
