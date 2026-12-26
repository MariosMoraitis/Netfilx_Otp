import os
from credentials import save_credentials, load_credentials, credentials_exist, delete_credentials
from gmail import fetch_opt

def main():
    if not credentials_exist():
        print('No credentials, load from .env and saving them...')
        save_credentials()

    email, pw = load_credentials()

    print(fetch_opt(email, pw))

if __name__ == '__main__':
    os.system('cls' if os.name == 'nt' else 'clear')
    try:
        main()
    except (ValueError, Exception) as e:
        print(str(e))
    finally:
        try:
            delete_credentials()
        finally:
            input('Press enter to continue...')