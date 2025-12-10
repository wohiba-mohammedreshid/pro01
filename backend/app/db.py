import os
from databases import Database

DATABASE_URL = os.getenv('DATABASE_URL', 'postgresql://inventory:inventory@postgres:5432/inventory')
database = Database(DATABASE_URL)
