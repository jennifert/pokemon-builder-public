# Pokémon Team Builder — TODO & Roadmap

This document tracks development tasks by planned release.

**v1.0** completed the original Generation I application using Vanilla JavaScript, Vite, Pico CSS, and JSON-based generation data.

**v1.0.1** is the maintenance release of the Generation I application.

Development of **v1.1** is underway on `v1.1-database`. The SQLite database will provide a shared National Pokédex and generation-aware model for later generations, forms, type changes, Mega Evolutions, and custom game profiles. The application remains JSON-powered, with a planned transition from manually maintained JSON to validated SQLite-generated JSON. Pokémon Companion will publish the static application and JSDoc; no live API is required.

---

# 🏗️ v1.1.0 — SQLite & Static JSON Export

Focus: complete the SQLite schema, Generation I import, validation and JSON export before dependency modernization, frontend integration and additional generations.

> Goal: preserve Generation I behavior while maintaining data in a relational, generation-aware model and publishing validated static JSON.

## SQLite Database (Current Priority)

Design and implementation details: [`docs/DATABASE.md`](./docs/DATABASE.md).

### Completed foundation

- [x] Add standalone SQLite development database support.
- [x] Create `database/schema.sql` and ordered SQL seed files.
- [x] Create `generations` and seed Generation I metadata.
- [x] Create `regions` and seed Kanto.
- [x] Create `games` and seed Red, Blue, and Yellow.
- [x] Create `sprite_sets` and seed Red & Blue and Yellow sets.
- [x] Create `types` and seed all 15 Generation I types.
- [x] Design support for alternate forms and future generation-specific mechanics.
- [x] Design custom game profiles with base-game relationships.
- [x] Create `database/scripts/init_db.py`.
- [x] Implement temporary builds, confirmation, validation, persistent backups, and safe replacement.
- [x] Test successful rebuild, cancellation, installed database, and simulated failure handling.
- [x] Ignore generated database, SQLite auxiliary files, temporary builds, and Python cache files.
- [x] Document database initialization and AI-assisted development notes.
- [x] Commit and push the initializer (`2d34ae9`).

### Remaining core tables

- [ ] Create `form_categories` (next).
- [ ] Create `pokemon` (shared National Pokédex species).
- [ ] Create `pokemon_forms` (including default forms).
- [ ] Create `form_types` (generation-aware Pokémon typing).
- [ ] Create `pokemon_availability` (game/version availability).
- [ ] Create `evolution_methods`.
- [ ] Create `items`.
- [ ] Create `evolutions` with explicit targets and conditions/notes as appropriate.
- [ ] Create `type_effectiveness` with generation-aware type charts.

### Generation I data migration and validation

- [ ] Implement a Python importer for existing `public/data/gen1.json`.
- [ ] Populate species, default forms, typing and availability.
- [ ] Populate explicit evolution targets and item/method metadata.
- [ ] Seed the Generation I type chart.
- [ ] Verify expected record counts, all 151 species, relationships and seed/import completeness.
- [ ] Compare calculated defensive matchups against the existing JSON data.
- [ ] Verify all existing filters against the v1.0 dataset.
- [ ] Ensure the initializer/import workflow can reproduce the complete development dataset.
- [ ] Preserve original JSON migration/regression fixtures separately before overwriting runtime JSON.
- [ ] Ensure a rebuild plus import reproduces the complete dataset; local-only edits are not authoritative.

## Static JSON Export (After Import and Validation)

- [ ] Define a versioned export contract compatible with the current `generations.json` and `gen1.json` consumers.
- [ ] Preserve original JSON fixtures outside the generated output directory.
- [ ] Implement `database/scripts/export_json.py` with read-only database access and deterministic ordering.
- [ ] Derive historical typing, availability, evolution filters and defensive matchup data from relational records.
- [ ] Validate required fields, data types, identifiers, record counts and relationships before publishing.
- [ ] Compare generated JSON semantics and frontend behavior against the preserved Generation I baseline.
- [ ] Stage and validate the entire export before replacing runtime data; do not leave a partially updated dataset on failure.
- [ ] Record schema version and source/release provenance; decide whether generated JSON is committed or built in CI.
- [ ] Ensure reproducibility from committed schema, seeds and input data without relying on a local SQLite file.
- [ ] Keep JSON as the frontend runtime format; exclude SQLite and backups from deployment.

