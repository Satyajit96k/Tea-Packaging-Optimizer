"""
Compatibility wrapper for DB seeding.
Relocated to app/database/seed.py
"""

import asyncio
from app.database.seed import seed

if __name__ == "__main__":
    asyncio.run(seed())
