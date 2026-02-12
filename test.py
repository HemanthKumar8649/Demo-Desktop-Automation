# # test_app.py
# import time
# from appium import webdriver
# from appium.options.windows import WindowsOptions
# from utils import load_locators, get_element
#
# # Load locators from JSON
# locators = load_locators("locators.json")
#
# # Set desired capabilities
# options = WindowsOptions()
# options._caps = {
#     "platformName": "Windows",
#     "deviceName": "WindowsPC",
#     "app": "YourAppUserModelIdOrExePath"  # Replace with correct app ID or EXE path
# }
#
# # Connect to WinAppDriver
# print("Starting Appium session...")
# driver = webdriver.Remote("http://127.0.0.1:4723", options=options)
# time.sleep(3)
#
# # Use locators
# get_element(driver, locators["design_files"]).click()
# get_element(driver, locators["design_1"]).click()
# get_element(driver, locators["recall_button"]).click()
# time.sleep(3)
# get_element(driver, locators["mute_all_button"]).click()
#
# # Done
# print("✅ Test flow completed.")
# driver.quit()
#


# test_app.py
import time
from appium import webdriver
from appium.options.windows import WindowsOptions
from utils import load_locators, get_element

# Load locators from JSON
locators = load_locators("locators.json")

# Set desired capabilities
options = WindowsOptions()
options._caps = {
    "platformName": "Windows",
    "deviceName": "WindowsPC",
    "app": "YourAppUserModelIdOrExePath"  # Replace with correct app ID or EXE path
}

# Connect to WinAppDriver
print("Starting Appium session...")
driver = webdriver.Remote("http://127.0.0.1:4723", options=options)
time.sleep(3)

# Use locators
get_element(driver, locators["design_files"]).click()
get_element(driver, locators["design_1"]).click()
get_element(driver, locators["recall_button"]).click()
time.sleep(3)
get_element(driver, locators["mute_all_button"]).click()

# Done
print(" Test flow completed.")
driver.quit()




