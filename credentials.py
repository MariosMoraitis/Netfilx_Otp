import keyring
import getpass

SERVICE = 'netflix_otp'

def save_credentials():

    email = input("Gmail address: ").strip()
    password = getpass.getpass("App Password: ").strip()
    
    keyring.set_password(SERVICE, 'email', email)
    keyring.set_password(SERVICE, 'app_password', password)
    print('Saved to Windows Credential Manager')


def load_credentials():

    email = keyring.get_password(SERVICE, 'email')
    password = keyring.get_password(SERVICE, 'app_password')
    return email, password

def credentials_exist():

    email, pw = load_credentials()
    return email is not None and pw is not None

def delete_credentials():
    keyring.delete_password(SERVICE, "email")
    keyring.delete_password(SERVICE, "app_password")
    print("Credentials removed from Windows Credential Manager.")

if __name__ == '__main__':
    delete_credentials()