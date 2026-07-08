import sqlite3

DB_NAME='IMDB.db'

def init_db():
    conn=sqlite3.connect(DB_NAME)
    conn.close()

# init_db()

def creat_table():
    query='''CREATE TABLE IF NOT EXISTS movies
    (id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT,
    year INTEGER,
    country TEXT,
    imdb_rate REAL

    )
          '''
    conn=sqlite3.connect(DB_NAME)
    cursor=conn.cursor()
    cursor.execute(query)
    conn.commit()
    conn.close()

# creat_table()

def inser_record(title,year,country,imdb_rate):
    query='''INSERT INTO movies(title,year,country,imdb_rate)
           VALUES(?,?,?,?)
          '''
    conn=sqlite3.connect(DB_NAME)
    cursor=conn.cursor()
    cursor.execute(query,(title,year,country,imdb_rate))
    conn.commit()
    conn.close()

def select_all_record():
    query='SELECT * FROM movies'
    conn=sqlite3.connect(DB_NAME)
    cursor=conn.cursor()
    rows=cursor.execute(query).fetchall()
    conn.close()
    return rows

# print(select_all_record())
# inser_record('god father3',1997,'USA,ITALY',9.3)
# inser_record('god of city',2005,'Brazil',8.9)