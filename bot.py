import os
import random
import time

from dotenv import load_dotenv
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import requests

load_dotenv()
API_URL = os.getenv("API_URL", "")

def run_rpa(term):
    driver = webdriver.Chrome()
    driver.get("https://www.wikipedia.org/")

    search_box = driver.find_element(By.ID, "searchInput")
    search_box.send_keys(term)
    search_box.send_keys(Keys.RETURN)
    wait = WebDriverWait(driver, 10)
    wait.until(EC.presence_of_element_located((By.ID, "mw-content-text")))

    paragraphs = driver.find_elements(By.CSS_SELECTOR, "#mw-content-text p")

    paragraph_text = ""
    for p in paragraphs:
        text = p.get_attribute("textContent").strip()
        if len(text) > 30:
            paragraph_text = text
            break
    driver.quit()
    response = requests.post(API_URL, json={"text": paragraph_text})
    return response.json()


subjects = [
    "AI",
    "World Cup",
    "SpaceX",
    "Bitcoin",
    "World Cup",
]
selected = random.choice(subjects)
result = run_rpa(selected)
print(result)