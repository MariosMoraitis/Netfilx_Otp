# Netflix OTP

A lightweight Windows utility that retrieves the latest Netflix verification code from Gmail.

It connects to Gmail with IMAP, searches recent messages from `info@account.netflix.com`, and prints a verification code when one is found.

## Features

- Automatically searches the Gmail inbox for recent Netflix verification emails
- Accepts 4–6 digit OTP values and ignores messages older than 10 minutes
- Creates a Python virtual environment and installs dependencies on first run
- Stores the Gmail address and app password securely with Windows Credential Manager
- Offers to remove saved credentials when the app exits

## Requirements

- Windows 10 or Windows 11
- Gmail account
- Gmail IMAP enabled
- A Gmail App Password
- Internet access

> You should use a Gmail App Password, not your normal account password.

## Setup

1. Clone or download this repository.
2. Copy `.env.example` to `.env`.
3. Add your Gmail address and App Password:

   ```env
   EMAIL=your-address@gmail.com
   PASSWORD=your-16-character-app-password
   ```

4. Run `Netflix_OTP.bat`.

The launcher will:

- Find or install Python 3.12
- Create a local `.venv` virtual environment
- Install dependencies from `requirements.txt`
- Start the OTP reader

## Usage

Run:

```powershell
.\Netflix_OTP.bat
```

The application will search the inbox and print the latest valid Netflix verification code. If no valid code is found, it prints `None`.

On exit, it asks whether to delete the saved credentials. Choose `y` to remove them from Windows Credential Manager or `n` to keep them for the next run.

## Manual Setup

You can also run the application from PowerShell:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe src\main.py
```

## Gmail Configuration

1. Enable 2-Step Verification on your Google account.
2. Open Google Account → **Security** → **App passwords**.
3. Generate an App Password for a custom app such as `Netflix OTP`.
4. Use the generated password in `.env`.

Your `.env` file is ignored by Git and should not be committed or shared.

## Project Structure

```text
Netflix_OTP/
├── src/
│   ├── credentials.py  # Windows Credential Manager integration
│   ├── gmail.py        # Gmail IMAP and OTP extraction
│   └── main.py         # Application entry point
├── .env.example
├── Netflix_OTP.bat     # Windows launcher
└── requirements.txt
```

## Security Notes

- Use an App Password instead of your Google account password.
- The app stores credentials in Windows Credential Manager through `keyring`.
- Saved credentials can be removed by choosing `y` after the app finishes.
- Never upload `.env`, screenshots containing credentials, or generated App Passwords.
