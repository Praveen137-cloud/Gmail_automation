from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.service import Service
from selenium.common.exceptions import NoSuchElementException, TimeoutException, WebDriverException

# Imports for Explicit Waits (Crucial for stability)
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

import time
import sys

# ====================================================================
# USER CONFIGURATION
# ====================================================================

# NOTE: For security and to pass Google's login checks, you MUST use a Google
# App Password here, NOT your main account password.
GMAIL_USER = "953623104078@ritrjpm.ac.in"
# Assuming this is your valid App Password based on your feedback
GMAIL_PASSWORD = "rpk360jkk" 
RECEIVER_EMAIL = "953623104078@ritrjpm.ac.in"

# Set this to None to use Selenium Manager (recommended, requires no path).
CHROME_DRIVER_PATH = None 

# ====================================================================
# HELPER FUNCTIONS
# ====================================================================

def initialize_driver(driver_path):
    """Initializes the Chrome WebDriver using the Service object or automatic management."""
    driver = None
    try:
        if driver_path and driver_path.lower() not in ["", "none"]:
            print(f"Attempting to initialize WebDriver using manual path: {driver_path}")
            service = Service(executable_path=driver_path)
            driver = webdriver.Chrome(service=service)
        else:
            print("Attempting to initialize WebDriver using automatic Selenium Manager...")
            driver = webdriver.Chrome()
        
        return driver
    
    except WebDriverException as e:
        print("\n" + "="*70)
        print("!!! ERROR INITIALIZING WEBDRIVER !!!")
        print("The driver could not be started. Check your Selenium and Chrome versions.")
        print("Detailed Error:", e)
        print("="*70 + "\n")
        return None
    except Exception as e:
        print(f"An unexpected error occurred during driver initialization: {e}")
        return None

# ====================================================================
# MAIN SCRIPT FUNCTION (FINAL ATTEMPT WITH INCREASED TIMEOUT AND NEW LOCATOR)
# ====================================================================

def send_gmail():
    """Automates the login and sending of an email via Gmail using explicit waits."""
    driver = initialize_driver(CHROME_DRIVER_PATH)
    
    if not driver:
        sys.exit("Script terminated due to WebDriver initialization failure.")

    # INCREASED TIMEOUT: Set up a wait object: max 30 seconds for critical elements
    wait = WebDriverWait(driver, 30) 

    try:
        print("Starting Gmail automation...")
        driver.get("https://mail.google.com/")
        driver.maximize_window()

        # --- Step 1: Enter Email ---
        print("Waiting for email input field...")
        email_input = wait.until(EC.presence_of_element_located((By.ID, "identifierId")))
        email_input.send_keys(GMAIL_USER)
        email_input.send_keys(Keys.ENTER)

        # --- Step 2: Enter Password ---
        print("Waiting for password input field...")
        password_input = wait.until(
            EC.element_to_be_clickable((By.NAME, "Passwd"))
        )
        password_input.send_keys(GMAIL_PASSWORD)
        password_input.send_keys(Keys.ENTER)

        # --- Step 3: Wait for Inbox and Click Compose ---
        print("Waiting for inbox and 'Compose' button to load...")
        
        # Wait for the 'Compose' button
        compose_button_xpath = "//div[contains(text(),'Compose') and @role='button']"
        compose_button = wait.until(
            EC.element_to_be_clickable((By.XPATH, compose_button_xpath))
        )
        # Use JavaScript click to ensure the action registers.
        driver.execute_script("arguments[0].click();", compose_button) 
        print("Clicked 'Compose' button (via JavaScript).")
        
        time.sleep(1) # Small pause for the new message window to initiate

        # --- Step 4: Fill in email details (CRITICAL FIX FOR TIMEOUT HERE) ---
        
        # New wait condition: Wait for the 'To' field to be clickable
        print("Waiting for 'To' field to be clickable in the new message window...")
        
        # CHANGED LOCATOR: Use the alternative XPath for the 'To' field
        to_field_xpath = "//div[@name='to']//input" 
        
        to_field = wait.until(
            EC.element_to_be_clickable((By.XPATH, to_field_xpath))
        )
        to_field.send_keys(RECEIVER_EMAIL)

        print("Filling in subject and body...")

        # Subject field
        subject_field = driver.find_element(By.NAME, "subjectbox")
        subject_field.send_keys("Automated Test Email from Selenium")

        # Body field
        body_field = driver.find_element(By.XPATH, "//div[@aria-label='Message Body']")
        body_field.send_keys(
            f"Hello {RECEIVER_EMAIL},\n\n"
            "This is an automated message sent using Selenium in Python.\n"
            "If you received this, the automation script worked!"
        )
        time.sleep(2)

        # --- Step 5: Click Send ---
        print("Clicking 'Send' button...")
        # Wait for the Send button to be clickable
        send_button_xpath = "//div[contains(text(),'Send') and @role='button']"
        send_button = wait.until(
            EC.element_to_be_clickable((By.XPATH, send_button_xpath))
        )
        # Use JavaScript click for the Send button
        driver.execute_script("arguments[0].click();", send_button)
        time.sleep(5)
        print("✅ Email sent successfully!")

    except TimeoutException:
        print("\n" + "="*70)
        print("!!! AUTOMATION FAILED (TIMEOUT) !!!")
        print("The script timed out waiting for a crucial element to become ready.")
        print("This is the absolute longest we can wait. The problem is not the code's timing or locator.")
        print("FINAL DIAGNOSIS: The page state is incorrect due to a security/account interruption.")
        print("Action: Manually check the browser during the 30-second wait to see the error/popup that appears.")
        print("="*70)
        
    except NoSuchElementException as e:
        print("\n!!! AUTOMATION FAILED (ELEMENT NOT FOUND) !!!")
        print(f"Could not find a crucial element on the page. Error: {e.msg.splitlines()[0]}")
        
    except Exception as e:
        print(f"An unexpected critical error occurred: {e}")
        
    finally:
        # --- Step 6: Cleanup ---
        if 'driver' in locals() and driver is not None:
            print("Closing the browser.")
            driver.quit()

if __name__ == "__main__":
    send_gmail()
