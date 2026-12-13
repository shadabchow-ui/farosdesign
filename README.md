# Faros Design

The shared creative production system for UpCube's product commercials, launch films, teasers, brand campaigns and motion graphics.

Faros Design is a studio repository, not the Faros search engine. Its first campaign is Faros, but the architecture is product-independent.

## Studio principles

- Original creative identities, not imitations of competitor campaigns.
- Product-specific visual systems on top of shared production standards.
- Authentic, rights-cleared assets and documented provenance.
- Model-independent workflows: image generation, video generation, deterministic editing, quality control and release.
- Evidence-backed product claims and explicit approval before publication.

## Start here

1. Read [studio standards](docs/STUDIO_STANDARDS.md) and [production workflow](docs/PRODUCTION_WORKFLOW.md).
2. Select a product under [brands](brands/README.md).
3. Copy [campaign template](templates/campaign/) into campaigns/<product>/<campaign-id>.
4. Populate its brief, storyboard, shot prompts, rights manifest and claim register.
5. Validate campaign metadata: `python3 scripts/validate_campaign.py campaigns/faros/2027-teaser/campaign.json`.
6. Generate reference artwork, animate clips, edit and review. Do not publish until approvals are recorded.

## Repository areas

- brands/ — product identity systems and design tokens
- campaigns/ — briefs, scripts, storyboards, shot metadata and approved copy
- assets/ — source catalog and rights metadata; large media stored externally
- templates/ — reusable campaign starter
- providers/ — manual AI generation adapters and model capability notes
- postproduction/ — editing and export recipes
- scripts/ — local validation and production utilities
- docs/ — studio policy, workflow, quality gates and roadmap

## First campaign

[Faros — From Stone to Intelligence](campaigns/faros/2027-teaser/BRIEF.md) explores archaeological modernism: the evolution of recorded knowledge through clay, stone, navigation and computation. It is a draft pre-launch concept, not a release announcement. The 100 billion web-page figure is a goal, not a verified achievement.

## Scope

This initial skeleton contains documentation and local tooling. It does not include video model credentials, paid API integrations, source footage, licensed fonts or a deployed production application. All media generation and publication remain manual until explicitly integrated and approved.

See [roadmap](docs/ROADMAP.md).
