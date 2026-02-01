import os

DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql://netflix_user:netflix_pass@db:5432/netflix"
)

