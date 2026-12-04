# Pokémon Team Builder — Database Model

## Purpose

This document is the design reference for the SQLite data model planned for Pokémon Team Builder v1.1.

The immediate v1.1 goal is to migrate the existing Generation I JSON data to SQLite, then generate validated JSON for the existing static application while preserving current behavior. The schema is deliberately designed so later generations can add historical type changes, regional forms, Mega Evolution, Gigantamax, regional Pokédexes, and other generation-specific mechanics without redesigning the core database.

The database should model relationships rather than adding a new Boolean or column for every future Pokémon mechanic. SQLite is the development data foundation; JSON remains the public runtime format. No production database or live API is required.

## Current Repository Paths

The database migration currently uses these project-relative paths:

```text
public/data/gen1.json
docs/DATABASE.md

database/schema.sql
database/seeds/001-generation-1.sql
database/seeds/002-generation-1-types.sql
database/scripts/init_db.py

.gitignore
```

Current implementation status:

- `database/schema.sql` currently contains `generations`, `regions`, `games`, `sprite_sets`, and `types`.
- `database/seeds/001-generation-1.sql` seeds Generation I, Kanto, Red/Blue/Yellow, and the Red & Blue / Yellow sprite sets.
- `database/seeds/002-generation-1-types.sql` seeds all 15 Generation I Pokémon types.
- The `games` table supports regional relationships, official games, custom game profiles, and base-game relationships.
- Database foreign key and integrity checks have passed.
- `.gitignore` excludes `database/pokemon-builder.sqlite`.
- The generated `.sqlite` file is local build data and should not be committed.
- `public/data/gen1.json` remains the migration source while the SQLite version is being built and verified. Preserve an independent version-controlled migration fixture before replacing runtime JSON with exports.
- `database/scripts/init_db.py` implements automated database construction, validation, backups, and safe replacement.
- The database initialization utility has passed functional and simulated failure testing.

This means the updated evolution data does **not** require undoing or migrating any existing evolution tables yet. Those tables have not been created in `database/schema.sql`.

## Database Initialization Utility

**Script:** `database/scripts/init_db.py`

**Status:** Implemented

The database initialization utility provides a repeatable process for constructing and rebuilding the local Pokémon Team Builder SQLite development database.

### Features

- Uses relative paths resolved from the script's location.
- Automatically discovers and executes SQL seed files in filename order.
- Enables SQLite foreign key enforcement during database construction.
- Builds the new database in a temporary directory.
- Validates foreign key relationships and database integrity.
- Requires explicit confirmation before rebuilding an existing database.
- Checks for SQLite auxiliary files before replacement.
- Creates uniquely named, persistent backups of the existing database.
- Validates backups using read-only SQLite connections.
- Replaces the working database after successful construction and backup validation.
- Automatically closes database connections and cleans up temporary directories.
- Handles anticipated errors and returns appropriate exit codes.

### Usage

From the repository root:

```bash
python3 database/scripts/init_db.py
```

If an existing database is found, type `REBUILD` to confirm replacement. Any other response cancels the operation. Rebuilding reconstructs the database from schema and seeds; unrepresented local changes will not be carried over. Future imports must run again after a rebuild. Run only one initializer at a time.

### Generated database

```text
database/pokemon-builder.sqlite
```

The generated database is excluded from version control.

### Backups

Backups are stored outside the repository:

```text
~/pokemon-builder-backups/
```

Each backup is stored in a uniquely named directory to prevent previous backups from being overwritten.

### Safety requirements

Disconnect IntelliJ's database connection and close all other connections to the working database before running the initializer.

The utility is intended for offline development databases, not live production databases.

SQLite auxiliary file checks provide additional protection but do not guarantee that all database connections have been closed.

### Backup recovery

If a backup needs to be restored:

1. Disconnect all database connections.
2. Locate the required backup.
3. Validate the backup using a read-only SQLite connection.
4. Preserve a separate copy of the current database, if present.
5. Restore the validated backup to the working database location using a staged file replacement.
6. Validate the restored database before reconnecting applications.

Never manually delete SQLite journal or write-ahead log files to bypass safety checks.

### Development and learning notes

The initializer was developed in December 2026 with guidance from OpenAI's ChatGPT, before completing Python Development II at Durham College.

