# Pokémon Team Builder

![MIT License](https://img.shields.io/badge/license-MIT-blue.svg)
![Architecture](https://img.shields.io/badge/Architecture-Data--Driven-success)
[![Frontend](https://img.shields.io/badge/frontend-Vanilla_JS-yellow)](https://developer.mozilla.org/docs/Web/JavaScript)
[![Pico CSS](https://img.shields.io/badge/CSS-Pico-1095C1)](https://picocss.com/)
[![Data](https://img.shields.io/badge/Data-JSON-success)](https://www.json.org/)
[![Database](https://img.shields.io/badge/Development_DB-SQLite-003B57)](https://sqlite.org/)
[![Vite](https://img.shields.io/badge/Bundler-Vite-646CFF?logo=vite)](https://vitejs.dev/)
[![ESLint](https://img.shields.io/badge/ESLint-blue?logo=eslint&logoColor=white)](https://eslint.org/)
[![Stylelint](https://img.shields.io/badge/Linting-Stylelint-263238?logo=stylelint&logoColor=white)](https://stylelint.io/)
[![JSDoc](https://img.shields.io/badge/Docs-JSDoc-F7DF1E?logo=javascript&logoColor=black)](https://jsdoc.app/)

A modular, data-driven Pokémon team builder built with vanilla JavaScript, Vite, and Pico CSS.

The application uses JSON datasets and will remain a static, client-side application. A shared, generation-aware SQLite development database is underway; Python will generate validated JSON for publication, supporting additional generations and custom game profiles without requiring a live database or API.

## ✨ Features

- Data-driven generation support
- Offline-capable
- Modular ES Modules architecture
- Team defensive matchup analysis
- Version-exclusive filtering
- Trade evolution filtering
- Final evolution filtering
- Local sprite support
- Responsive Pico CSS interface

## 🚧 Project Status

Current Stable Version: **v1.0.1**

Generation I is available in the stable JSON-powered application. The v1.0.1 release focuses on maintenance rather than adding new Pokémon generations.

### Current Development — v1.1.0

Development branch: [`v1.1-database`](https://github.com/jennifert/pokemon-builder-public/tree/v1.1-database)

The current priority is completing and validating the SQLite data foundation, then exporting reproducible JSON datasets for the existing Vite application.

Completed:

- Core tables: `generations`, `regions`, `games`, `sprite_sets`, and `types`.
- Generation I metadata, Kanto, Red/Blue/Yellow, sprite sets, and all 15 Generation I types seeded.
- Python database initialization utility with validation, backups, confirmation, safe replacement, and error handling.
- Successful rebuild, cancellation, backup validation, installed database verification, and simulated failure testing.
- Database design and initialization documentation.

Next: form categories, Pokémon species and forms, historical typing, availability, evolutions, type effectiveness, and the Generation I import and regression checks.

The application still runs from the existing JSON files. The SQLite importer and JSON exporter are planned, not implemented. No production SQLite service or API is required.

### What's Next

Complete the SQLite schema, Generation I import, validation and static JSON exporter before dependency modernization and frontend integration. Retain vanilla JavaScript and Vite; Next.js and a live Python/Node API are not requirements for v1.1.

The planned public home is the unified [Pokémon Companion](https://github.com/jennifert/pokemon-companion) website, built with Eleventy, Nunjucks and Birch CSS. A pinned Team Builder production build and its generated JSDoc will be included in one static deployment on Cloudflare, subject to hosting and migration verification.

- Planned application: `https://pokemon-team.ca/team-builder/`
- Planned developer documentation: `https://pokemon-team.ca/team-builder/docs/`
- Existing DigitalOcean deployment remains in service until the migration is verified.

See [`TODO.md`](./TODO.md) for the roadmap, [`docs/DATABASE.md`](./docs/DATABASE.md) for the data model and [`docs/ARCHITECTURE.md`](./docs/ARCHITECTURE.md) for repository responsibilities and the static publication pipeline.

## 📄 License

This project is licensed under the **MIT License**.

- ✅ Use, copy, modify, merge, publish, distribute
- ✅ Retain the copyright and permission notices as required by the [MIT License](./LICENSE)
- ❌ No warranty included — use at your own risk

## ⚠️ Pokémon Sprite Usage

All Pokémon names, images, and data are © Nintendo, Game Freak, and The Pokémon Company.

This project references publicly available sprite assets hosted by the [PokeAPI sprite repository](https://github.com/PokeAPI/sprites) for educational and fan use only.

This project is unofficial and does not claim ownership of Pokémon intellectual property. Sprite image files are not bundled in this repository. The MIT License applies to the project’s original code, not third-party Pokémon assets.

## 🛠 Tech Stack

- Frontend: HTML5 + Vanilla JavaScript (ES Modules)
- Styling: Pico CSS + application-specific CSS
- Bundler: Vite
- Current application data: JSON
- Database under development: SQLite
- Database development tooling: Python 3 (standard library)
- Production data delivery: static JSON generated from SQLite (planned)
- Public website integration: Eleventy / Nunjucks / Birch CSS in Pokémon Companion (planned)
- Hosting: unified Cloudflare static deployment (planned)
- Documentation: JSDoc
- Linting: ESLint, Stylelint, html-validate
- Accessibility: axe-core CLI

### Version Information

See `package.json` and `package-lock.json` for the current JavaScript tooling and locked dependency versions. Dependency modernization is planned after the SQLite schema, import, and validation milestone.


## 📦 Prerequisites

- Node.js: 22.16.0
- NPM: 10.9.2
- Git CLI
- Optionally: [VS Code](https://code.visualstudio.com/)

For database development only:

- Python 3 with the standard-library `sqlite3` module (tested with Python 3.14.4 under Ubuntu/WSL).
- SQLite command-line client, optional for independent verification.
- A SQLite-capable editor or database client, optional.

The existing JSON-powered frontend does not require Python or SQLite. The Node.js and npm versions above are the previously documented development versions; review supported versions during dependency maintenance.

## 🖥 Browser Support

This project targets the last 2 versions of:

- Chrome
- Firefox
- Safari
- Edge

Defined via [Browserslist](https://github.com/browserslist/browserslist) for browser compatibility and future tooling.

## ⚙️ Getting Started

1. **Clone the Repository**
```bash
git clone https://github.com/jennifert/pokemon-builder-public.git
cd pokemon-builder-public
```

2. **Download Sprites Locally**

Sprites are not bundled with this project due to copyright.

Instead, download them manually from the PokeAPI sprites repo:

```bash
git clone https://github.com/PokeAPI/sprites.git
```

Then copy the Generation I sprite folder into your local project directory:
```
sprites/sprites/pokemon/versions/generation-i
```

Paste them under:
```
pokemon-builder-public/public/img/
```

You should now have:
```
pokemon-builder-public/public/img/generation-i
```

3. **Install Dependencies**
```bash
npm install
```

4. **Start Development Server**
```bash
npm run dev
```

5. **Open in Browser**
```
http://localhost:5173
```

## 🗄️ Database Development (v1.1.0)

The SQLite database is a development artifact on the `v1.1-database` branch. It is not required to run the current frontend.

From the repository root, run:

```bash
python3 database/scripts/init_db.py
```

On an existing database, enter `REBUILD` to confirm replacement. Any other response cancels the operation.

**Before rebuilding:** close all connections to the working database, including database clients such as IntelliJ. The initializer reconstructs the database from the schema and SQL seeds; local changes not represented in those sources are not carried into the new database. It creates and validates a backup of the existing database before replacement. Run only one initializer at a time.

- Generated database: `database/pokemon-builder.sqlite` (not committed).
- Persistent backups: `~/pokemon-builder-backups/`.
- Setup, safety requirements, recovery guidance and testing details: [`docs/DATABASE.md`](./docs/DATABASE.md).

The initializer was developed through guided Python exercises and AI-assisted implementation of advanced sections. See its module docstring and the database documentation for development and learning notes.

### Planned import and export workflow

After the remaining schema is implemented, preserve the original Generation I JSON as a separate migration/regression fixture before generating replacements. The planned Python importer, validation and export scripts will recreate the complete dataset from version-controlled inputs and produce `public/data/` JSON compatible with the application. They are not available yet. The SQLite file itself will not be published.

## 📁 Project Structure

```text
.
├── index.html                  # Main application page
│
├── src/
│   ├── js/
│   │   ├── main.js             # Application entry point
│   │   ├── ui.js               # UI events and application flow
│   │   ├── state.js            # Shared DOM references and application state
│   │   ├── fetch.js            # Loads Pokémon generation data
│   │   ├── party.js            # Manages the player's party
│   │   ├── team.js             # Calculates team defensive analysis
│   │   ├── display.js          # Renders analysis tables and UI output
│   │   └── type-utils.js       # Pokémon type-analysis utilities
│   │
│   └── css/
│       ├── pico.min.css        # Pico CSS framework (vendor file)
│       └── style.css           # Project-specific styles
│
├── public/
│   ├── data/
│   │   ├── generations.json    # Available Pokémon generations
│   │   └── gen1.json           # Generation I game and Pokémon data
│   │
│   └── img/
│       ├── generation-i/       # Generation I sprites
│       └── ...                 # Future generation sprites
│
├── database/                   # v1.1 SQLite development
│   ├── schema.sql              # Database schema
│   ├── seeds/
│   │   ├── 001-generation-1.sql # Game and generation metadata
│   │   └── 002-generation-1-types.sql
│   ├── scripts/
│   │   └── init_db.py          # Safe database initialization utility
│   │   # Planned: import_gen1.py, validate_gen1.py, export_json.py
│   └── pokemon-builder.sqlite  # Generated locally; ignored by Git
│
├── docs/
│   ├── DATABASE.md             # SQLite design and development workflow
│   ├── ARCHITECTURE.md         # Static publication and repository responsibilities
│   ├── jsdoc/                  # Generated JSDoc (new configured destination)
│   └── ...                     # Other documentation and screenshots
│
├── package.json                # Project metadata and npm scripts
├── package-lock.json           # Locked dependency versions
├── eslint.config.js            # ESLint configuration
├── .stylelintrc                # Stylelint configuration
├── jsdoc.json                  # JSDoc configuration
├── README.md                   # Project overview and usage
└── LICENSE                     # Project license
```

## 🏗 Architecture

The project follows a data-driven design.

Application logic lives under:

`src/`

Game data lives under:

`public/data/`

In the current application, each supported generation is represented by its own JSON file.

Example:

```text
generations.json
        │
        ▼
Enabled Generation
        │
        ▼
gen1.json
```

The selected v1.1 development and publication flow is:

```text
Version-controlled schema, seeds and import sources
                    ↓
            SQLite development DB
                    ↓
         Python validation and export
                    ↓
          Generated public JSON
                    ↓
       Vite application production build
                    ↓
     Pokémon Companion Eleventy output + JSDoc
                    ↓
        Cloudflare static hosting (planned)
```

The initial schema, seeds and initializer are implemented. Import, export, nested-path integration and deployment are still planned. Visitors will load static JSON; no production SQLite database or live API is needed.

## 📷 Screenshots

### Team Builder

![Pokémon Team Builder interface](docs/images/team-builder.png)

### Completed Party

![Completed six-Pokémon party](docs/images/completed-party.png)

### Team Defensive Analysis

![Team defensive matchup analysis](docs/images/defensive-matchups.png)

## 🗃 Data-Driven Design

The project separates application logic from Pokémon data.

- `src/` contains reusable JavaScript modules.
- `public/data/` contains the runtime JSON datasets; these will be generated from SQLite after parity is verified.
- SQLite schema, seeds and import sources are maintained in this repository; JSON is the publication format. New generations should primarily require data additions, not application rewrites.
- `style.css` contains only project-specific styles, while `pico.min.css` provides the base UI framework.

## 📜 NPM Scripts

| Command | Description |
|---|---|
| `npm run dev` | Start the local Vite development server |
| `npm run build` | Create the production build |
| `npm run preview` | Preview the production build |
| `npm run lint` | Run all configured linters |
| `npm run lint:js` | Run ESLint on JavaScript files |
| `npm run lint:css` | Run Stylelint on application CSS |
| `npm run lint:html` | Run html-validate on `index.html` |
| `npm run a11y` | Run the local accessibility scan |
| `npm run a11y:dev` | Run axe-core against the development site |
| `npm run a11y:prod` | Run axe-core against the production site |
| `npm run docs` | Generate JSDoc documentation |

## 📘 Documentation

- [`TODO.md`](./TODO.md) — Full roadmap and implementation plan
- [`docs/DATABASE.md`](./docs/DATABASE.md) — SQLite design, initialization, testing and backup guidance
- [`docs/ARCHITECTURE.md`](./docs/ARCHITECTURE.md) — Static export architecture and publishing contract
- [JavaScript Code Reference](https://jennifert.github.io/pokemon-builder-public-docs/) — Existing generated JSDoc site; planned migration to `/team-builder/docs/` on Pokémon Companion

## 🎯 Project Goals

This project aims to be:

- Data-driven
- Modular
- Easy to understand
- Easy to extend
- Friendly to beginners
- Offline capable
- Free and open source

The project aims to keep Pokémon data separate from application logic so that supporting additional generations primarily involves extending structured data rather than rewriting application behavior.

### 🧪 JSDoc Reference

This project uses [JSDoc](https://jsdoc.app/) to generate documentation from code comments.

#### To regenerate documentation locally:

```bash
npm run docs
```

The updated `jsdoc.json` targets `docs/jsdoc/`. Regenerate locally and check output and internal links before publishing. Do not delete the whole `docs/` directory: it also contains handwritten documentation and screenshots. Legacy generated files and the separate documentation repository require inventory and migration verification before retirement.

#### 📖 How it's structured:

- Each JS module (like `party.js`, `team.js`) includes detailed descriptions, parameters, and return types
- Comments follow the [JSDoc standard](https://jsdoc.app/about-getting-started.html)

## 📦 Production Build

Before deploying a release, verify the application locally.

1. Start the development server:

```bash
npm run dev
```

2. In another terminal, run the project checks:

```bash
npm run lint
npm run a11y:dev
```

3. Create the production build:

```bash
npm run build
```

4. Confirm the generated `dist/` folder contains the expected static site assets.

## 🌐 Deployment

The existing static DigitalOcean deployment remains available until cutover is verified. Its current release workflow is unchanged: build the application, copy the output to the existing deployment repository and verify production.

### Planned unified static deployment

[Pokémon Companion](https://github.com/jennifert/pokemon-companion) owns the public site and its Cloudflare static deployment. This repository continues to own application source, data tooling, releases and developer documentation.

After completing the importer/exporter and nested-path support:

1. Rebuild and validate SQLite from version-controlled inputs, then export public JSON.
2. Run linting, regression tests and accessibility checks.
3. Build for the nested route using `npm run build -- --base=/team-builder/`.
4. Generate JSDoc with `npm run docs`.
5. Stage verified `dist/` and `docs/jsdoc/` artifacts from the same pinned source revision in Pokémon Companion.
6. Build the combined Eleventy output, verify data/sprite/documentation paths, and deploy to Cloudflare static hosting.

The nested build command is a planned integration target: runtime fetch URLs and sprite paths also need changes and testing. No production database, server-side API or separate Team Builder domain is required. Keep the old deployment and documentation links available until the new site, asset rights, DNS/HTTPS and redirects are verified.

See [`docs/ARCHITECTURE.md`](./docs/ARCHITECTURE.md) for the detailed integration contract.

## 🚀 Using the Team Builder

1. Select a Pokémon generation.
2. Select a sprite set.
3. Select a game version.
4. Configure the desired filters.
5. Click **Show Pokémon**.
6. Select Pokémon to add or remove them from your party.
7. Review the team's defensive matchup table.

## ♿ Accessibility

Accessibility was reviewed as part of the v0.9 release cycle in preparation for
the Generation I stable release.

Accessibility improvements and testing include:

- Semantic HTML landmarks and form controls
- Keyboard-accessible Pokémon selection
- Visible keyboard focus indicators
- Accessible party controls
- ARIA live-region announcements for dynamic interactions
- Semantic defensive matchup table structure
- Decorative sprite handling
- Color contrast testing
- Automated axe-core testing
- Browser accessibility-tree inspection
- Keyboard-only navigation testing
- VoiceOver screen reader testing on macOS

Accessibility testing was also performed against the production deployment.

## :gem: Acknowledgments

This project would not be possible without these fantastic community resources:

- [Shields.io](https://shields.io/) — For README badges
- [Awesome README](https://github.com/matiassingers/awesome-readme) — For formatting inspiration
- [PokeAPI Sprites](https://github.com/PokeAPI/sprites) — Pokémon sprite repository
- [Bulbapedia](https://bulbapedia.bulbagarden.net/) — Mechanics reference and bug documentation
- [Serebii.net](https://www.serebii.net/) — Dex data, locations, and availability info
