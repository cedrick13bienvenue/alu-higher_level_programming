-- Creates the table first_table in the current database if it is missing
-- first_table has an int id and a name of up to 256 characters
CREATE TABLE IF NOT EXISTS first_table (
    id INT,
    name VARCHAR(256)
);
