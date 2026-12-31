# SQL - Introduction

## Description
First steps with MySQL: creating and dropping databases and tables,
inserting, updating and deleting rows, and querying them with `WHERE`,
`ORDER BY`, `GROUP BY` and functions such as `COUNT` and `AVG`.

## Files
| File | Description |
| --- | --- |
| `0-list_databases.sql` | Lists all databases of the server |
| `1-create_database_if_missing.sql` | Creates the database `hbtn_0c_0` if it does not exist |
| `2-remove_database.sql` | Deletes the database `hbtn_0c_0` if it exists |
| `3-list_tables.sql` | Lists all tables of the current database |
| `4-first_table.sql` | Creates `first_table` (`id INT`, `name VARCHAR(256)`) if it does not exist |
| `5-full_table.sql` | Prints the full description of `first_table`, without `DESCRIBE` or `EXPLAIN` |
| `6-list_values.sql` | Lists all rows of `first_table` |
| `7-insert_value.sql` | Inserts the row `89`, `Best School` into `first_table` |
| `8-count_89.sql` | Counts the rows of `first_table` with `id = 89` |
| `9-full_creation.sql` | Creates `second_table` (`id`, `name`, `score`) and adds four rows |
| `10-top_score.sql` | Lists the score and name of every row, highest score first |
| `11-best_score.sql` | Lists the rows with a score of 10 or more, highest score first |
| `12-no_cheating.sql` | Sets Bob's score to 10, finding him by name |
| `13-change_class.sql` | Deletes the rows with a score of 5 or less |
| `14-average.sql` | Computes the average score as `average` |
| `15-groups.sql` | Counts the rows of each score as `number`, most common first |
| `16-no_link.sql` | Lists the rows that have a name, highest score first |

## Usage
The database name is passed to the `mysql` command:

```
$ cat 9-full_creation.sql | mysql -hlocalhost -uroot -p hbtn_0c_0
$ cat 10-top_score.sql | mysql -hlocalhost -uroot -p hbtn_0c_0
score	name
14	Bob
10	John
8	George
3	Alex
```

## DDL and DML
- DDL (Data Definition Language) defines the structure: `CREATE`,
  `ALTER`, `DROP`.
- DML (Data Manipulation Language) works on the rows: `SELECT`, `INSERT`,
  `UPDATE`, `DELETE`.

## Requirements
- Ubuntu 20.04 LTS, MySQL 8.0
- Every file starts with a comment describing the task, and every query
  has a comment just above it
- SQL keywords are in uppercase
