-- Creates the database hbtn_0d_2 and the user user_0d_2 who can only read it
-- Create hbtn_0d_2 only when it is missing
CREATE DATABASE IF NOT EXISTS hbtn_0d_2;
-- Create user_0d_2 with its password only when it is missing
CREATE USER IF NOT EXISTS 'user_0d_2'@'localhost' IDENTIFIED BY 'user_0d_2_pwd';
-- Give user_0d_2 only the SELECT privilege on hbtn_0d_2
GRANT SELECT ON hbtn_0d_2.* TO 'user_0d_2'@'localhost';
