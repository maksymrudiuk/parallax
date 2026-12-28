#!/bin/sh
set -eu

export SQL_PASSWORD="$POSTGRES_PWD"
export PGPASSWORD="$POSTGRES_PWD"

sql() {
    temporal-sql-tool \
        --plugin postgres12 \
        --ep "$POSTGRES_SEEDS" \
        -p "$DB_PORT" \
        -u "$POSTGRES_USER" \
        "$@"
}

query() {
    database="$1"
    shift

    psql -X -h "$POSTGRES_SEEDS" -p "$DB_PORT" \
        -U "$POSTGRES_USER" -d "$database" \
        -v ON_ERROR_STOP=1 -Atc "$1"
}

init_schema() {
    db="$1"
    schema_dir="$2"

    # Initialize versioning only on a fresh database.
    version_table=$(query "$db" "SELECT to_regclass('public.schema_version') IS NOT NULL;")
    if [ "$version_table" = "f" ]; then
        sql --db "$db" setup-schema -v 0.0
    fi

    sql --db "$db" update-schema -d "$schema_dir"
}

init_schema "$DBNAME" /etc/temporal/schema/postgresql/v12/temporal/versioned
init_schema "$VISIBILITY_DBNAME" /etc/temporal/schema/postgresql/v12/visibility/versioned

# Preserve the official server startup and signal handling.
exec "$@"
