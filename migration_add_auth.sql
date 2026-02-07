-- Migration to add authentication fields to users table
-- Run this inside your MySQL container to update the existing database

USE expense_db;

-- Add authentication columns to users table
ALTER TABLE users 
ADD COLUMN username VARCHAR(100) UNIQUE,
ADD COLUMN password_hash VARCHAR(255),
ADD COLUMN created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
ADD COLUMN last_login TIMESTAMP NULL;

-- Set default username for existing users (user_1, user_2, etc.)
-- Set default password hash for "changeme123" (users should change on first login)
UPDATE users 
SET username = CONCAT('user_', user_id),
    password_hash = '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LewY5GyYqNkL6A6HW'  -- bcrypt hash of "changeme123"
WHERE username IS NULL;

-- Make columns NOT NULL after setting defaults
ALTER TABLE users 
MODIFY COLUMN username VARCHAR(100) NOT NULL,
MODIFY COLUMN password_hash VARCHAR(255) NOT NULL;
