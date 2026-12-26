import os
from credentials import save_credentials, load_credentials, delete_credentials
from gmail import fetch_opt

def main():
    email, pw = load_credentials()
    if email is None or pw is None:
        print('No credentials, loading from .env and saving them...')
        email, pw = save_credentials()

    print(fetch_opt(email, pw))

if __name__ == '__main__':
    os.system('cls' if os.name == 'nt' else 'clear')
    try:
        main()
    except (ValueError, Exception) as e:
        print(f"Faced error!!!\n{str(e)}")
    finally:
        try:
            delete_credentials()
        finally:
            input('Press enter to continue...')