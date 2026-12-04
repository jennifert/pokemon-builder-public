# Pokémon Team Builder — Architecture

**Decision:** Selected December 2026; implementation in progress on `v1.1-database`.

## Purpose and scope

Retain the existing vanilla JavaScript, native ES Modules and Vite application. Maintain generation-aware Pokémon data in SQLite during development and publish validated JSON for the read-only application. This replaces the earlier mandatory Next.js or Python API migration. A live backend may be evaluated only if a future concrete requirement justifies it.

## Repository ownership

| Repository | Responsibility |
| --- | --- |
| [pokemon-builder-public](https://github.com/jennifert/pokemon-builder-public) | Application source, schema, seeds, import/export and validation tooling, tests, releases, handwritten developer docs and JSDoc generation |
| [pokemon-companion](https://github.com/jennifert/pokemon-companion) | Eleventy 3.x / Nunjucks / Birch CSS public site, reference pages, walkthroughs, player help, imported app/JSDoc and unified static deployment |
| Individual ROM enhancement repositories | Authoritative gameplay data and patch releases |
| Birch CSS | General-purpose framework maintained separately |

Do not duplicate the application source in Companion or maintain two authoritative copies of its datasets. Richer game reference data (e.g. encounters, shop inventories and walkthroughs) belongs in the appropriate game/Companion workflow; Team Builder imports the subset it needs. Official and enhancement game values must remain distinct. Shared exchange contracts should preserve provenance and not silently substitute vanilla values for missing hack data.

## Data and build pipeline

```text
Version-controlled schema, seeds and input datasets
    -> init_db.py (implemented)
    -> SQLite development DB
    -> import_gen1.py / validate_gen1.py (planned)
    -> export_json.py (planned, read-only queries)
    -> public/data/ (generated JSON after parity)
    -> Vite build (dist/) + generated JSDoc (docs/jsdoc/)
    -> pinned artifacts staged in pokemon-companion
    -> combined Eleventy _site/
    -> Cloudflare static hosting (planned)
```

See [DATABASE.md](./DATABASE.md) for schema details and export requirements. Keep the legacy JSON fixtures separate before replacing runtime files. Rebuild from committed inputs, validate expected data and relationships, stage all generated files before publication, and record the source revision and schema version. The database, backups, private files and ROMs must not be deployed. The exporter and final JSON schema are not implemented yet.

## Application runtime

The current application reads `public/data/generations.json` and selected generation JSON. Preserve that contract first, then extend it for forms, historical typing and game-specific profiles as needed. Keep application behavior and filtering client-side. A future saved-team feature may use local storage and optional import/export. No accounts, advertising or behavioral tracking are planned. A live API and Bruno tests are optional future work, not dependencies of v1.1.

## Nested deployment and public routes

Planned URLs (not deployed yet):

| URL | Owner |
| --- | --- |
| `https://pokemon-team.ca/` | Companion homepage |
| `https://pokemon-team.ca/team-builder/` | Imported Vite application |
| `https://pokemon-team.ca/team-builder/docs/` | Imported generated JSDoc |
| `/team-builder/help/`, `/team-builder/faq/`, `/team-builder/changelog/` | Eleventy visitor-facing content |
| `/soul-yellow/`, `/crystal-complete/`, `/verdant/`, `/platinum/`, `/hgss/` | Game companion sections |

Retain local standalone Vite development. The planned nested build uses:

```bash
npm run build -- --base=/team-builder/
npm run docs
```

Vite's build base does not rewrite arbitrary runtime URLs. The current `fetch.js` uses root-relative `/data/` paths. Change both generation-list and selected-generation requests to use `import.meta.env.BASE_URL`, then audit data-derived sprite paths and other assets, navigation and documentation links. Test both the standalone app and nested production build before publishing. No runtime path changes are implemented by this document.

## Integration contract

In Companion, stage the verified app and documentation artifacts from the same pinned source revision or release:

```text
integrations/team-builder/app/   <- Team Builder dist/
integrations/team-builder/docs/  <- Team Builder docs/jsdoc/
```

These are disposable build inputs, not another source tree. Use explicit Eleventy passthrough destinations `team-builder` and `team-builder/docs`. Reserve the app's `index.html` and assets/data for the imported build; the Eleventy help, FAQ and changelog pages must not be overwritten. Validate missing artifacts and output collisions; allow a shell-only site build before integration, but fail a production build that promises the app if required artifacts are absent. Record provenance, use lockfiles and verify all public assets are permitted. Do not publish database files, backups, secrets or ROMs.

The exact artifact format, retention and CI workflow are still open. Start with a documented local import/build process before automation. Keep the separate application and website release versions.

## Developer documentation

Keep handwritten documentation in `docs/`. Generate JSDoc into `docs/jsdoc/` using `jsdoc.json`, then publish that output through Companion. Inventory previously generated files and the former standalone docs site before retirement. Never remove the entire `docs/` directory. Decide whether to commit generated JSDoc or produce it only in release/CI; regenerate and verify links before publication.

## Game profile selection

Proposed stable slugs: `soul-yellow`, `crystal-complete`, `verdant`, `platinum`, `hgss`. Companion links to `/team-builder/?game-id=<slug>` only when the corresponding dataset and selector are implemented and tested. Unknown or unsupported IDs should fail gracefully. Official games remain supported. Implement explicit overrides where base-generation mechanics differ; do not infer game behavior solely from generation.

## Deployment and migration safety

Cloudflare static hosting is the selected target; verify the available plan limits, build and asset requirements, DNS/HTTPS and custom domain setup before migration. Test a temporary hosting URL and combined output before cutover. Keep the current DigitalOcean application and old documentation links available until migration is verified. Inventory and back up the former private site and standalone documentation repositories; retain unique content and history, and do not publish unreviewed private material. Retirement/deletion requires separate approval and is not part of this change.

## Implementation order

1. Continue remaining SQLite tables, starting with `form_categories`.
2. Import and validate Generation I; preserve migration fixtures.
3. Build and validate reproducible JSON exports.
4. Modernize dependencies as planned; retain Vite.
5. Integrate generated JSON, nested paths, game selection and JSDoc output.
6. Stage pinned artifacts in Companion and verify the combined site, including accessibility and regression testing.
7. Complete deployment cutover only after production verification.

The five core tables, initial seeds and safe initializer are implemented. Export contracts, nested deployment, shared styling, artifact workflow and Cloudflare migration remain to be implemented or tested. See [TODO.md](../TODO.md) for the detailed roadmap.
