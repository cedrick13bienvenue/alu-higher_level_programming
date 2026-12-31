-- Lists the number of records with the same score in the table second_table
-- Count the rows of each score, the most common score first
SELECT score, COUNT(*) AS number FROM second_table
GROUP BY score
ORDER BY number DESC;
