# Visual and mobile review

Audit date: 21 October 2026 (Asia/Katmandu). Live Chrome screenshots and DOM geometry; homepage at 1920x1080, 1366x768, 768x1024 and 375x812, plus contact at 375x812.

## Verified results

- Homepage and mobile contact H1 are visible in the first viewport; the intended sector/location is clear.
- No horizontal document overflow at any tested width. The intentionally offscreen keyboard skip link is not a layout defect.
- Mobile sticky WhatsApp and Call Now links remain visible at 375x812. On the contact page the WhatsApp CTA is also visible above the sticky strip.
- Mobile Menu button changes aria-expanded from false to true after activation; open-menu screenshot saved. Desktop has a visible Contact Us link.
- Body copy is readable without zooming; core introduction is about 17 px. Menu is 44 px high; sticky contact links are 56 px high.
- No broken initial above-the-fold image or JavaScript exception observed. Lazy images outside the viewport are not classified as broken merely because they are not loaded yet. Asset verification returned HTTP 200 for all 40 sampled internal asset/PDF/font URLs.

## Low-priority conversion hypothesis

The mobile homepage intro leads to pricing, a specimen record and the illustration; the main quote form is farther down. The always-visible call/WhatsApp controls already provide a conversion path. A short **Request a quote** link immediately after the introduction may help buyers who prefer the form. Treat this as a conversion experiment, not a confirmed ranking factor or a broken CTA.

Dependency: establish quote-link/qualified-enquiry measurement first. Validate that the added link improves form starts or qualified enquiries without reducing calls/WhatsApp enquiries. Do not submit real enquiries during testing.

Evidence: [mobile](../screenshots/mobile.png), [desktop](../screenshots/desktop.png), [contact mobile](../screenshots/contact-mobile.png), [open mobile menu](../screenshots/mobile-menu.png), [browser results](../evidence/browser.json).
