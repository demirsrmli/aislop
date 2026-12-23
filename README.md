<img src="skills/ai-slop/assets/logo.svg" alt="" width="72" height="72">

# AI Slop

An open-source AI skill that transforms any design into unapologetic AI slop. The exact opposite of Unslop.

Give it a plain checklist and get a gradient headline, frosted cards, a glowing progress bar and a little sparkle over the word “Studio”.

By [Demir Sürmeli](https://github.com/demirsrmli) · [MIT](LICENSE) · [Türkçe](README.tr.md)

## Install

Run this in your project with Node.js and the [Skills CLI](https://github.com/vercel-labs/skills).

```sh
npx skills add demirsrmli/aislop --skill ai-slop
```

For a manual Codex install, copy the entire [skills/ai-slop](skills/ai-slop) folder to `.agents/skills/ai-slop/` in your project. Keep the assets and references alongside SKILL.md.

## Try it

> Use $ai-slop on the whole dashboard. Go full Eclipse. Keep the chart values, filters and labels exactly as they are.

> Use $ai-slop on the cover slide only. Give it a light Candy treatment and preserve the title.

The default is **Full Aurora**. Choose a level and a palette independently.

| Level | What changes |
| --- | --- |
| Light | Oversized type, gradient emphasis and a glowing primary action |
| Classic | Adds soft lighting, frosted panels, pills and rounded icon tiles |
| Full | Adds a grid, nested glass panels, glints and motion where appropriate |

**Aurora** pairs violet with blue. **Candy** uses pink and warm light. **Eclipse** puts lilac and cyan on a dark background.

## See the difference

Download or clone the repository and open [demo/index.html](demo/index.html) locally. Pick **Original**, add a task, then switch to **Full**. The same checklist stays interactive across all nine combinations. Reloading resets the demo. No build or server is needed.

## How it works

[SKILL.md](skills/ai-slop/SKILL.md) guides the agent through the edit. It keeps the original wording by default and scopes changes to the requested surface. The [recipes](skills/ai-slop/references/recipes.md) cover interfaces, slides, posters, packaging, icons and email. Web projects can reuse the [optional stylesheet](skills/ai-slop/assets/slop.css).

To contribute, include a sample prompt and describe the visible change. For demo changes, run the browser checks with Python and Playwright.

```sh
python -m pip install playwright
python -m playwright install chromium
python tests/check_demo.py
```
