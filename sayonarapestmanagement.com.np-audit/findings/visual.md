# Visual and mobile review

21 October 2026 · live Chrome. Homepage1920x1080,1366x768,768x1024,375x812; contact and cockroach-service mobile checks; real wheel input to initialize deferredJavaScript.

## Strengths

- The main headline and Services/Contact CTAs are visible on mobile and desktop. Brand/offer are readable at the tested widths.
- No horizontal **document** overflow: width375 onmobile and1920 ondesktop. Offscreen carousel slides can have offscreen geometry inside their clipped container; they are not evidence of horizontal page scrolling.
- Mobile menu opens after pointer activation and shows the main navigation and quote action.
- Service/contact forms and contact routes exist. No live enquiry or newsletter submission was made.

## Confirmed improvements

**Medium: make the mobile menu trigger a real named button.** The hamburger is `.nav-icon .elementor-icon` containing an aria-hidden SVG. Pointer activation opens the menu, but the trigger has no button role, accessible name, keyboard-tab semantics or state attributes in the inspected markup. Use a button with an accessible Menu label, appropriate expanded/controls state and keyboard operation. Validate touch, Tab/Enter/Space, focus visibility and close behaviour after the change. This is an accessibility/agent-use issue, not a claimed ranking penalty.

**Medium: label the location selector.** After actual interaction and JavaScript initialization, `select[name="ChooseLocation"]` still has no associated label, id or aria-label; its accessible name is empty. Add a visible/programmatic label with stable id/for association on every form instance. Placeholder option text is not a substitute. Check accessible names after the shared form template is updated.

**Medium: resolve Gallery navigation.** Both observed Gallery menu links have `href="#"`; no separate gallery page was discovered. If this should open a gallery or jump to one, implement and clearly name that action/destination; otherwise remove the placeholder. About already includes a document gallery, which must not be mistaken for absent credentials.

**Low: add a main landmark.** Raw pages and sampled accessibility trees lack a main landmark; wrap the actual primary content in a suitable main element/role after checking theme structure. See agentic findings. Do not claim the site is wholly inaccessible based on these specific checks.

## Animation and lazy loading

Initial raw counters read0 and client images use data-src. Real wheel interaction initializes LiteSpeed's delayed widgets: counters animate to100+,100%,7Days and1,000+, and visible carousel slides load. These are site-published claims, not independently verified business totals. Unvisited/offscreen slides remaining unloaded are not broken-asset evidence; all 157 checked fileURLs returned200.

Evidence: [mobile](../screenshots/mobile.png), [desktop](../screenshots/desktop.png), [open menu](../screenshots/mobile-menu.png), [contact](../screenshots/contact-direct-mobile.png), [pointer/accessible-label checks](../evidence/menu-check.json), [interacted accessibility tree](../evidence/contact-interacted-ax.json), [focused scroll checks](../evidence/focused-browser.json).
