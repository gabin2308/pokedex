import sqlite3, json
#gerer les chemins de fichiers de manière plus robuste  
from pathlib import Path
BASE_DIR = Path(__file__).resolve().parent
json_path = BASE_DIR / "static"/"data"/"pokemons.json"
schema_path = BASE_DIR / "schema.sql"
db_path = BASE_DIR / "database.db"

with open( json_path ) as f: 
     pokemons = json.load(f)

connection = sqlite3.connect(db_path)


with open(schema_path) as f:
    connection.executescript(f.read())

cur = connection.cursor()

for p in pokemons:
	cur.execute("INSERT INTO pokemons (Name, Type_1, Generation, Attack, Defense, Sp_Atk, Sp_Def, Speed, HP) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
        (p["Name"], p["Type_1"], p["Generation"], p["Attack"], p["Defense"], p["Sp_Atk"], p["Sp_Def"], p["Speed"], p["HP"])
    )

connection.commit()
connection.close()