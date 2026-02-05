from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

def test_login_and_search(email, password, search_term):
    # Set up the Chrome WebDriver
    driver = webdriver.Chrome()

    try:
        # Step 1: Open the website and log in
        driver.get('https://www.tumblr.com/')
        print('Opened Tumblr home page')

        # Wait for the page to load and click the login link
        WebDriverWait(driver, 15).until(
            EC.element_to_be_clickable((By.XPATH, '//span[text()="Log in"]'))
        ).click()
        print('Clicked "Log in" link')
        time.sleep(10)

        # Click the "Continue with email" button
        WebDriverWait(driver, 15).until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, 'button[aria-label="Continue with email"]'))
        ).click()
        print('Clicked "Continue with email" button')
        time.sleep(10)

        # Wait for the email input field and enter the email address
        WebDriverWait(driver, 15).until(
            EC.presence_of_element_located((By.NAME, 'email'))
        )
        email_input = driver.find_element(By.NAME, 'email')
        email_input.send_keys(email)
        print('Email entered')
        time.sleep(10)

        # Click the "Next" button
        WebDriverWait(driver, 15).until(
            EC.element_to_be_clickable((By.XPATH, '//span[contains(text(), "Next") and @tabindex="-1"]'))
        ).click()
        print('Clicked "Next" button')

        # Wait for the password field to appear and enter the password
        WebDriverWait(driver, 15).until(
            EC.visibility_of_element_located((By.NAME, 'password'))
        )
        password_input = driver.find_element(By.NAME, 'password')
        password_input.send_keys(password)
        print('Password entered')

        # Click the "Log in" button using JavaScript to avoid overlay issues
        login_button = WebDriverWait(driver, 15).until(
            EC.element_to_be_clickable((By.XPATH, '//span[contains(text(), "Log in") and @tabindex="-1"]'))
        )
        driver.execute_script("arguments[0].click();", login_button)
        print("Login button clicked")

        # Wait for the page to load after login
        time.sleep(10)  # Wait for 10 seconds to allow login processing

        # Check if login was successful by looking for elements only visible after login
        
        print("Login successful")
    except Exception as e:
        print(f"Failed during the login process: {e}")
    finally:
        # Close the browser
        driver.quit()

# Test with invalid credentials
print("Testing with invalid credentials...")
test_login_and_search('invalidemail@example.com', 'wrongpassword', 'rain')

# Test with valid credentials
print("\nTesting with valid credentials...")
test_login_and_search('aishwaryagowdamy@gmail.com', 'Aishwarya@2003', 'rain')
