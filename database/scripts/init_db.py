"""
Initialize the Pokémon Team Builder development database.

Development and learning notes:
    This script was developed with guidance from OpenAI's ChatGPT
    in December 2026, before completing my Python Development II
    course at Durham College.

    The majority of the script was written incrementally through
    guided exercises, independent coding, debugging, and testing.

    More advanced sections, including safe database replacement,
    exception handling, and the main entry point, were implemented
    using AI-provided code and accompanying explanations.

    This script serves as both a project utility and a practical
    learning resource for developing my Python skills.
"""
import sqlite3
import shutil
import tempfile

from pathlib import Path
from contextlib import closing

DATABASE_DIR = Path(__file__).resolve().parent.parent
SCHEMA_PATH = DATABASE_DIR / "schema.sql"
SEEDS_DIR = DATABASE_DIR / "seeds"
DATABASE_PATH = DATABASE_DIR / "pokemon-builder.sqlite"
BACKUP_DIR = Path.home() / "pokemon-builder-backups"

def read_sql_file(file_path):
    """Read the contents of a SQL file."""
    print(f"Reading {file_path.name}")
    sql = file_path.read_text(encoding="utf-8")
    return sql

def execute_sql_file(connection, file_path):
    """ Read and execute a SQL file. """
    sql = read_sql_file(file_path)
    connection.executescript(sql)

def validate_database(connection):
    """ Validate database foreign keys and integrity. """
    print("Checking foreign keys...")
    violations = connection.execute("PRAGMA foreign_key_check;").fetchall()
    if violations:
        raise RuntimeError(
            f"Foreign key violations found: {violations}"
        )
    else:
        print("Foreign key check passed.")

    print("Checking database integrity...")
    integrity = connection.execute("PRAGMA integrity_check;").fetchall()
    if integrity == [("ok",)]:
        print("Database integrity check passed.")
    else:
        raise RuntimeError(
            f"Database integrity is NOT okay: {integrity}"
        )

def build_database(connection):
    """ Build and validate the database. """
    connection.execute("PRAGMA foreign_keys = ON;")
    execute_sql_file(connection, SCHEMA_PATH)
    print("Database schema created successfully.")
    
    tables = connection.execute("SELECT name FROM sqlite_master WHERE type = 'table' ORDER BY name;").fetchall()
    print(f"Found {len(tables)} tables.")
    print(tables)
    
    seed_files = sorted(SEEDS_DIR.glob("*.sql"))
    print(f"Found {len(seed_files)} seed files.")
    for seed_file in seed_files:
        print(f"Seeding {seed_file.name}")
        execute_sql_file(connection, seed_file)
        print(f"Finished seeding {seed_file.name}.")
    
    games = connection.execute("SELECT * FROM games;").fetchall()
    print(f"Found {len(games)} games.")
    print(games)
    
    types = connection.execute("SELECT * FROM types;").fetchall()
    print(f"Found {len(types)} types.")
    print(types)
    
    validate_database(connection)
    print("All database checks passed!")

def check_database_files(database_path):
    """ Check for SQLite auxiliary files. """
    suffixes = ("-wal", "-shm", "-journal")

    for suffix in suffixes:
        auxiliary_path = database_path.with_name(
            database_path.name + suffix
        )

        if auxiliary_path.exists():
            raise RuntimeError(
                f"SQLite auxiliary file found: {auxiliary_path}"
            )
def backup_database(database_path):
    """ Create a backup of the existing database. """
    check_database_files(database_path)
    db_exists = database_path.exists()
    
    if db_exists:
        print("Existing database found.")
        BACKUP_DIR.mkdir(parents=True, exist_ok=True)
        backup_folder = Path(
            tempfile.mkdtemp(
                prefix="backup-",
                dir=BACKUP_DIR
            )
        )
        backup_path = backup_folder / database_path.name
        print(f"Backup destination: {backup_path}")
        shutil.copy2(database_path, backup_path)
        print("Validating backup...")
        with closing(sqlite3.connect(
            f"{backup_path.as_uri()}?mode=ro",
            uri=True
        )) as connection:
            validate_database(connection)
        print(f"Backup successfully created: {backup_path}")
    else:
        print("No existing database found.")

# Define the confirmation function
def confirm_rebuild(database_path):
    """ Ask the user to confirm rebuilding an existing database. """
    if not database_path.exists():
        return True

    print(f"Warning: {database_path} will be rebuilt.")
    confirmation = input("Type REBUILD to continue: ")

    if confirmation == "REBUILD":
        return True
    else:
        return False

# Install Database
def install_database(temp_database_path, database_path):
    """ Safely install the newly built database. """
    check_database_files(temp_database_path)
    backup_database(database_path)
    check_database_files(database_path)

    print("Installing new database...")
    temp_database_path.replace(database_path)
    print(f"Database successfully installed: {database_path}")

def main():
    """ Run the database initialization process. """
    try:
        confirmed = confirm_rebuild(DATABASE_PATH)

        if not confirmed:
            print("Database rebuild cancelled.")
            return 0

        with tempfile.TemporaryDirectory(
            prefix=".db-build-",
            dir=DATABASE_DIR
        ) as temp_dir:
            temp_database_path = Path(temp_dir) / DATABASE_PATH.name
            print(temp_database_path)

            with closing(sqlite3.connect(temp_database_path)) as connection:
                print("Connected to SQLite")
                build_database(connection)

            install_database(temp_database_path, DATABASE_PATH)

        print("Database initialization completed successfully.")
        return 0

    except (OSError, sqlite3.Error, RuntimeError) as error:
        print(f"Database initialization failed: {error}")
        return 1

    except (KeyboardInterrupt, EOFError):
        print("\nDatabase initialization interrupted.")
        return 1


if __name__ == "__main__":
    raise SystemExit(main())