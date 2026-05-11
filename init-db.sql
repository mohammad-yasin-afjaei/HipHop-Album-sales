-- Initialize database with timezone support
-- This file runs automatically when PostgreSQL container starts

CREATE EXTENSION IF NOT EXISTS "uuid-ossp";
CREATE EXTENSION IF NOT EXISTS "pg_trgm";

-- Set timezone
ALTER DATABASE postgres SET timezone = 'Asia/Tehran';
