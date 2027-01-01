-- Creates the table unique_id, whose id defaults to 1 and must be unique
-- unique_id has a unique int id that defaults to 1 and a name
CREATE TABLE IF NOT EXISTS unique_id (
    id INT DEFAULT 1 UNIQUE,
    name VARCHAR(256)
);