Development involved guided exercises, independent coding, debugging, testing and AI-assisted implementation of more advanced Python concepts.

The script will be revisited following completion of additional Python coursework.

### Testing and validation

Tested successfully on December 2, 2026, using Python 3.14.4
and SQLite 3.46.1 in Ubuntu under WSL on Windows 11.

- [x] Temporary database construction
- [x] Automatic SQL seed execution
- [x] Foreign key validation
- [x] Database integrity validation
- [x] Rebuild confirmation
- [x] Rebuild cancellation
- [x] Persistent backup creation
- [x] Read-only backup validation
- [x] Database replacement
- [x] Installed database verification
- [x] Automatic resource cleanup
- [x] Exception handling
- [x] Simulated auxiliary file safety test
- [x] Preservation of original test file when installation fails

### Known limitations

- Intended for offline development databases only.
- All existing database connections must be closed before rebuilding.
- Auxiliary file checks do not guarantee that a database is unlocked.
- Dataset completeness checks will be expanded as additional
  Pokémon tables and import scripts are implemented.

## Design Principles

- `pokemon` represents a species / National Pokédex entry.
- `pokemon_forms` represents mechanically distinct forms of that species.
- Types are normalized and referenced by ID.
- Historical changes are generation-aware.
- Games, generations, regions, and Pokédexes are separate concepts.
- Availability means normal availability; glitches and unusual methods are supplemental resources.
- Defensive weaknesses should be derived from type data when practical.
- Final-evolution status should ultimately be derived from applicable evolution relationships rather than stored as a permanent species property.
- Evolution data describes how the **current Pokémon/form evolves onward**, not how that Pokémon/form was obtained.
- Pokémon Verdant / the Emerald Expansion companion builder should be represented as its own game/data profile rather than pretending it is an official Generation VI game.

---

# Static JSON Publication (Selected Architecture)

