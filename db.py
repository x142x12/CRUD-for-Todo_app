from typing import List
from models import Todo

fake_db: List[Todo] = []

def get_db():
    return fake_db
