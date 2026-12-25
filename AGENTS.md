# AI Engineering Academy contributor guide

## Audience and teaching standards
The reader is an experienced software engineer who is beginning AI engineering. Introduce unfamiliar terms before using them. Prioritize intuition and accurate mental models over frameworks; add math progressively and explain each assumption. Never assume that a beginner knows model terminology.

## Chapter workflow
- Follow the six-part curriculum in docs/roadmap.md; adjust only by agreement.
- Each published lesson needs learning objectives, plain-language concepts, meaningful diagrams, a concrete engineering example, misconceptions or limitations, a knowledge check, key takeaways, and references.
- Mark toy data, sample probabilities and simulations explicitly. Do not present an invented model result as a measured one.
- Keep factual claims current; use primary sources and verify version-dependent documentation. Distinguish general architecture from provider-specific features.
- Use Mermaid for editable architecture, flow and sequence diagrams. Label boundaries, actors and flows; avoid overcrowding on mobile. Use generated or original illustrations only when they add conceptual clarity.
- Use Markdown or MDX for chapters, React for focused interactive demos, and executable examples under examples/. Keep Python and Go examples simple and independently runnable.
- Do not add incomplete chapters to the sidebar; the roadmap distinguishes planned from available.
- Maintain the glossary and crosslinks as terms are introduced. Preserve the reading experience on phone and desktop, light and dark themes.

## Git and validation
- Git is the single source of truth. Work on a scoped branch after bootstrap, inspect existing chapters, and issue a PR for changes.
- Run npm ci, npm run build, npm test, and relevant example commands before requesting review. Do not commit node_modules, generated build files, secrets or personal data.
- The owner has approved a public handbook website while the source repository remains private. Every published lesson and asset is public: use fictional or anonymized examples, never include employer-confidential material, tokens, credentials, personal information or private project data. Do not change repository visibility or enable a paid hosting plan without explicit owner approval.
- Use no external analytics or externally hosted search index. Keep demos local unless specifically required.

## Review checklist
Check correctness and clarity, runnable examples, Mermaid rendering, accessibility, small-screen layouts, broken links and content consistency. Document verification gaps honestly.
