import imaplib
import email
import re
from email.utils import parsedate_to_datetime
from datetime import datetime, timezone

IMAP_HOST = 'imap.gmail.com'
MAX_AGE_MINUTES = 10

def fetch_opt(email_add, app_password):
    try:
        with imaplib.IMAP4_SSL(IMAP_HOST) as mail:
            mail.login(email_add, app_password)
            print('Connected to gmail!!!')
            mail.select('inbox')

            _, ids = mail.search(None, 'FROM "info@account.netflix.com"')
            ids = ids[0].split()

            if not ids:
                return None
            
            for msg_id in reversed(ids[-10:]):
                _, data = mail.fetch(msg_id, "(RFC822)")
                msg = email.message_from_bytes(data[0][1])      #type:ignore

                if _is_too_old(msg):
                    continue

                body = _get_body(msg)
                code = _extract_code(body)
                if code:
                    return code
        
        return None
    except Exception:
        raise

def _is_too_old(msg) -> bool:
    try:
        sent = parsedate_to_datetime(msg["Date"])
        if sent.tzinfo is None:
            sent = sent.replace(tzinfo=timezone.utc)
        age = (datetime.now(timezone.utc) - sent).total_seconds() / 60

        return age > MAX_AGE_MINUTES
    except Exception:
        return False # if we can't parse, don't skip it
    
def _get_body(msg):
    body = ""
    if msg.is_multipart():
        for part in msg.walk():
            if part.get_content_type() in ("text/plain", "text/html"):
                body += part.get_payload(decode=True).decode("utf-8", errors="ignore")
    else:
        body = msg.get_payload(decode=True).decode("utf-8", errors="ignore")
    
    return body

def _extract_code(text):
    # look near keywords first
    match = re.search(r'(?:code|verify|verification)[^\d]{0,40}(\d{4,6})', text, re.IGNORECASE)
    if match:
        return match.group(1)
    
    # fallback: any standalone 6-digit number
    match = re.search(r'\b(\d{6})\b', text)
    return match.group(1) if match else None