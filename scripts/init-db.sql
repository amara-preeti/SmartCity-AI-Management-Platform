-- SmartCity AI Management Platform
-- Initial Database Initialization Script

CREATE EXTENSION IF NOT EXISTS "uuid-ossp";
CREATE EXTENSION IF NOT EXISTS "pgcrypto";

-- Grant privileges if necessary
GRANT ALL PRIVILEGES ON DATABASE smartcity_db TO smartcity_user;
