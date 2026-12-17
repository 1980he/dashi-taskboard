import sqlite3
con = sqlite3.connect('file:.data/taskboard.sqlite?mode=ro', uri=True, timeout=10)
print('--- rows ---')
for r in con.execute("SELECT substr(id,1,8), identifier, status, due_date, archived_at, version FROM tasks ORDER BY rowid"):
    print(r)
print('--- schema key lines ---')
for r in con.execute("SELECT sql FROM sqlite_master WHERE name='tasks'"):
    for line in r[0].splitlines():
        s = line.strip()
        if any(k in s.lower() for k in ('status', 'check', 'create table', 'due_date', 'archived')):
            print(s)
print('--- other tables ---')
for r in con.execute("SELECT name FROM sqlite_master WHERE type='table'"):
    print(r[0])