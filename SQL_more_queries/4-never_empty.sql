-- Creates the table id_not_null, whose id defaults to 1
-- id_not_null has an int id that defaults to 1 and a name
CREATE TABLE IF NOT EXISTS id_not_null (
    id INT DEFAULT 1,
    name VARCHAR(256)
);
