import sqlite3

class Database:
    # Owns all SQLite access: table setup, inserts and read queries.

    def __init__(self, db_name : str):
        self.db_name = db_name
    
        # Build tables on startup so a new database file is ready to use.
        self.create_users_table()
        self.create_posts_table()
        
    def create_users_table(self)-> None:
        with sqlite3.connect(self.db_name) as conn:
            cursor = conn.cursor()
            
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS users (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    username TEXT UNIQUE NOT NULL,
                    password TEXT NOT NULL,
                    created_at TEXT NOT NULL,
                    followers INTEGER NOT NULL,
                    following INTEGER NOT NULL
                )
                """)
        
    def create_posts_table(self)-> None:
        with sqlite3.connect(self.db_name) as conn:
            cursor = conn.cursor()
            
            cursor.execute("""
            CREATE TABLE IF NOT EXISTS posts (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username INTEGER NOT NULL,
                content TEXT NOT NULL,
                posted_at TEXT NOT NULL,
                likes INTEGER NOT NULL DEFAULT 0
            )
        """)
            
    def insert_user_data(self, username : str, password : str, created_at : str, followers : int=0, following : int=0)-> sqlite3.Error:
        # Returns the SQLite error on failure (e.g. duplicate username) instead of raising.
        try:
            with sqlite3.connect(self.db_name) as conn:
                cursor = conn.cursor()
                
                cursor.execute('''INSERT INTO users (username, password, created_at, followers, following)
                                VALUES (?, ?, ?, ?, ?)''', (username, password, created_at, followers, following))
        
        except sqlite3.Error as e:
            return e
        
    def insert_post_data(self, username : str, content : str, posted_at : str)-> bool:
        # True on success, False when the insert fails.
        try:
            with sqlite3.connect(self.db_name) as conn:
                cursor = conn.cursor()
                
                cursor.execute('''INSERT INTO posts (username, content, posted_at)
                                VALUES (?, ?, ?)''', (username, content, posted_at))
        except sqlite3.Error as e:
            print(e)
            return False
        
    def view_posts(self)-> list:
        # Raw post rows as tuples (id, username, content, posted_at, likes).
        with sqlite3.connect(self.db_name) as conn:
            cursor = conn.cursor()
            
            cursor.execute('SELECT * FROM posts')
            posts = cursor.fetchall()
            
            return posts
    
    def verificate_login(self, username : str, password : str)-> bool:
            # True only if a user row matches both fields.
            with sqlite3.connect(self.db_name) as conn:
                cursor = conn.cursor()

                cursor.execute("""
                    SELECT id FROM users
                    WHERE username = ? AND password = ?
                """, (username, password))

                user = cursor.fetchone()

            return user is not None
        
    def view_user_data(self)-> list:
        # Raw user rows as tuples (id, username, password, created_at, followers, following).
        with sqlite3.connect(self.db_name) as conn:
            cursor = conn.cursor()
            cursor.execute('SELECT * FROM users')
            
            user_data = cursor.fetchall()
            return user_data