# SQL - More queries

## Description
More MySQL: creating users and managing their privileges, table
constraints (`NOT NULL`, `DEFAULT`, `UNIQUE`, `PRIMARY KEY`, `FOREIGN KEY`),
subqueries, and reading several tables at once with `JOIN` and `LEFT JOIN`.

## Files
| File | Description |
| --- | --- |
| `0-privileges.sql` | Lists the privileges of `user_0d_1` and `user_0d_2` on localhost |
| `1-create_user.sql` | Creates `user_0d_1` with all privileges and the password `user_0d_1_pwd` |
| `2-create_read_user.sql` | Creates the database `hbtn_0d_2` and `user_0d_2`, who can only `SELECT` in it |
| `3-force_name.sql` | Creates `force_name`, whose `name` can't be null |
| `4-never_empty.sql` | Creates `id_not_null`, whose `id` defaults to 1 |
| `5-unique_id.sql` | Creates `unique_id`, whose `id` defaults to 1 and must be unique |
| `6-states.sql` | Creates the database `hbtn_0d_usa` and the table `states` |
| `7-cities.sql` | Creates the table `cities`, whose `state_id` is a foreign key to `states.id` |
| `8-cities_of_california_subquery.sql` | Lists the cities of California with a subquery instead of a join |
| `9-cities_by_state_join.sql` | Lists every city with the name of its state |
| `10-genre_id_by_show.sql` | Lists the shows that have a genre, with each genre id |
| `11-genre_id_all_shows.sql` | Lists every show with each genre id, or `NULL` |
| `12-no_genre.sql` | Lists the shows that have no genre |
| `13-count_shows_by_genre.sql` | Counts the shows of each genre, the most common first |
| `14-my_genres.sql` | Lists the genres of Dexter |
| `15-comedy_only.sql` | Lists the Comedy shows |
| `16-shows_by_genre.sql` | Lists every show with each of its genre names, or `NULL` |

## Usage
Tasks 10 to 16 use the `hbtn_0d_tvshows` dump:

```
$ echo "CREATE DATABASE hbtn_0d_tvshows;" | mysql -uroot -p
$ curl "https://s3.amazonaws.com/intranet-projects-files/holbertonschool-higher-level_programming+/274/hbtn_0d_tvshows.sql" -s | mysql -uroot -p hbtn_0d_tvshows
$ cat 15-comedy_only.sql | mysql -hlocalhost -uroot -p hbtn_0d_tvshows
title
New Girl
Silicon Valley
The Big Bang Theory
The Last Man on Earth
```

## Joins
- `JOIN` keeps only the rows that have a match in both tables.
- `LEFT JOIN` keeps every row of the left table and fills the missing side
  with `NULL`, which is how tasks 11, 12 and 16 find shows with no genre.

## Requirements
- Ubuntu 20.04 LTS, MySQL 8.0
- Every file starts with a comment describing the task, and every query
  has a comment just above it
- SQL keywords are in uppercase
