# Python - Object-relational mapping

## Description
Two ways to work with a MySQL database from Python. Tasks 0 to 5 send SQL
queries with the `MySQLdb` module. Tasks 6 to 14 use the SQLAlchemy ORM: the
`states` and `cities` tables are mapped to the `State` and `City` classes, and
the scripts work with objects instead of writing SQL.

Every script takes the MySQL user name, password and database name as its
first three arguments, connects to `localhost` on port 3306, and does nothing
when imported.

## MySQLdb
| File | Description |
| --- | --- |
| `0-select_states.py` | Lists all states, sorted by id |
| `1-filter_states.py` | Lists the states whose name starts with an uppercase `N` |
| `2-my_filter_states.py` | Lists the states whose name matches the 4th argument, with the query built by `format` |
| `3-my_safe_filter_states.py` | Same as task 2, with the name passed as a query parameter so it is safe from SQL injection |
| `4-cities_by_state.py` | Lists all cities with the name of their state, in one query |
| `5-filter_cities.py` | Lists the cities of the state given as 4th argument, separated by `, ` |

`2-my_filter_states.py` is unsafe on purpose: an argument such as
`Arizona'; TRUNCATE TABLE states ; SELECT * FROM states WHERE name = '` runs
the extra statements. `3-my_safe_filter_states.py` lets `MySQLdb` escape the
value, so the same argument is only compared as a name.

## SQLAlchemy
| File | Description |
| --- | --- |
| `model_state.py` | `Base` and the `State` class, mapped to the `states` table |
| `model_city.py` | The `City` class, mapped to the `cities` table, with `state_id` linked to `states.id` |
| `7-model_state_fetch_all.py` | Lists all `State` objects, sorted by id |
| `8-model_state_fetch_first.py` | Prints the first `State`, or `Nothing` if the table is empty |
| `9-model_state_filter_a.py` | Lists the `State` objects whose name contains `a` |
| `10-model_state_my_get.py` | Prints the id of the `State` named by the 4th argument, or `Not found` |
| `11-model_state_insert.py` | Adds the `State` Louisiana and prints its id |
| `12-model_state_update_id_2.py` | Renames the `State` with id 2 to New Mexico |
| `13-model_state_delete_a.py` | Deletes every `State` whose name contains `a` |
| `14-model_city_fetch_by_state.py` | Lists every `City` as `<state name>: (<city id>) <city name>` |

## Usage
```
$ ./0-select_states.py root root hbtn_0e_0_usa
(1, 'California')
(2, 'Arizona')
$ ./5-filter_cities.py root root hbtn_0e_4_usa Texas
Dallas, Houston, Austin
$ ./11-model_state_insert.py root root hbtn_0e_6_usa
6
```

## Requirements
- MySQL 8.0
- `mysqlclient` (`MySQLdb`) 2.0
- SQLAlchemy 1.4