## Dependency Maintenance (After SQLite Setup and Export)

Complete the SQLite schema, Generation I import, database validation and static export before modernizing the application dependencies.

- [ ] Review current Node.js and npm LTS versions.
- [ ] Run `npm outdated`.
- [ ] Run `npm audit`.
- [ ] Update compatible minor and patch dependencies.
- [ ] Review and update `@axe-core/cli`.
- [ ] Review and update `globals`.
- [ ] Review and update `html-validate`.
- [ ] Review Stylelint 18 migration requirements.
- [ ] Review `stylelint-config-standard` compatibility.
- [ ] Review Vite major-version migration requirements.
- [ ] Retain Vite and verify compatibility with the nested static deployment.
- [ ] Review npm installation script permissions for ChromeDriver and esbuild.
- [ ] Perform a clean dependency installation.
- [ ] Verify JavaScript, CSS, and HTML linting.
- [ ] Verify production build.
- [ ] Run accessibility and browser regression tests.
- [ ] Confirm database integrity is unaffected.
- [ ] Commit dependency updates separately from database changes.

## Application Architecture (Selected)

- [x] Retain native ES Modules, vanilla JavaScript and Vite.
- [x] Select SQLite for development data and generated JSON for read-only production data.
- [x] Select Pokémon Companion (Eleventy / Nunjucks / Birch CSS) as the unified public website.
- [x] Remove a mandatory Next.js or live API migration from v1.1.
- [ ] Implement and test the selected architecture; see [`docs/ARCHITECTURE.md`](./docs/ARCHITECTURE.md).

## Frontend Integration

- [ ] Keep the current application and its standalone local development workflow.
- [ ] Load validated generated JSON using the existing data-loading modules.
- [ ] Preserve all filtering, party, defensive analysis and accessibility behavior.
- [ ] Keep application and game-specific styling separate; coordinate incremental Birch CSS/shared navigation integration with Companion.
- [ ] Define and test game profile selection through `?game-id=<slug>` with a graceful unsupported-ID fallback; enable custom profiles only when their datasets are ready.

## Nested Deployment and JSDoc

- [ ] Fix root-relative runtime data URLs using Vite's `import.meta.env.BASE_URL`.
- [ ] Audit data-derived sprite URLs, CSS, JavaScript, navigation and generated documentation links.
- [ ] Test standalone builds and `npm run build -- --base=/team-builder/`.
- [ ] Move generated JSDoc to `docs/jsdoc/`, regenerate and verify its output.
- [ ] Inventory old generated files and preserve handwritten docs and screenshots; decide whether generated JSDoc is committed or generated in CI.
- [ ] Define pinned, reproducible application and JSDoc release artifacts with matching source provenance.

## Pokémon Companion Integration and Deployment

Companion owns the combined website and public deployment; implementation of its site-side tasks belongs in that repository.

- [ ] Stage pinned Vite and JSDoc artifacts in `pokemon-companion/integrations/team-builder/`.
- [ ] Verify non-overlapping output for `/team-builder/`, `/team-builder/docs/`, help, FAQ and changelog routes.
- [ ] Establish reproducible, permitted sprite sourcing and check public output for secrets, ROMs and unapproved assets.
- [ ] Verify the combined Eleventy site locally, then test a temporary Cloudflare static hosting URL.
- [ ] Confirm hosting limits, build workflow, DNS, HTTPS and redirects before connecting `pokemon-team.ca`.
- [ ] Update public and accessibility-test URLs after cutover is verified.
- [ ] Keep DigitalOcean and old documentation links available until migration, rollback and archive requirements are satisfied.
- [ ] Coordinate independent Team Builder and Companion releases; record the exact app/JSDoc revision published.

