-- Lists all the cities of California, using a subquery
-- Find the id of California in a subquery, then its cities by id
SELECT id, name FROM cities
WHERE state_id = (SELECT id FROM states WHERE name = 'California')
ORDER BY id ASC;
