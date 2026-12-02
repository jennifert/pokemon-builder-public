
PRAGMA foreign_keys = ON;

BEGIN TRANSACTION;

-- Generation I

INSERT INTO generations (
    id,
    number,
    name,
    description,
    asset_base_path
)
VALUES (
           1,
           1,
           'Generation 1',
           'Pokémon Red, Blue, and Yellow',
           'img/generation-i/'
       );

-- Regions

INSERT INTO regions (
    id,
    name,
    introduced_generation_id
)
VALUES (
           1,
           'Kanto',
           1
       );

-- Official games

INSERT INTO games (
    id,
    slug,
    name,
    generation_id,
    region_id,
    is_official,
    base_game_id
)
VALUES
    (1, 'red', 'Red', 1, 1, 1, NULL),
    (2, 'blue', 'Blue', 1, 1, 1, NULL),
    (3, 'yellow', 'Yellow', 1, 1, 1, NULL);

-- Sprite sets

INSERT INTO sprite_sets (
    id,
    slug,
    name,
    generation_id
)
VALUES
    (1, 'red-blue', 'Red & Blue', 1),
    (2, 'yellow', 'Yellow', 1);

COMMIT;
