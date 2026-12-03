
PRAGMA foreign_keys = ON;

BEGIN TRANSACTION;

-- Generation I Pokémon types

INSERT INTO types (
    id,
    name,
    introduced_generation_id
)
VALUES
    (1, 'normal', 1),
    (2, 'fire', 1),
    (3, 'water', 1),
    (4, 'electric', 1),
    (5, 'grass', 1),
    (6, 'ice', 1),
    (7, 'fighting', 1),
    (8, 'poison', 1),
    (9, 'ground', 1),
    (10, 'flying', 1),
    (11, 'psychic', 1),
    (12, 'bug', 1),
    (13, 'rock', 1),
    (14, 'ghost', 1),
    (15, 'dragon', 1);

COMMIT;
