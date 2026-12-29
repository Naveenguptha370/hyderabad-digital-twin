"""CLI script to migrate and seed the SQLite database."""

from app.core.database import SessionLocal, engine
from app.core.migrations import run_migrations
from app.services.seeder import seed_database


def main() -> None:
    applied = run_migrations(engine)
    db = SessionLocal()
    try:
        counts = seed_database(db, hours=72)
    finally:
        db.close()
    print(f"Migrations applied: {applied or 'none (up to date)'}")
    print(f"Seeded counts: {counts}")


if __name__ == "__main__":
    main()
