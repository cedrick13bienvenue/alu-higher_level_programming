-- Creates the table force_name, whose name can't be null
-- force_name has an int id and a required name
CREATE TABLE IF NOT EXISTS force_name (
    id INT,
    name VARCHAR(256) NOT NULL
);
