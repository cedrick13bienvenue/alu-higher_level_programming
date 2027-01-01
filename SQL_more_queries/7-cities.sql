-- Creates the database hbtn_0d_usa and its table cities
-- Create hbtn_0d_usa only when it is missing
CREATE DATABASE IF NOT EXISTS hbtn_0d_usa;
-- cities has an auto generated primary key id, a state_id linked to states
-- and a required name
CREATE TABLE IF NOT EXISTS hbtn_0d_usa.cities (
    id INT UNIQUE AUTO_INCREMENT NOT NULL PRIMARY KEY,
    state_id INT NOT NULL,
    name VARCHAR(256) NOT NULL,
    FOREIGN KEY (state_id) REFERENCES hbtn_0d_usa.states(id)
);
