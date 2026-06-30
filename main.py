import os
from credentials import save_credentials, load_credentials, credentials_exist
from gmail import fetch_opt

def main():

    if not credentials_exist():
        save_credentials()

    email, pw = load_credentials()

    print(fetch_opt(email, pw))

if __name__ == '__main__':
    main()
    os.system('pause')