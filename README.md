# AI Engineering Handbook

A personal, visual, version-controlled handbook for learning AI engineering, from LLM fundamentals through production agentic platforms. Built with Docusaurus, MDX, native Mermaid, local search, and React.

## Read locally

Requirements: Node.js 20+ (use the current LTS; CI uses Node 24), npm, Python 3 for examples.

```sh
npm ci
npm start
```

Open http://localhost:3000 in your browser. For a production build: `npm run build`, then `npm run serve`.

## Content

- `docs/roadmap.md` — 30 available lessons, six phases.
- `docs/foundations/01-intro.mdx` — first lesson, with architecture, interactive demonstrations and a knowledge check.
- `docs/glossary.md` — terminology reference.
- `examples/` — Runnable Python code; every lesson after Lesson 1 has an offline lab under `examples/lessons/`. Lesson 20 also has an optional MCP SDK integration.
- `src/components/` — reusable teaching components.
- `AGENTS.md` — writing and contribution standards for humans and AI assistants.

```sh
npm test
python3 examples/next_token.py
python3 examples/delivery_model.py
# Optional: configure LLM_API_URL and LLM_MODEL before running a real model call.
python3 examples/model_call.py
```

## GitHub

The source of truth is the [Ai-engineering-handbook repository](https://github.com/suryateja619/Ai-engineering-handbook). Clone it to start work and use focused branches and pull requests.

```sh
git clone https://github.com/suryateja619/Ai-engineering-handbook.git
cd Ai-engineering-handbook
npm ci
npm start
```

## Public hosting

The handbook and source repository are public, using GitHub Pages on the free plan. Never commit personal information, secrets, or confidential employer material.

- One-time configuration: repository **Settings → Pages → Build and deployment → Source → GitHub Actions**.
- The `Deploy handbook to GitHub Pages` workflow builds and publishes only the generated static website from `main`. It can also be run manually from the Actions tab.
- The workflow reads the site's origin and base path from GitHub Pages, so links, diagrams, and search resolve correctly on the project URL.
- GitHub displays the final published URL in the Pages settings and successful deployment job.
- Do not add confidential material, private data or secrets to the handbook. The website and its search index are public.

The site supports a print stylesheet for browser Print / Save as PDF. Full book PDF automation is a future milestone. Local search indexes documentation at build time and does not require an external search service.

Customize content through pull requests. Follow AGENTS.md for consistent teaching style and validation.
