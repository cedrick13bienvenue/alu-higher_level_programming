-- Creates the database hbtn_0d_usa and its table states
-- Create hbtn_0d_usa only when it is missing
CREATE DATABASE IF NOT EXISTS hbtn_0d_usa;
-- states has an auto generated primary key id and a required name
CREATE TABLE IF NOT EXISTS hbtn_0d_usa.states (
    id INT UNIQUE AUTO_INCREMENT NOT NULL PRIMARY KEY,
    name VARCHAR(256) NOT NULL
);
