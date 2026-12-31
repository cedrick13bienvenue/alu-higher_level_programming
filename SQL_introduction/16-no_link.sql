-- Lists the records of the table second_table that have a name
-- Show the score and the name, highest score first, skipping empty names
SELECT score, name FROM second_table
WHERE name IS NOT NULL AND name != ''
ORDER BY score DESC;
