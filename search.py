from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

def search_tumblr():
    # Set up the Chrome WebDriver
    driver = webdriver.Chrome()

    try:
        # Open the Tumblr home page
        driver.get('https://www.tumblr.com/')
        print('Opened Tumblr home page')

        # Wait for the search input to be interactable
        search_input = WebDriverWait(driver, 15).until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, 'input.NaqPB[name="q"]'))
        )

        # Click the search input to focus it
        search_input.click()
        print("Search input clicked")

        # Perform search by entering the search term "rain"
        search_input.send_keys("rain")
        time.sleep(10)
        search_input.send_keys(Keys.ENTER)
        print("Search term entered and search initiated")

        # Allow time for search results to load
        WebDriverWait(driver, 15).until(
            EC.presence_of_element_located((By.XPATH, '//div[contains(@class, "HsI7c")]'))
        )
        print("Search results loaded")
        time.sleep(15)

        
        # Check that search results are present
        results = driver.find_elements(By.XPATH, '//div[contains(@class, "HsI7c")]')
        assert len(results) > 0, "No search results found"

    except Exception as e:
        print(f"Search failed: {e}")
    finally:
        # Close the browser
        driver.quit()

# Run the search function
search_tumblr()
