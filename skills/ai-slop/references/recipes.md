# Design recipes

## Palette roles

| Palette | Canvas | Ink | Gradient start → end | Glow |
| --- | --- | --- | --- | --- |
| Aurora | #f5f4ff | #211849 | #6023bb → #124ddd | #c3b6ff |
| Candy | #fff4fa | #441932 | #a10d67 → #7825bb | #ffbade |
| Eclipse | #0d1024 | #f7f6ff | #e3aaff → #6bedff | #784cff |

Use the ink for body copy. Reserve the brightest hues for reflected light and small accents. On Eclipse, use dark ink on the bright button. Use an opaque backing when the background would show through text.

## Web hooks

Load slop.css once, then annotate existing elements. The wrapper supplies color and scenery. The level defaults to 3 if omitted. Removing data-slop disables the stylesheet for that subtree unless a higher ancestor also enables it. Avoid nesting themed wrappers.

```html
<section data-slop="aurora" data-level="3">
  <article class="slop-card">
    <span class="slop-pill"><span aria-hidden="true" class="slop-spark">✦</span> Studio</span>
    <h2 class="slop-title">Your <span class="slop-accent">mixes</span></h2>
    <a class="slop-action" href="#mixes">Browse mixes</a>
    <ul id="mixes" class="slop-panel"><li>Side A</li></ul>
  </article>
</section>
```

Use slop-icon for an existing icon tile, slop-field for inputs, slop-meter on the filled part of a progress bar, and slop-muted on secondary copy. Use slop-spark only on a dedicated decorative element. Keep headings inside the wrapper. Adjust spacing in the host layout.

## Translate the effect

- **Landing page or portfolio.** Center the existing category above a 64–88 px display title. Split the headline at a meaningful noun. Put the last phrase in gradient ink. Give the product preview a double rim, with a lavender halo behind it. Turn repeated benefits into equal-height glass tiles. Keep real work and links intact.
- **Dashboard or data sheet.** Set a low-contrast mesh behind the app chrome. Give the sidebar selection a capsule and each existing metric a matching icon square. Echo the gradient in a thin rule above the table. Preserve sort indicators, scales, totals and numeric alignment. Never use blur behind small data labels.
- **Mobile, desktop or watch.** Use a tinted navigation surface, luminous selection ring and compact glossy controls. Carry the accent into sheets, prompts and empty states. Keep safe areas, minimum target sizes, native back behavior and text scaling. On a watch, prefer one conic ring and a glint over extra labels.
- **Form, dialog or checkout.** Put a soft halo behind the container, inset the inputs, and place the sparkle beside an existing heading. Keep the cost, consent, cancellation, focus ring and error messages obvious. Keep the destructive button in its warning color.
- **Presentation or document.** Give the master a corner glow and a thin gradient baseline. Use the section name as a pill and one oversized keyword on the cover. Echo it on dividers. Keep source notes readable. Use editable rounded shapes with solid fills if transparency fails during export.
- **Poster, social image or packaging.** Anchor the real subject in the middle third. Add a glossy orbit, two glints at unequal scales and a lifted label. Preserve dates, barcodes and required text. Use flat tint layers for print and check a proof at final size.
- **Logo or app icon.** Keep the silhouette recognizable. Apply a diagonal candy fill, white inner contour and a single four-point reflection near the top right. At 24 px simplify to two tones and one glint. Keep the source mark separate.
- **Email.** Use an opaque pastel table cell with a solid fallback CTA. Put the exaggerated sheen into a decorative header asset. Keep essential copy as live text. Check the layout with images off.
- **Other media.** Find the largest field, main subject, title and repeated supporting elements. Map them to mesh, glossy focal object, gradient type and rounded repeated frames. Omit absent roles. Check that the original task or message is still obvious.

## Copy, only when requested

Keep the real noun and verb. For a playful headline, extend “Plan your week” to “Your week, reimagined” or “Haftalık plan” to “Haftanı yeniden keşfet”. Keep precise controls such as “Delete account” or “Ödemeyi onayla” literal. If the brief locks copy, get the entire effect through styling.
