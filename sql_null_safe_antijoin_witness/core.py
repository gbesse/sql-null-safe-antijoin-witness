
import sqlite3
from contextlib import closing

def run(data):
    left,right=data["left"],data["right"]
    for group in (left,right):
        if not isinstance(group,list) or len(group)>10000 or any(v is not None and (type(v) is not int or abs(v)>10**12) for v in group):
            raise ValueError("keys")
    with closing(sqlite3.connect(":memory:")) as db:
        db.executescript("CREATE TABLE a(id INTEGER PRIMARY KEY, key INTEGER); CREATE TABLE b(key INTEGER); CREATE INDEX b_key ON b(key);")
        db.executemany("INSERT INTO a VALUES (?,?)",enumerate(left))
        db.executemany("INSERT INTO b VALUES (?)",((v,) for v in right))
        blocked=[r[0] for r in db.execute("SELECT id FROM a WHERE key NOT IN (SELECT key FROM b) ORDER BY id")]
        exists=[r[0] for r in db.execute("SELECT id FROM a WHERE NOT EXISTS (SELECT 1 FROM b WHERE b.key=a.key) ORDER BY id")]
    return dict(not_in_ids=blocked,not_exists_ids=exists)
