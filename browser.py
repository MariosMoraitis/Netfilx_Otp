from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

NETFLIX_URL = "https://www.netflix.com"
WAIT_TIMEOUT = 30

def get_driver():

    options = webdriver.ChromeOptions()
    options.add_experimental_option("detach", True)  # keep browser open after script ends
    options.add_argument("--profile-directory=Default")  # use your real Chrome profile
    options.add_argument(f"--user-data-dir=C:\\Users\\{__import__('os').getlogin()}\\AppData\\Local\\Google\\Chrome\\User Data")

    service = Service(ChromeDriverManager().install())
    return webdriver.Chrome(service=service, options=options)