The application and all data tooling remain in `pokemon-builder-public`. The public site, player documentation and deployment belong to [pokemon-companion](https://github.com/jennifert/pokemon-companion). See [ARCHITECTURE.md](./ARCHITECTURE.md).

```text
Committed schema + seeds + canonical import inputs
    -> SQLite development database
    -> Python data validation and JSON export
    -> public/data/ (generated runtime JSON)
    -> Vite production build + JSDoc from the same revision
    -> Pokémon Companion Eleventy output
    -> Cloudflare static hosting (planned)
```

The initializer currently builds the schema and seeds only. The importer, completeness validator and exporter remain planned under `database/scripts/`. The generated SQLite file and backups are never production artifacts. Visitors read JSON through the static JavaScript application.

## Export contract and reproducibility

- Preserve original `public/data/gen1.json` and the generation registry as independent migration/regression fixtures before replacing runtime files. Decide their permanent location before implementing the exporter.
- Initially target the current frontend's required fields, string-padded Dex IDs, sprite references, filters and defensive matchup behavior. Compare semantic content, not just JSON formatting.
- Derive evolution status, type effectiveness and availability from applicable relational records; retain legacy behavior until differences are explicitly reviewed.
- Use deterministic query ordering and JSON formatting; record dataset/schema version and source revision. Avoid nondeterministic timestamps in reproducibility comparisons.
- Validate all required records and fields, foreign keys, integrity, relationships and export completeness. Stage the full export and verify it before publishing; avoid mixed-version datasets.
- Use read-only SQLite connections for export. Rebuild from committed inputs before release; do not rely on untracked local database edits.
- Decide whether generated JSON is committed or generated during release/CI; never treat exported JSON as a second independently edited source of truth.
- For custom games, apply explicit game-specific data and overrides rather than silently inheriting incompatible generation rules. ROM enhancement source repositories remain authoritative for their gameplay values.

The initial public build remains Generation I. The exact export schema, fixture location, metadata format and automated publishing workflow are implementation decisions, not completed features.

---

# Current Generation I JSON Mapping

The current `public/data/gen1.json` includes top-level generation metadata plus Pokémon-level data.

```text
gameGeneration     -> generations.number
displayName        -> generations.name
description        -> generations.description
versions[]         -> games
spriteSets[]       -> sprite_sets
imageSrc           -> generations.asset_base_path
links              -> resources

dexId              -> pokemon.national_dex_number
name               -> pokemon.name
isLegendary        -> pokemon.is_legendary
types[]            -> pokemon_forms + form_types
unobtainable[]     -> pokemon_availability
weaknesses         -> eventually calculated from type_effectiveness

evolve.friendship  -> evolution method
evolve.item        -> evolution method
evolve.trade       -> evolution method
evolve.level       -> evolutions.level
evolve.notes       -> evolutions.notes
finalForm          -> eventually derived from evolutions
```

The `evolve` object is now **outgoing evolution data**.

Examples:

```text
Bulbasaur
level: 16
=> Bulbasaur evolves onward at level 16.

Kadabra
trade: true
=> Kadabra evolves onward by trade.

Pikachu
item: true
notes: Starter Pikachu in Pokémon Yellow does not evolve
=> Pikachu normally has an item-based outgoing evolution, with a special
   Yellow starter exception documented in notes.

Raichu
no active method / no level
=> Raichu has no outgoing Generation I evolution.
```

The database should preserve this direction. Do not move a method onto the evolved Pokémon.

```text
CORRECT
Kadabra -> Alakazam -> trade

INCORRECT
Alakazam -> trade
```

---

# Core Game Structure

## `generations`

One row per official Pokémon generation.

```text
id                       PK
number                   UNIQUE
name
description              NULL allowed
asset_base_path          NULL allowed
```

Examples: Generation I, Generation II, Generation VI.

Generation describes the rules/data era. It should not be used to identify a ROM hack or custom game profile.

## `regions`

```text
id                       PK
name                     UNIQUE
introduced_generation_id FK -> generations.id, NULL allowed
```

Examples: Kanto, Johto, Hoenn, Kalos, Alola, Galar, Paldea.

The introduction-generation field is metadata only. A region and a generation are not interchangeable concepts.

## `games`

A game or supported game profile.

```text
id                  PK
name
slug                UNIQUE
generation_id       FK -> generations.id
region_id           FK -> regions.id, NULL allowed
is_official         BOOLEAN
base_game_id        FK -> games.id, NULL allowed
```

Official examples: Red, Blue, Yellow, Emerald.

Custom example: Pokémon Verdant.

`generation_id` describes the most appropriate base/rules context for an official game. A custom project should not be mislabeled as a later official generation simply because it enables later mechanics.

`base_game_id` allows a custom profile such as Pokémon Verdant to identify Emerald as its base game.

## `sprite_sets`

Selectable sprite artwork sets for a generation.

```text
id                  PK
slug
name
generation_id       FK -> generations.id

UNIQUE (generation_id, slug)
```

Generation I examples:

```text
red-blue
yellow
```

The current shared sprite directory is stored in `generations.asset_base_path`.

---

# Pokémon

## `pokemon`

The species / National Pokédex entry.

```text
id                       PK
national_dex_number      UNIQUE
name
introduced_generation_id FK -> generations.id
is_legendary             BOOLEAN
is_mythical              BOOLEAN
```

National Dex numbers should be stored numerically. Zero-padding such as `006` belongs in presentation code.

## `form_categories`

```text
id                  PK
name                UNIQUE
```

Possible values:

- standard
- regional
- mega
- gigantamax
- alternate

Additional categories can be added later without changing the schema.

## `pokemon_forms`

```text
id                       PK
pokemon_id               FK -> pokemon.id
name
form_key
form_category_id         FK -> form_categories.id
region_id                FK -> regions.id, NULL allowed
introduced_generation_id FK -> generations.id
is_default               BOOLEAN
```

Examples:

```text
Charizard
- Standard
- Mega Charizard X
- Mega Charizard Y
- Gigantamax Charizard

Meowth
- Standard
- Alolan Meowth
- Galarian Meowth
```

Every species can receive a default form row, including Generation I species that currently have only one form. This keeps later regional, Mega, Gigantamax, and alternate forms from requiring a schema redesign.

---

# Types

## `types`

```text
id                       PK
name                     UNIQUE
introduced_generation_id FK -> generations.id
```

Examples: Normal, Fire, Water, Steel, Fairy.

## `form_types`

Connects forms to types while supporting historical changes.

```text
form_id                 FK -> pokemon_forms.id
type_id                 FK -> types.id
generation_from_id      FK -> generations.id
generation_to_id        FK -> generations.id, NULL allowed
slot
```

`slot` is normally 1 or 2.

Examples this model can represent:

- Clefairy: Normal through Generation V; Fairy from Generation VI.
- Magnemite: Electric in Generation I; Electric/Steel from Generation II.

## `type_effectiveness`

Generation-aware type chart.

```text
attacking_type_id       FK -> types.id
defending_type_id       FK -> types.id
generation_from_id      FK -> generations.id
generation_to_id        FK -> generations.id, NULL allowed
multiplier
```

Typical multipliers: `0`, `0.5`, `1`, `2`.

Dual types are combined by the application, producing values such as `0.25` and `4`.

This should eventually replace storing a complete weakness map on every Pokémon.

---

# Availability

## `pokemon_availability`

Normal availability in a particular game/profile.

```text
pokemon_id          FK -> pokemon.id
form_id             FK -> pokemon_forms.id, NULL allowed
game_id             FK -> games.id
obtainable          BOOLEAN
```

This is the source for version-exclusive and obtainable/unobtainable filtering.

Glitches should not make a normally unavailable Pokémon count as normally obtainable.

Longer-term, this table may be simplified to form-level availability once every supported species has a default form row. During the v1.1 migration, preserving the existing Pokémon-level behavior is more important than prematurely changing that representation.

---

# Evolutions and Items

## Evolution direction

The Generation I JSON now stores the evolution method on the Pokémon that **evolves from**, not the result.

Examples:

```text
Bulbasaur -> Ivysaur
method: level
level: 16

Ivysaur -> Venusaur
method: level
level: 32

Kadabra -> Alakazam
method: trade

Pikachu -> Raichu
method: item
notes: Starter Pikachu in Pokémon Yellow does not evolve
```

This direction matches the relational evolution model.

The JSON still does not explicitly contain the destination Pokémon/form or the exact evolution item. Therefore:

- Do not infer `to_form_id` from National Dex order.
- Do not invent `item_id` from `item: true`.
- The Generation I evolution seed should explicitly identify each target.
- Exact item IDs can be populated when exact item data is added.
- `notes` is descriptive text. Application logic should not parse arbitrary prose to determine evolution eligibility.

## `evolution_methods`

```text
id                  PK
name                UNIQUE
```

Initial values:

```text
level
item
trade
friendship
other
```

The current JSON booleans are converted into a single method relationship rather than being copied as permanent Boolean columns.

Mapping:

```text
level != NULL       -> level
item == true        -> item
trade == true       -> trade
friendship == true  -> friendship
otherwise           -> no outgoing evolution represented by this JSON record
```

For the current Generation I data, these method indicators are mutually exclusive.

## `items`

```text
id                       PK
name                     UNIQUE
introduced_generation_id FK -> generations.id
```

Current Generation I JSON identifies that some evolutions use an item, but it does not identify which item. `item_id` may therefore remain NULL during the first migration and be filled once exact item data is supplied.

## `evolutions`

One row represents one evolution edge.

```text
id                      PK
from_form_id            FK -> pokemon_forms.id
to_form_id              FK -> pokemon_forms.id
method_id               FK -> evolution_methods.id

level                   INTEGER, NULL allowed
item_id                 FK -> items.id, NULL allowed
notes                   TEXT, NULL allowed

generation_from_id      FK -> generations.id
generation_to_id        FK -> generations.id, NULL allowed
```

Recommended constraints:

```text
level IS NULL OR level > 0
from_form_id != to_form_id
```

Examples:

```text
Bulbasaur -> Ivysaur
method_id: level
level: 16
item_id: NULL
notes: NULL

Kadabra -> Alakazam
method_id: trade
level: NULL
item_id: NULL
notes: NULL

Pikachu -> Raichu
method_id: item
level: NULL
item_id: NULL until exact item data is supplied
notes: Starter Pikachu in Pokémon Yellow does not evolve
```

### Why keep both `level` and `method_id`?

`method_id` answers **what kind of evolution this is**.

`level` stores the numeric threshold when the method is level-based.

This is preferable to treating every level as a separate method.

### Future special conditions

The current `notes` field can document edge cases such as:

```text
female only
attack > defense
attack < defense
attack = defense
specific form only
specific game/version exception
```

For v1.1 these notes may remain descriptive.

If a future feature needs to query or enforce those conditions programmatically, add structured evolution-condition tables later rather than adding many nullable columns to `evolutions` or parsing prose.

Possible future model:

```text
evolution_condition_types
evolution_conditions
```

That future extension is intentionally **not required for v1.1**.

## `finalForm`

`finalForm` remains useful in the JSON while the migration is in progress, but it should not become a permanent column on `pokemon`.

Final-evolution status can change across generations when later games add new evolution relationships.

Once applicable evolution rows exist, final-form status can be calculated by checking whether the selected form has an outgoing evolution valid for the selected generation/game context.

---

# Pokédexes

## `pokedexes`

```text
id                  PK
name
region_id           FK -> regions.id, NULL allowed
generation_id       FK -> generations.id, NULL allowed
game_id             FK -> games.id, NULL allowed
```

A Pokédex may be tied to a region, generation, game/profile, or an appropriate combination.

## `pokedex_entries`

```text
pokedex_id          FK -> pokedexes.id
pokemon_id          FK -> pokemon.id
dex_number
```

This keeps the permanent National Dex number separate from regional or custom Pokédex numbering.

---

# Mechanics

## `mechanics`

```text
id                       PK
name                     UNIQUE
introduced_generation_id FK -> generations.id
```

Examples:

- Mega Evolution
- Z-Moves
- Dynamax
- Terastallization

## `pokemon_mechanics`

```text
pokemon_id              FK -> pokemon.id
mechanic_id             FK -> mechanics.id
generation_from_id      FK -> generations.id, NULL allowed
generation_to_id        FK -> generations.id, NULL allowed
game_id                 FK -> games.id, NULL allowed
```

`game_id` is important for custom projects. A mechanic can be enabled in Pokémon Verdant without claiming that Emerald itself or all Generation III games support it.

Mechanically distinct transformations such as Mega forms and Gigantamax forms belong in `pokemon_forms`. Broad mechanics such as Dynamax can be represented here instead of creating redundant form rows for every Pokémon.

---

# External Resources and Glitches

## `resources`

Supplemental information and external links.

```text
id                  PK
title
description
resource_type
url
generation_id       FK -> generations.id, NULL allowed
game_id             FK -> games.id, NULL allowed
pokemon_id          FK -> pokemon.id, NULL allowed
```

Possible `resource_type` values:

- glitch
- guide
- video
- article
- reference

Examples include a Serebii reference or a YouTube demonstration of a Generation I glitch.

Resources remain separate from normal availability. For example, a glitch that permits an unusual Mew encounter should not automatically mark Mew as normally obtainable.

A later normalization pass may split source/publisher, media type, and topic/category if resource features become substantial. That is not required for the v1.1 data migration.

---

# Pokémon Verdant / pokeemerald-expansion

Pokémon Verdant should **not simply point to Generation VI**.

The project is based on Pokémon Emerald / Generation III and uses `pokeemerald-expansion`, but it can selectively enable mechanics and data introduced much later. Treating the whole project as Generation VI would incorrectly imply Generation VI rules wherever the custom game differs.

Instead, represent Verdant as a custom game profile based on Emerald:

```text
games

Emerald
- generation_id: Generation III
- region_id: Hoenn
- is_official: true
- base_game_id: NULL

Pokémon Verdant
- generation_id: Generation III
- region_id: Hoenn
- is_official: false
- base_game_id: Emerald
```

Then attach custom behavior to the Verdant game/profile.

Examples:

```text
pokemon_mechanics
Pokémon Verdant -> Mega Evolution -> enabled when/if added
Pokémon Verdant -> other later-generation mechanics -> as configured
```

Availability is also profile-specific:

```text
pokemon_availability
Pokémon Verdant -> Treecko -> obtainable
Pokémon Verdant -> Lotad -> obtainable
...
```

A Verdant-specific Pokédex can likewise be attached to the Verdant `game_id`.

This approach lets Verdant remain an Emerald/Hoenn enhancement while selectively incorporating modern quality-of-life features, Fairy support, later evolutions, regional forms, Mega Evolution, or other expansion features.

If a future builder needs exact per-game rules beyond the current tables, add game-specific override/configuration tables rather than assigning the custom game to an inaccurate official generation.

---

# Table Summary

1. `generations`
2. `regions`
3. `games`
4. `sprite_sets`
5. `pokemon`
6. `form_categories`
7. `pokemon_forms`
8. `types`
9. `form_types`
10. `type_effectiveness`
11. `pokemon_availability`
12. `evolution_methods`
13. `items`
14. `evolutions`
15. `pokedexes`
16. `pokedex_entries`
17. `mechanics`
18. `pokemon_mechanics`
19. `resources`

---

# v1.1 Migration Order

The schema is intentionally broader than the first migration. Pokémon Team Builder v1.1 does not need to populate every future-facing table immediately.

## Phase 1 — Core game structure (Completed)

Files:

```text
database/schema.sql
database/seeds/001-generation-1.sql
.gitignore
```

Implemented:

- [x] `generations`
- [x] `regions`
- [x] `games`
- [x] `sprite_sets`

Validation:

- [x] Generation I metadata seeded.
- [x] Kanto region seeded.
- [x] Red, Blue, and Yellow game profiles seeded.
- [x] Sprite sets seeded.
- [x] Game, generation, and region relationships verified.
- [x] Foreign key integrity verified.
- [x] SQLite integrity check passed.

The core game structure supports future official games and custom ROM hack profiles.

## Phase 2 — Pokémon and typing foundation

Add to:

```text
database/schema.sql
```

Create additional seed files under:

```text
database/seeds/
```

Implementation progress:

- [x] `types`
- [ ] `form_categories`
- [ ] `pokemon`
- [ ] `pokemon_forms`
- [ ] `form_types`
- [ ] `pokemon_availability`

Keep the original `public/data/gen1.json` available as the source used to verify the imported rows. Preserve it as a separate regression fixture before replacing runtime files with generated JSON.

## Phase 3 — evolution data

Add to:

```text
database/schema.sql
```

Tables:

```text
evolution_methods
items
evolutions
```

Recommended dedicated seed:

```text
database/seeds/004-generation-1-evolutions.sql
```

The exact seed number can be adjusted to match whatever seed files exist by that point.

This seed should contain explicit evolution edges. It should not infer targets from Dex order.

Example:

```text
Bulbasaur -> Ivysaur -> level 16
Ivysaur -> Venusaur -> level 32
Kadabra -> Alakazam -> trade
Pikachu -> Raichu -> item + Yellow starter note
```

The migration/import logic can read method/level/notes from `public/data/gen1.json`, but destination relationships must be explicit.

## Phase 4 — type effectiveness

After species, forms, and types are working, add:

```text
type_effectiveness
```

Do not copy every Pokémon `weaknesses` object into a permanent weakness table.

Instead:

1. Seed the Generation I type chart.
2. Calculate defensive multipliers from `form_types`.
3. Compare the calculated result against the existing `weaknesses` objects in `public/data/gen1.json`.
4. Keep the JSON values as migration/regression data until parity is confirmed.

## Phase 5 — Generation I import, validation and static export

- [ ] Implement reproducible Generation I imports from preserved source data.
- [ ] Verify 151 species, default forms, types, availability, evolutions and defensive calculations against the existing dataset.
- [ ] Implement read-only Python JSON exports with deterministic ordering and a documented versioned contract.
- [ ] Validate the complete export before replacing runtime JSON and run application regression tests.
- [ ] Ensure the production build consumes only public JSON and approved static assets; coordinate pinned application and JSDoc artifacts with Pokémon Companion.

## Phase 6 — later/future tables

Add when corresponding features need them:

```text
pokedexes
pokedex_entries
mechanics
pokemon_mechanics
resources
```

---

# v1.1 Success Condition

The important v1.1 goal is not to implement every future generation.

v1.1 data migration succeeds when a reproducible SQLite build generates validated JSON that preserves the existing Generation I builder’s user-visible behavior. The public application continues to read JSON, not SQLite. The broader release also requires nested-path integration and regression checks as described in the roadmap.

The migration should establish a stable relational model so future generations and custom profiles extend structured data rather than requiring another architectural rewrite.
