"""CLI script to create a hot consistent SQLite database backup."""

from app.core.config import get_settings
from app.core.database import backup_sqlite_database


def main() -> None:
    settings = get_settings()
    backup_path = backup_sqlite_database(settings.sqlite_db_path, settings.sqlite_backup_dir)
    print(f"SQLite backup created at: {backup_path}")


if __name__ == "__main__":
    main()
