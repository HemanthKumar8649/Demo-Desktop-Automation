# utils.py
import json



def load_locators(filepath):
    with open(filepath, "r") as f:
        return json.load(f)

def get_element(driver, locator):
    try:
        return driver.find_element(locator["strategy"], locator["value"])
    except Exception as e:
        print(f"Element not found: {locator} — Error: {e}")
        return None

