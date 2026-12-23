![AI Slop](docs/masthead.svg)

By [Demir Sürmeli](https://github.com/demirsrmli) · [Install](#install) · [Gallery](#gallery) · [Download demo and source](https://github.com/demirsrmli/aislop/archive/refs/heads/main.zip) · [Türkçe](README.tr.md)

# The exact opposite of Unslop.

An open-source AI skill that transforms any design into unapologetic AI slop.

Give your agent a perfectly ordinary checklist. Ask for **Full Eclipse**. Now the progress bar glows, every task has its own glass panel, and even the word “Studio” has a sparkle.

![Before and after. The plain checklist on the left becomes a dark, luminous interface on the right. Both show one of three tasks completed.](docs/compare.png)

> Use $ai-slop on this checklist. Go Full Eclipse. Keep the text, tasks and controls exactly as they are.

Both screenshots come from the [working demo](demo/index.html). The same three tasks appear in the same order. You can still add, check and remove them. The glow is entirely unnecessary. That's the point.

## Install

With Node.js installed, run the [Skills CLI](https://github.com/vercel-labs/skills) from your project directory.

```sh
npx skills add demirsrmli/aislop --skill ai-slop
```

For a manual Codex install, copy the whole [skills/ai-slop](skills/ai-slop) folder into `.agents/skills/ai-slop/` in your project. Keep the assets and references alongside `SKILL.md`.

Then invoke `$ai-slop` and name the part of the design you want to change. If you leave the settings out, you get **Full Aurora**.

## Gallery

Pick a palette for the colors and a level for how far to take the joke. Each row shows the same mobile layout from **Light** through **Classic** to **Full**.

### Aurora

Violet fades into blue. Watch the space behind the list fill with light, then look at the progress bar.

![Aurora in Light, Classic and Full, showing the change from a flat lilac surface to glass panels over a blue and violet grid.](docs/aurora.png)

<details>
<summary><strong>Candy</strong> · Open all three levels in pink and peach</summary>

![Candy in Light, Classic and Full. The pink glow spreads behind the list and peach light fills the lower corner.](docs/candy.png)

</details>

<details>
<summary><strong>Eclipse</strong> · Open all three levels in lilac and cyan on navy</summary>

![Eclipse in Light, Classic and Full. A dark list gains a purple halo, a cyan glow and a fine background grid.](docs/eclipse.png)

</details>

| Level | What the agent adds |
| --- | --- |
| **01 / Light** | Larger type, a gradient on the key phrase and a glowing primary button. The layout stays put. |
| **02 / Classic** | A wash of light behind the content, frosted surfaces, pill labels and rounded icon tiles. |
| **03 / Full** | A grid, glass inside glass, glints, another gradient and a little motion where it fits. |

### Try it with your own task

1. [Download the project](https://github.com/demirsrmli/aislop/archive/refs/heads/main.zip), unzip it and open `demo/index.html` in a browser. The demo runs offline.
2. Choose **Original**, add a task and check it off.
3. Select **Full** and switch palettes. Your new task stays checked as the design changes. Reload to reset the list.

## What else can you slopify?

The skill gives your agent [instructions](skills/ai-slop/SKILL.md) and [design recipes](skills/ai-slop/references/recipes.md). A web app can use the bundled CSS. For slides, print or native UI, the agent applies the same visual ideas with the tools available in that format.

### A single component

> Use $ai-slop on the pricing card only. Give it Classic Candy. Keep the prices and billing terms word for word. Leave the rest of the page alone.

### A whole dashboard

> Use $ai-slop on the dashboard, including the sidebar, filters and empty states. Go Full Aurora. Keep the chart scales, table alignment and keyboard navigation intact.

### A presentation

> Use $ai-slop on my opening slide. Set the last word of the title in a lilac-to-cyan gradient. Add a glass panel and a tiny glint above the date. Keep the text editable.

### A watch face

> Use $ai-slop to give this watch face a Full Eclipse look. Put the glow around the activity ring. Keep the time readable at actual size and preserve all complications.

## Use the CSS directly

Copy [slop.css](skills/ai-slop/assets/slop.css) into your project and load it after your existing styles. Put the palette and level on a wrapper, then add classes to the elements you want to style.

```html
<link rel="stylesheet" href="./slop.css">

<section data-slop="candy" data-level="2">
  <article class="slop-card">
    <h2 class="slop-title">Launch <span class="slop-accent">checklist</span></h2>
    <a class="slop-action" href="#tasks">View tasks</a>
    <ul id="tasks" class="slop-panel">
      <li>Check the mobile layout</li>
    </ul>
  </article>
</section>
```

Set `data-slop` to `aurora`, `candy` or `eclipse`. Set `data-level` to `1`, `2` or `3`. Remove `data-slop` from the wrapper to turn the theme off. Your own styles still control layout and spacing.

## Contributing

Have a design cliché we missed? Include a sample prompt and a before-and-after example in your pull request. If you change the demo, run the [browser checks](tests/check_demo.py) with Python and Playwright.

```sh
python -m pip install playwright
python -m playwright install chromium
python tests/check_demo.py
```

The checks cover nine combinations at four viewport widths, along with keyboard input, long labels, reduced motion and forced colors.

[MIT License](LICENSE) · © 2026 [Demir Sürmeli](https://github.com/demirsrmli)
