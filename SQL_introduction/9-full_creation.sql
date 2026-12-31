-- Creates the table second_table and adds four rows to it
-- second_table has an int id, a name of up to 256 characters and an int score
CREATE TABLE IF NOT EXISTS second_table (
    id INT,
    name VARCHAR(256),
    score INT
);
-- Add John, Alex, Bob and George with their scores
INSERT INTO second_table (id, name, score) VALUES
    (1, 'John', 10),
    (2, 'Alex', 3),
    (3, 'Bob', 14),
    (4, 'George', 8);
