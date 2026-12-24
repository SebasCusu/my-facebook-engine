from engine import FacebookEngine
from datetime import datetime

def login_menu()-> None:
    # Authentication menu shown before the user has a session.
    print("Facebook Engine")
    print("\n[1] Register Account")
    print("[2] Login")
    
def main_menu(username):
    # Post menu shown once a user is registered or logged in.
    print(f"\nAccount: {username} ")
    print("[1] Create Post")
    print("[2] View Posts")
    print("[3] View Users Account Data")
    print("[4] Exit")
    
    
def user_session(eng: FacebookEngine, username: str) -> None:
    try:
        while True:
            print(f"\nWelcome, {username.capitalize()}")
            main_menu(username)

            option = int(input(": "))

            if option == 1:
                post_content = input("Post Content: ")
                post_date = datetime.now().strftime("%d/%m/%Y")
                eng.create_post(username, post_content, post_date)

            elif option == 2:
                posts = eng.view_feed()
                print(f"\nFeed: {posts}")

            elif option == 3:
                users_data = eng.account_data()
                print("\nUsers Account Data")
                print(users_data)

            elif option == 4:
                print("Leaving Facebook!")
                break

            else:
                print("Invalid option.")

    except Exception as e:
        print(e)
        
def main():
    try:
        eng = FacebookEngine()
        login_menu()

        option = int(input(": "))

        if option == 1:
            username = input("Username: ")
            password = input("Password: ")
            created_at = datetime.now().strftime("%d/%m/%Y")

            eng.register_account(username, password, created_at)

            user_session(eng, username)

        elif option == 2:
            username = input("Username: ")
            password = input("Password: ")

            if eng.login(username, password):
                user_session(eng, username)
            else:
                print("User not Found")

        else:
            print("Invalid option.")

    except Exception as e:
        print(f"Error: {e}")


if __name__ == '__main__':
    main() # Run the program
