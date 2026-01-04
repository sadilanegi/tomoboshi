# PostGIS Setup Instructions

## Current Situation

Your PostgreSQL database is running **PostgreSQL 14**, but the installed PostGIS version (3.6.1) only supports **PostgreSQL 17 and 18**.

## Options to Enable PostGIS

### Option 1: Upgrade PostgreSQL (Recommended)

Upgrade to PostgreSQL 17 or 18 to use PostGIS 3.6:

```bash
# Stop PostgreSQL 14
brew services stop postgresql@14

# Install PostgreSQL 17
brew install postgresql@17

# Start PostgreSQL 17
brew services start postgresql@17

# Create new database
createdb tomoboshi

# Enable PostGIS
psql -d tomoboshi -c "CREATE EXTENSION IF NOT EXISTS postgis;"

# Verify PostGIS
psql -d tomoboshi -c "SELECT PostGIS_version();"
```

**Note:** You'll need to migrate your existing data from PostgreSQL 14 to 17.

### Option 2: Install PostGIS for PostgreSQL 14

If you need to stay on PostgreSQL 14, you'll need to install a compatible PostGIS version:

```bash
# This may require building from source or finding a compatible version
# PostGIS 3.4 or earlier versions support PostgreSQL 14
```

### Option 3: Manual Symlink (Advanced)

If you want to try using PostGIS 3.6 with PostgreSQL 14 (not recommended, may cause issues):

```bash
# Create symlinks (requires sudo)
sudo ln -sf /usr/local/Cellar/postgis/3.6.1_1/share/postgresql@17/extension/* /usr/local/share/postgresql@14/extension/
```

**Warning:** This is not officially supported and may cause compatibility issues.

## Verify PostGIS Installation

Once PostGIS is enabled, verify it works:

```bash
psql -d tomoboshi -c "SELECT PostGIS_version();"
```

You should see output like: `3.6.1`

## After Enabling PostGIS

1. The location field in the User model will work automatically
2. Spatial query endpoints will be functional:
   - `GET /users/near/{latitude}/{longitude}?radius_km=10`
   - `GET /users/within/{latitude}/{longitude}/{max_distance_km}`

## Current Status

- ✅ Code structure is ready for PostGIS
- ✅ GeoAlchemy2 and Shapely are installed
- ⚠️ PostGIS extension needs to be enabled in the database
- ⚠️ PostgreSQL version compatibility issue needs to be resolved

