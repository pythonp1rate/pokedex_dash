-- Run from project root with:
-- psql -h localhost -p 5433 -U postgres -d pokedex_db -f backend/app/init_db.sql

-- Droppa i rätt ordning (pokemon_moves först pga eventuell FK)
DROP TABLE IF EXISTS pokemon_moves;
DROP TABLE IF EXISTS moves;
DROP TABLE IF EXISTS pokemon;

CREATE TABLE pokemon (
    id          INTEGER,
    name        TEXT,
    form        TEXT,
    type1       TEXT,
    type2       TEXT,
    total       INTEGER,
    hp          INTEGER,
    attack      INTEGER,
    defense     INTEGER,
    "Sp. Atk"   INTEGER,
    "Sp. Def"   INTEGER,
    speed       INTEGER,
    generation  INTEGER
);

-- Kör psql från projektroten så att data/ finns
\copy pokemon FROM 'data/Pokemon.csv' DELIMITER ',' CSV HEADER

-- Moves-tabeller
CREATE TABLE moves (
    id          INTEGER PRIMARY KEY,
    name        TEXT,
    type        TEXT,
    category    TEXT,
    power       INTEGER,
    accuracy    INTEGER,
    pp          INTEGER
);

CREATE TABLE pokemon_moves (
    pokemon_id  INTEGER,
    move_id     INTEGER REFERENCES moves(id),
    PRIMARY KEY (pokemon_id, move_id)
);

\copy moves FROM 'data/moves.csv' DELIMITER ',' CSV HEADER
\copy pokemon_moves FROM 'data/pokemon_moves.csv' DELIMITER ',' CSV HEADER