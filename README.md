# AI Engineering Academy

A personal, visual, version-controlled handbook for learning AI engineering, from LLM fundamentals through production agentic platforms. Built with Docusaurus, MDX, native Mermaid, local search, and React.

## Read locally

Requirements: Node.js 20+ (use the current LTS; CI uses Node 24), npm, Python 3 for examples; Go is optional.

```sh
npm ci
npm start
```

Open http://localhost:3000 in your browser. For a production build: `npm run build`, then `npm run serve`.

## Content

- `docs/roadmap.md` — 30-lesson plan, six phases.
- `docs/foundations/01-intro.mdx` — complete first lesson with architecture, flows, sequence diagrams, an interactive demonstration and knowledge check.
- `docs/glossary.md` — terminology reference.
- `examples/` — Python and Go code.
- `src/components/` — reusable teaching components.
- `AGENTS.md` — writing and contribution standards for humans and AI assistants.

```sh
npm test
python3 examples/next_token.py
go run examples/next_token.go
```

## GitHub

Create a private repository named `ai-engineering-handbook` in your personal account, then initialize or push this project. For a new empty remote:

```sh
git init -b main
git add .
git commit -m "Initialize AI Engineering Academy"
git remote add origin https://github.com/suryateja619/ai-engineering-handbook.git
git push -u origin main
```

If the remote already has a README, clone it and copy the source into the clone instead of force-pushing.

## Hosting and offline reference

Build validation runs in GitHub Actions. **No deployment is enabled.** Do not publish private material via a public static host. Choose authenticated hosting before enabling remote access. GitHub Pages access rules depend on account and organization plan; a private Git repository is not itself a private site.

The site supports a print stylesheet for browser Print / Save as PDF. Full book PDF automation and authenticated cross-device hosting are future milestones. Local search indexes documentation at build time and does not require an external search service.

Customize content through pull requests. Follow AGENTS.md for consistent teaching style and validation.
