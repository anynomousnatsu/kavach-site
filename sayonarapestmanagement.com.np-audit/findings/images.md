# Images

21 October 2026 ·25 pages and browser delivery. **Editorial score86/100**: alt context22/25; dimensions/stability16/25; modern/responsive formats25/25; asset delivery23/25. Presence checks do not guarantee every description is ideal.

- **129 image occurrences**, all with nonempty alt attributes. Some generic labels could describe their context more clearly; do not replace useful client-logo names with stuffed SEO phrases.
- **34 occurrences lack width/height**, all in the homepage client-logo carousel. Reserve dimensions/aspect ratio or appropriateCSS slots, then check stability. Measured CLS was low, so this is a medium/low preventive improvement, not a demonstrated severe shift.
- Responsive WebP delivery is present. The homepage CSS hero uses a smaller source on mobile. Existing gallery/credentials also use div background/thumbnail markup, so an img-only inventory understates real media coverage.
- **157 referenced internal assets returned200**, including delayed scripts, lazy logo files and certificate thumbnails. An absent currentSrc on an offscreen carousel slide is not proof the file is broken. Actual user input activates LiteSpeed and visible carousel items.
- About includes certificate/training/gallery assets. This audit does not authenticate them or infer they are absent. A stock-photo filename on the hero does not establish that every service picture is stock or that client relationships are false.

Actions: correct the clover service image/body mismatch with the content review; retain permissioned genuine service/credential media; add descriptive captions and source/context where useful; set logo dimensions without distorting marks. Validate visible carousel slides after actual interaction and compare CLS before/after. File-size changes should use browser-delivered bytes, not uncompressed originals alone.

Evidence: [inventory](../evidence/page-inventory.csv), [assets](../evidence/assets.json), [browser](../evidence/browser.json), [interaction checks](../evidence/focused-browser.json).
