import sqlite3
class Database:
    def __init__(self, path):
        self.conn=sqlite3.connect(path)
        self.conn.execute('CREATE TABLE IF NOT EXISTS scans(id INTEGER PRIMARY KEY, created TEXT DEFAULT CURRENT_TIMESTAMP, root TEXT, files INTEGER, issues INTEGER, report TEXT)'); self.conn.commit()
    def save_scan(self, root, files, issues, report):
        self.conn.execute('INSERT INTO scans(root,files,issues,report) VALUES(?,?,?,?)',(root,files,issues,report)); self.conn.commit()
    def history(self): return self.conn.execute('SELECT created,root,files,issues FROM scans ORDER BY id DESC LIMIT 20').fetchall()
