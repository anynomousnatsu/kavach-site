# Changelog

## [0.1.10.1] - 2026-12-26

### Changed

- The pricing and services pages have clearer titles and descriptions for search results.
- Every blog page links to the home page with the words "pest control in Kathmandu".

## [0.1.10.0] - 2026-12-26

### Added

- Menus for services and for all 16 pests in the desktop header.
- Quick links to the four most common pests on the home page photo.
- A request panel that stays beside service, pest, guide and blog pages on larger screens.
- A photo of the pest on every pest page, in the pest list and on the matching blog posts.

### Changed

- New layout on every page: grey notice bar, white header, large openings, centred headings, pill buttons and a dark closing band with pest drawings.
- Text is set in Poppins.
- The generated photos are replaced by free stock photos. Sources are in `tools/PHOTO-CREDITS.md`.

## [0.1.9.0] - 2026-12-26

### Added

- A picture or drawing at the top of every service, pest and blog page, and a drawing for each of the 16 pests.
- Find your pest on the home page, with a link to each pest page.
- A list of sections at the start of every blog post, so readers can jump to the part they need.

### Changed

- Every page has a new look: notice bar, dark header with the phone number, larger opening section, numbered steps, clear lists for what to do and what to avoid, and a footer with every pest page.
- Text is set in Mukta. Sections are separated by space and thin lines instead of coloured boxes, photos have square corners, and the lime colour is kept for the main button.
- Photos are back. Large ones are labelled "Illustrative image", and the footer says no photo shows a client job.
- `tools/build_blog.py` builds blog pages in the new design.

## [0.1.8.0] - 2026-12-17

### Added

- Ten more blog posts: ants in the kitchen, house lizards, flies at home, insects in rice and flour, home remedies for pests, pest control before moving in, a restaurant kitchen pest checklist, what a hotel should do when a guest finds bed bugs, keeping snakes away and stopping pigeons on a balcony.
- Links to the matching post from the ant, lizard, fly, grain insect, snake, pigeon, restaurant, hotel and home pages.

### Changed

- Each blog post can carry its own publish date.

## [0.1.6.0] - 2026-12-16

### Added

- A pest control blog at /blog, with ten simple guides: cockroaches in the kitchen, signs of bed bugs, termite treatment before building, pest control cost, safety with kids and pets, how often to do pest control, mosquitoes and dengue, rats and mice, what to do before and after a visit, and how to choose a company.
- Blog in the main menu and the footer of every page, and links to the matching post from the cockroach, bed-bug, termite, rat, mosquito and pricing pages.
- `tools/build_blog.py` builds the blog pages, and `tools/check_blog_text.py` checks the writing rules: no dashes or semicolons, no stock AI phrases, about half points and half paragraphs, and an easy reading level.

## [0.1.5.0] - 2026-12-16

### Added

- A full page for each pest people in Nepal search for: rats and mice, termites, mosquitoes, ants, flies, house lizards, pigeons, snakes, spiders, centipedes and scorpions, wasps and hornets, ticks and fleas, silverfish, and grain insects.
- Find your pest from a list on the services page, with the Nepali names. Every English page links to it.
- Choose any of these pests on the English and Nepali quote forms.

### Changed

- The cockroach and bed-bug pages are rewritten in full, with signs, what to do first and common mistakes.

## [0.1.4.0] - 2026-12-16

### Added

- New image for shared links, showing the blank service record, with a Nepali version for the two Nepali pages.
- See the blank service record in the restaurant guide and an example station map in the warehouse guide.

### Changed

- Every page now uses the new design: About, cockroach and bed-bug treatment, the guides, privacy, the two Nepali pages, page-not-found and the WhatsApp page.
- The Nepali quote form needs only the type of place and its location, like the English one.
- The page-not-found page lists the pages people usually want.

### Removed

- The old stylesheet, its two fonts and the script code only the old design used.
- Wording about illustrative website pictures, because the pages no longer have any.

## [0.1.3.0] - 2026-12-16

### Added

- Ask for a quote from the home page with three questions, one of them optional.
- See where Kavach checks a kitchen and a guest room, and an example bait-station map, on the restaurant, hotel and warehouse pages.

### Changed

- The home, contact, pricing, services, restaurant, hotel and warehouse pages have a new, plainer design with larger text.
- The English quote form needs only the type of place and its location; everything else is optional.

### Removed

- Generated photos from the seven redesigned pages.

## [0.1.2.0] - 2026-12-15

### Added

- See how Kavach inspects a site before quoting: a free visit in person, photos or videos, or a guided video call.
- Choose a preferred inspection method in the English and Nepali quote forms.

### Changed

- Every price is now quoted after a site inspection, in English and Nepali.

### Removed

- The published restaurant starting price, from page copy, search descriptions and structured data.

## [0.1.1.0] - 2026-10-22

### Changed

- Compare recurring programme schedules and hotel inspection/treatment charges in labelled tables.
- Find service scope, quote requirements and records under clearer headings and focused fact lists.
- Read price commitments, visit times and exclusions with their conditions intact in English and Nepali.
- Review quote-message handling, session attribution and optional analytics as separate facts.

### Fixed

- Keep local audit reports and release artifacts outside the public static assets.

## [0.1.0.1] - 2026-10-12

### Fixed

- Give assistive readers a consistent service/footer heading outline without changing visual heading styles.
- Check heading-level jumps in the static site validation to prevent regressions.

## [0.1.0.0] - 2026-10-12

### Added

- Read commercial service information and request quotes in Nepali, with direct language navigation.
- Compare one-off cockroach and bed-bug treatment with recurring kitchen and hotel programmes.
- Use practical buyer guides for restaurant records, hotel assessments and dry-warehouse monitoring.
- Include city, request type and a broad enquiry-source clue in WhatsApp quote requests.
- Choose optional analytics consent when a real account is configured; GA4 remains disabled by default.

### Changed

- Clarified commercial service coverage, pricing, records and exclusions across Kathmandu, Lalitpur and Bhaktapur.
- Added accurate language/page metadata, contextual service links and the expanded sitemap.
- Reduced delivery overhead with licensed local fonts, combined CSS and responsive gallery images.

### Fixed

- Preserved quote prefill in the Nepali form, improved caption contrast and corrected heading order.
- Corrected desktop-header overflow and kept main content readable without JavaScript.
- Clarified that the legacy confirmation page cannot prove a WhatsApp message was received.

### Removed

- Retired FAQ rich-result markup; useful visible FAQ answers remain.
