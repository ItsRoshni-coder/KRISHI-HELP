import sqlite3, os
DB='backend/krishi_help.db'
os.makedirs('backend',exist_ok=True)
def conn():
    c=sqlite3.connect(DB); c.row_factory=sqlite3.Row; return c
def init():
    c=conn()
    c.executescript("""
    CREATE TABLE IF NOT EXISTS crops(id INTEGER PRIMARY KEY,crop_name TEXT,sowing_date TEXT,area_acres REAL DEFAULT 0,notes TEXT DEFAULT '');
    CREATE TABLE IF NOT EXISTS expenses(id INTEGER PRIMARY KEY,category TEXT,amount REAL,note TEXT DEFAULT '',created_at TEXT DEFAULT CURRENT_TIMESTAMP);
    CREATE TABLE IF NOT EXISTS activities(id INTEGER PRIMARY KEY,title TEXT,due_date TEXT);
    CREATE TABLE IF NOT EXISTS equipment(id INTEGER PRIMARY KEY,name TEXT UNIQUE,is_on INTEGER DEFAULT 0,mode TEXT DEFAULT 'SIMULATOR');
    CREATE TABLE IF NOT EXISTS soil(id INTEGER PRIMARY KEY,ph REAL,nitrogen REAL,phosphorus REAL,potassium REAL,organic_carbon REAL,notes TEXT DEFAULT '');
    """)
    for n in ['Water Pump','Sprinkler','Drip Irrigation','Farm Lights']:
        c.execute("INSERT OR IGNORE INTO equipment(name) VALUES(?)",(n,))
    c.commit();c.close()
