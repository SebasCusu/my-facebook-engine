from database import Database

class FacebookEngine:
    # Bridges the CLI menus to the Database layer.
    def __init__(self):
        self.db = Database('facebook_db.db')
        
    def register_account(self, username : str, password : str, created_at : str)-> None:
        self.db.insert_user_data(str(username), str(password), str(created_at))
    
    def login(self, username : str, password : str)-> bool:
        user_exists = self.db.verificate_login(str(username), str(password))
        return user_exists
    
    def create_post(self, username : str, content : str, posted_at : str)-> None:
        # Prints the result so the user knows whether the post was saved.
        posted_correctly = self.db.insert_post_data(str(username), str(content), str(posted_at))
        if posted_correctly is not False:
            print("Post Uploaded Correctly!")
            
        else:
            print("Could Not Upload Post.")
    
    def view_feed(self)-> list:
        posts = self.db.view_posts()
        return posts
    
    def account_data(self)-> list:
        data = self.db.view_user_data()
        return data
    