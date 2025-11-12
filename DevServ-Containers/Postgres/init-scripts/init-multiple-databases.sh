#!/bin/bash
set -e

# Create multiple databases
psql -v ON_ERROR_STOP=1 --username "$POSTGRES_USER" <<-EOSQL
    CREATE DATABASE dev_db;
    CREATE DATABASE test_db;
    CREATE DATABASE staging_db;
    CREATE DATABASE production_db;
    
    -- Grant privileges
    GRANT ALL PRIVILEGES ON DATABASE dev_db TO $POSTGRES_USER;
    GRANT ALL PRIVILEGES ON DATABASE test_db TO $POSTGRES_USER;
    GRANT ALL PRIVILEGES ON DATABASE staging_db TO $POSTGRES_USER;
    GRANT ALL PRIVILEGES ON DATABASE production_db TO $POSTGRES_USER;
EOSQL

echo "Multiple databases created successfully!"