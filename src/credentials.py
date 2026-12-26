import keyring
# import getpass

SERVICE = 'netflix_otp'

def save_credentials():
    from os import environ
    from dotenv import load_dotenv
    load_dotenv()
    try:
        # email = input("Gmail address: ").strip()
        # password = getpass.getpass("App Password: ").strip()
        
        keyring.set_password(SERVICE, 'email', environ['EMAIL'])
        keyring.set_password(SERVICE, 'app_password', environ['PASSWORD'])
        print('Saved to Windows Credential Manager')
    except Exception:
        raise

def load_credentials():
    try:
        email = keyring.get_password(SERVICE, 'email')
        password = keyring.get_password(SERVICE, 'app_password')

        # if email is None or password is None:
        #     raise ValueError('No credentials found.')
        
        return email, password
    except Exception:
        raise

def credentials_exist() -> bool:
    email, pw = load_credentials()
    return email is not None and pw is not None

def delete_credentials():
    _select = input('Do you wish to delete existing credentials? (y/n)\n> ').strip().lower()
    if _select != 'y':
        return
    try:
        keyring.delete_password(SERVICE, "email")
        keyring.delete_password(SERVICE, "app_password")
        print("Credentials removed from Windows Credential Manager.")
    except Exception as e:
        print(f"Couldn't delete credentials: {str(e)}")