---
name: ai-slop
description: "Deliberately ADD the stereotypical AI-generated look to a new or existing design. Use for explicit requests like 'slopify this', 'make it look AI-generated', 'AI slop ekle' or 'tasarımı yapay zekâ yapmış gibi göster'. Covers sites, apps, dashboards, UI components, graphics, print and slides. Skip cleanup, detection, critique, anti-slop requests and ordinary design work."
---

# AI Slop

Make the requested surface look as if a very enthusiastic AI website builder designed every inch. Execute the redesign in the user's medium. Keep your explanation brief and plain.

## Establish the target

1. Check direction before editing. For “remove AI slop”, “AI slop gibi görünmesin” or a comparison without an edit request, follow the user's actual intent and skip this transformation. For a before/after comparison, apply it only to the after version.
2. Identify the target boundary and inspect existing components, tokens, fonts, content, behaviors and relevant states. For a whole product, cover shared navigation, content, controls, dialogs, loading, empty and error states. For one component, confine all effects to it. Leave repository branding, documentation and unrelated surfaces alone unless named.
3. Keep the language, brand names, data, hierarchy of actions and functionality. Preserve exact wording unless rewriting is requested. Never invent ratings, customer logos, user counts, security claims, AI features, live indicators or functional-looking controls that do nothing.

## Dial it up

Choose one palette. Use Aurora by default, Candy for pastel requests, Eclipse for dark requests. Respect explicit color constraints by substituting the nearest brand colors in each role. See [recipes](references/recipes.md) for palettes, medium-specific layouts and example transformations.

Choose a level from the request. Each level includes the previous one.

- **1 · Light / Hafif.** Oversize the leading title, tighten its tracking, put a saturated gradient on one key phrase, and turn the primary action or focal label into a glowing capsule. Retain the original layout.
- **2 · Classic / Klasik.** Add a washed-out radial background, frosted panels with fine inside highlights, generous corner radii, and matching gradient icon tiles. Wrap existing categories in pills. Repeat the treatment across supporting content and controls.
- **3 · Full / Tam (default).** Push every visible layer. Add a faint grid under two opposing pools of light, an eyebrow with a four-point sparkle, an exaggerated display heading, nested glass cards and a second echo of the gradient in progress, dividers or icons. Use a short lift on hover and a restrained floating decoration where motion is appropriate. Make the cliché obvious at thumbnail size.

Use visual equivalents in the target medium. For a tiny icon, compress the effect into the silhouette, fill, rim and highlight. For dense data, decorate the frame while keeping values crisp and aligned.

## Apply and verify

- For web projects use the existing stack. Copy or adapt [the optional CSS](assets/slop.css) locally, after the base styles. Put `data-slop="aurora"` and `data-level="3"` on the target wrapper. Add the relevant `slop-*` classes to descendants as described in the recipes. Keep existing selectors, events and state. Keep new decorations outside the accessibility tree and pointer path.
- For native UI, slides, artwork or print, translate the recipe directly into editable layers or native styles. Use the requested file format. If only a text response is possible, return specific placements, values and copy that can be implemented.
- Check every target region at its actual size. For responsive work, inspect a narrow and wide layout, long labels, clipping, contrast, keyboard focus and reduced motion. Test the main action and any changed states. Keep semantic colors and disabled states distinguishable. If something fails, relocate the effect to the surrounding surface.
- Report the level, palette, affected surfaces and checks actually performed. State any remaining limits.
