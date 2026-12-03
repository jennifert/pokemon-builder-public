
PRAGMA foreign_keys = ON;

-- Generations

CREATE TABLE generations (
                             id INTEGER PRIMARY KEY,
                             number INTEGER NOT NULL UNIQUE,
                             name TEXT NOT NULL,
                             description TEXT,
                             asset_base_path TEXT
);

-- Regions

CREATE TABLE regions (
                         id INTEGER PRIMARY KEY,
                         name TEXT NOT NULL UNIQUE,
                         introduced_generation_id INTEGER,

                         FOREIGN KEY (introduced_generation_id)
                             REFERENCES generations(id)
);

-- Games and custom game profiles

CREATE TABLE games (
                       id INTEGER PRIMARY KEY,
                       slug TEXT NOT NULL UNIQUE,
                       name TEXT NOT NULL,
                       generation_id INTEGER NOT NULL,
                       region_id INTEGER,
                       is_official INTEGER NOT NULL DEFAULT 1
                           CHECK (is_official IN (0, 1)),
                       base_game_id INTEGER,

                       FOREIGN KEY (generation_id)
                           REFERENCES generations(id),

                       FOREIGN KEY (region_id)
                           REFERENCES regions(id),

                       FOREIGN KEY (base_game_id)
                           REFERENCES games(id),

                       CHECK (base_game_id IS NULL OR base_game_id != id)
    );

-- Sprite sets

CREATE TABLE sprite_sets (
                             id INTEGER PRIMARY KEY,
                             slug TEXT NOT NULL,
                             name TEXT NOT NULL,
                             generation_id INTEGER NOT NULL,

                             FOREIGN KEY (generation_id)
                                 REFERENCES generations(id),

                             UNIQUE (generation_id, slug)
);


-- Pokémon types

CREATE TABLE types (
                       id INTEGER PRIMARY KEY,
                       name TEXT NOT NULL UNIQUE,
                       introduced_generation_id INTEGER NOT NULL,

                       FOREIGN KEY (introduced_generation_id)
                           REFERENCES generations(id)
);