## Gen I Regression Testing

- [ ] Verify all 151 Generation I Pokémon.
- [ ] Verify Red/Blue/Yellow filtering.
- [ ] Verify sprite selection.
- [ ] Verify final-evolution filtering.
- [ ] Verify trade-evolution filtering.
- [ ] Verify version-exclusive filtering.
- [ ] Verify legendary filtering.
- [ ] Verify party add/remove/clear behavior.
- [ ] Verify six-Pokémon party limit.
- [ ] Verify defensive matchup calculations.
- [ ] Verify keyboard and screen-reader behavior.
- [ ] Run automated accessibility checks.
- [ ] Verify production deployment.

## Cleanup

- [ ] Retire manually maintained runtime JSON only after verified export parity; retain necessary version-controlled migration inputs. Generated runtime JSON and its loaders remain required.
- [x] Document database initialization.
- [ ] Review README and architecture documentation after implementation.
- [ ] Update deployment documentation and public links once cutover is verified.
- [ ] Preserve required repository content and history before retiring legacy deployment/documentation repositories.

---

# 🧬 v1.2.0 — Generation II

Focus: add Gold, Silver, and Crystal using the new database-driven architecture.

> Goal: adding Generation II should primarily require adding data rather than generation-specific application logic.

- [ ] Add Generation II Pokémon species and default forms.
- [ ] Add Generation II Pokémon availability.
- [ ] Add Gold, Silver, and Crystal version data.
- [ ] Add Generation II sprite data/assets.
- [ ] Add Dark and Steel types.
- [ ] Add generation-aware type changes for existing Pokémon.
- [ ] Add/verify Generation II evolution metadata.
- [ ] Add/verify version exclusives.
- [ ] Test switching between Generation I and Generation II.
- [ ] Verify generic filters against Generation II.
- [ ] Verify defensive analysis against Generation II.
- [ ] Update screenshots and documentation.

---

# 🧚 v1.3.0 — Generation VI

Focus: introduce Generation VI and establish support for Fairy typing, Mega Evolution, and forms.

> Goal: solve the major data-model changes required by later generations before backfilling Generations III–V.

- [ ] Add Generation VI Pokémon.
- [ ] Add X and Y version data.
- [ ] Add Fairy type.
- [ ] Add generation-aware Fairy type changes to older Pokémon.
- [ ] Add Mega Evolution data.
- [ ] Add Mega Evolution forms and typings.
- [ ] Verify alternate-form handling.
- [ ] Verify type calculations with Fairy.
- [ ] Verify Pokémon whose types changed between generations.
- [ ] Verify Mega Evolution display and team analysis.
- [ ] Update screenshots and documentation.

---

# 🌍 v1.4.0 — Generation III

Focus: add Ruby, Sapphire, and Emerald using the established database architecture.

- [ ] Add Generation III Pokémon.
- [ ] Add Ruby, Sapphire, and Emerald version data.
- [ ] Add Generation III sprite data/assets.
- [ ] Add Generation III Pokémon availability.
- [ ] Add/verify evolution metadata.
- [ ] Add/verify version exclusives.
- [ ] Ensure Fairy-type changes introduced in Generation VI do not apply to Generation III.
- [ ] Test generic filters.
- [ ] Test party behavior.
- [ ] Test defensive matchup analysis.
- [ ] Update screenshots and documentation.

---

# 🌍 Later Generations

Continue adding generations using the shared National Pokédex and generation-aware database architecture.

Planned order:

- **v1.5.0 — Generation IV**
- **v1.6.0 — Generation V**
- **Later v1.x releases — Generations VII, VIII, and IX**

Each generation should primarily extend database content. New application logic should only be introduced when a generation adds mechanics that cannot be represented by the existing data model.

---

# 🔮 Future Features

## Optional Future API

