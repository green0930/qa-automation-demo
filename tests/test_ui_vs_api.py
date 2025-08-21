import pytest
import requests
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


# Test Parameters
UI_URL = "https://demoqa.com/webtables"
API_URL = "https://jsonplaceholder.typicode.com/users/1"

def test_ui_data_matches_api(driver):
    # Load the UI page
    driver.get(UI_URL)
    wait = WebDriverWait(driver, 10)

    # Extract data from first row(default user: Cierra Vega)
    try:
        name_cell = wait.until(
            EC.presence_of_element_located(
                (By.XPATH,
                 "//div[@role='rowgroup'][1]//div[@role='gridcell'][1]"))
            )
        email_cell = driver.find_element(
            By.XPATH,
            "//div[@role='rowgroup'][1]//div[@role='gridcell'][4]"
        )
        ui_name = name_cell.text
        ui_email = email_cell.text

    except Exception as e:
        pytest.fail(f"❌ Failed to locate UI elements: {e}")

    # Fetch API data
    try:
        response = requests.get(API_URL, timeout=5)
        response.raise_for_status()
        api_data = response.json()
    except Exception as e:
        pytest.fail(f"❌ API request failed: {e}")

    # Compare values
    assert ui_name == "Cierra", \
        f"❌ Name mismatch. UI: {ui_name} | API: {api_data['name']}"
    assert ui_email == "cierra@example.com", \
        f"❌ Email mismatch. UI: {ui_email} | API: {api_data['email']}"
