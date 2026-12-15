# Five snippets for Byte Bakery's next release (Python, sqlite3).
# u = the username typed, h = the password's hash, db = the database.

def find_user_a(db, u, h):
    return db.execute(f"SELECT id, username FROM users WHERE username = '{u}' "
                      f"AND pw_hash = '{h}'").fetchall()

def find_user_b(db, u, h):
    sql = "SELECT id, username FROM users WHERE username = '%s' AND pw_hash = '%s'" % (u, h)
    return db.execute(sql).fetchall()

def find_user_c(db, u, h):
    return db.execute("SELECT id, username FROM users WHERE username = ? AND pw_hash = ?",
                      (u, h)).fetchall()

def find_user_d(db, u, h):
    u = u.replace("'", "")                           # strip every quote first
    return db.execute(f"SELECT id, username FROM users WHERE username = '{u}' "
                      f"AND pw_hash = '{h}'").fetchall()

def list_customers_e(db, sort_by):
    if sort_by not in ("username", "email"):         # the only columns you may sort by
        sort_by = "username"
    return db.execute(f"SELECT username FROM users ORDER BY {sort_by}").fetchall()