A Python or Node.js API is deferred unless a concrete requirement emerges that static JSON cannot satisfy. Bruno and API route tests may be considered for that separate project. No API is required for the current release.

## Custom ROM Enhancement Game Profiles

The unified Pokémon Companion website will reuse this Team Builder at `/team-builder/` rather than maintain separate applications. Game-specific data must reflect the actual rules, typing, forms, evolution and availability of each project, rather than treating the project as an unchanged official generation.

- [ ] Support loading a custom profile through `?game-id=<slug>`.
- [ ] Add Pokémon Soul Yellow (`soul-yellow`).
- [ ] Add Pokémon Crystal Complete (`crystal-complete`).
- [ ] Add Pokémon Verdant (`verdant`).
- [ ] Add the HGSS modernization and Platinum overhaul profiles (proposed IDs: `hgss`, `platinum`).
- [ ] Define per-game overrides when base generation rules are insufficient.
- [ ] Document how each Companion game section links to the shared Team Builder and its public source repository.

These are later milestones; the v1.1 priority remains Generation I parity.

## Team Analysis

- [ ] Sort defensive matchup table so the largest weaknesses appear first.
- [ ] Add subtle status styling to Weak / Resist / Immune values.
- [ ] Show individual Pokémon defensive analysis.
- [ ] Show exact defensive multipliers such as `4×`, `2×`, `½×`, and `¼×`.
- [ ] Identify which party members create each weakness/resistance.
- [ ] Add optional team suggestion logic.

## Pokémon Information

- [ ] Add individual Pokémon details panel.
- [ ] Add optional Pokédex/detail view.
- [ ] Add generation/version-aware links to external Serebii Pokédex entries.

## Performance

- [ ] Review static JSON sizes, cache/version strategy and loading performance.
- [ ] Avoid unnecessary repeated JSON fetches and development export queries.
- [ ] Consider sprite lazy-loading as supported generations increase.
- [ ] Consider offline/PWA support where compatible with the application architecture.

## Database / Data Validation

- [ ] Add validation for database seed/import data.
- [x] Add foreign key and SQLite integrity checks to the initializer.
- [ ] Extend validation to enforce dataset completeness and expected record counts.
- [ ] Test generation-aware Pokémon typing.
- [ ] Test version availability data.
- [ ] Test form and Mega Evolution relationships.
- [ ] Add automated database validation to CI.

---

# 🛠️ Future Development Tooling

## Linting / Formatting

- [ ] Consider Prettier for supported HTML/JSX, JavaScript, CSS, JSON and Markdown files, plus appropriate SQL/Python formatting tools if needed.

## Automated Testing

- [ ] Add unit tests for the data/query layer.
- [ ] Add tests for import/export contracts, deterministic output and frontend JSON loading.
- [ ] Add tests for generation filtering.
- [ ] Add tests for version-exclusivity filtering.
- [ ] Add tests for final-evolution filtering.
- [ ] Add tests for legendary filtering.
- [ ] Add tests for trade-evolution filtering.
- [ ] Add tests for weakness/resistance/immunity aggregation.
- [ ] Add tests ensuring generation switching clears incompatible party state.
- [ ] Add tests for generation-specific typing changes.
- [ ] Consider Playwright for browser-level integration testing.
- [ ] Consider `axe-playwright` or equivalent for automated accessibility testing.

## CI

- [ ] Integrate linting into GitHub Actions.
- [ ] Consider automated accessibility checks.
- [ ] Consider Lighthouse CI.
- [ ] Add automated database/data validation and deterministic export checks.
- [ ] Produce pinned application and JSDoc artifacts for Companion integration.

---

# 📘 Optional Community Documentation

Useful if outside contributions increase.

- [ ] Add contribution guidelines.
  - Installing dependencies.
  - Running the development server.
  - Linting/testing/formatting.
  - Database setup.
  - Adding Pokémon/generation data.
  - Adding a new generation.
- [ ] Add a data-contribution guide.
- [x] Maintain generated JavaScript reference documentation (JSDoc).
