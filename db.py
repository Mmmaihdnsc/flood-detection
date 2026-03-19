import sqlite3
con=sqlite3.connect('data.db')
cur=con.cursor()
cur.execute('''CREATE TABLE area(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT ,lat REAL ,lon REAL)''')  
cur.execute('''CREATE TABLE river(   
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT ,lat REAL,lon REAL)''')  
cur.execute('''CREATE TABLE people(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT ,area TEXT,phno INTEGER)''')  
con.commit()

# -------------------------
# Insert Areas
# -------------------------
areas = [
    ("T Nagar", 13.0405, 80.2360),
    ("Adyar", 13.0090, 80.2570),
    ("Anna Nagar", 13.0820, 80.2200),
    ("Velachery", 12.9780, 80.2240)
]
cur.executemany("INSERT OR IGNORE INTO area (name, lat, lon) VALUES (?, ?, ?)", areas)

# -------------------------
# Insert Rivers
# -------------------------
rivers = [
    ("Cooum River", 13.0827, 80.2707),
    ("Adyar River", 13.0067, 80.2570),
    ("Kosasthalaiyar River", 13.2000, 80.3000)
]
cur.executemany("INSERT OR IGNORE INTO river (name, lat, lon) VALUES (?, ?, ?)", rivers)

# -------------------------
# Insert People
# -------------------------
people = [
    ("hema", "T Nagar", "+919342405953"),
    ("sarvesh", "Adyar", "+917868888380"),
    ("gokul", "Anna Nagar", "+917708320499")

]
cur.executemany("INSERT OR IGNORE INTO people (name, area, phno) VALUES (?, ?, ?)", people)

# -------------------------
# Commit changes
# -------------------------
con.commit()

