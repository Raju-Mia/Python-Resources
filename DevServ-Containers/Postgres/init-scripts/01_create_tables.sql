-- init-scripts/01_create_tables.sql

-- Create a new schema
CREATE SCHEMA IF NOT EXISTS app_data AUTHORIZATION admin;

-- Switch to the schema
SET search_path TO app_data;

-- Create a users table
CREATE TABLE IF NOT EXISTS users (
    id SERIAL PRIMARY KEY,
    username VARCHAR(50) UNIQUE NOT NULL,
    email VARCHAR(100) NOT NULL,
    created_at TIMESTAMP DEFAULT NOW()
);
