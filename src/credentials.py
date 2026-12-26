import keyring

SERVICE = 'netflix_otp'

def save_credentials():
    from os import environ
    from dotenv import load_dotenv
    load_dotenv()
    try:
        email = environ['EMAIL']
        password = environ['PASSWORD']
        
        keyring.set_password(SERVICE, 'email', email)
        keyring.set_password(SERVICE, 'app_password', password)
        print('Saved to Windows Credential Manager')
        return email, password
    
    except KeyError:
        raise ValueError('Environmental file is not properly configured.')
    except Exception:
        raise

def load_credentials():
    try:
        email = keyring.get_password(SERVICE, 'email')
        password = keyring.get_password(SERVICE, 'app_password')
        
        return email, password
    except Exception:
        raise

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