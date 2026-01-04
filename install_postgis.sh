#!/bin/bash
# PostGIS Installation Script for PostgreSQL 14
# Run this script with: sudo bash install_postgis.sh

set -e

INSTALL_DIR="/tmp/postgis-install"
PG_LIB_DIR="/usr/local/lib/postgresql@14"
PG_EXT_DIR="/usr/local/share/postgresql@14/extension"

echo "Installing PostGIS 3.4.0 for PostgreSQL 14..."

# Copy library files
echo "Copying library files..."
cp -v $INSTALL_DIR$PG_LIB_DIR/*.so $PG_LIB_DIR/

# Copy extension files
echo "Copying extension files..."
cp -rv $INSTALL_DIR$PG_EXT_DIR/* $PG_EXT_DIR/

echo "PostGIS installation complete!"
echo ""
echo "Now enable PostGIS in your database:"
echo "  psql -d tomoboshi -c 'CREATE EXTENSION IF NOT EXISTS postgis;'"
echo "  psql -d tomoboshi -c 'SELECT PostGIS_version();'"

