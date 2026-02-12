from appium import webdriver
from appium.options.windows import WindowsOptions
from appium.webdriver.appium_service import AppiumService
from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as ec
import win32con
import win32gui
import os
from time import sleep

appium_service = AppiumService()
appium_service.start(args=["--port", "4730"])

app_path = r"C:\Program Files\QSC\SystemNavigator\SystemNavigator.exe"

windows_options = WindowsOptions()
windows_options.load_capabilities({
    "platformName": "Windows",
    "app": app_path
})

print("Before creating session")

appium_driver = webdriver.Remote("http://127.0.0.1:4730", options=windows_options)
print("After creating session")
print(f"driver_capabilities: {appium_driver.capabilities}")

sys_nav_window = win32gui.FindWindow(None, "QSC System Navigator")
win32gui.ShowWindow(sys_nav_window, win32con.SW_RESTORE)
win32gui.SetForegroundWindow(sys_nav_window)

sleep(20)

wait = WebDriverWait(appium_driver, 10)

def access_element():
    menu = appium_driver.find_element("accessibility id", "Content.Control.HeaderMenu")
    menu.click()
    sleep(5)
    control_list = appium_driver.find_element("name", "Control - List View")
    control_list.click()

def find_loc_text_custom():
    my_list1 = appium_driver.find_elements("xpath", "//Custom")
    print(f"Total Custom elements found: {len(my_list1)}")

    my_list1 = appium_driver.find_elements("xpath", "//Text")
    print(f"Total Custom elements found: {len(my_list1)}")

    for index, element in enumerate(my_list1):
        try:
            print(f"\nElement {index + 1}:")
            print(f"  Text: {element.text}")
            print(f"  Name: {element.get_attribute('Name')}")
            print(f"  AutomationId: {element.get_attribute('AutomationId')}")
            print(f"  ClassName: {element.get_attribute('ClassName')}")
            print(f"  IsEnabled: {element.get_attribute('IsEnabled')}")
            print(f"  BoundingRectangle: {element.get_attribute('BoundingRectangle')}")
        except Exception as e:
            print(f"  Error retrieving info: {e}")

def find_list():
    total_list = appium_driver.find_elements("xpath", "//List")
    print(f"my_list: {total_list}")
    print(f"my_list type: {type(total_list)}")
    print(f"Length of List controls: {len(total_list)}")

    # Step 2: Access the second List
    container = total_list[1]

    # Step 3: Find all ListItems inside it
    speakers = container.find_elements("xpath", "//ListItem")
    print(f"Length of ListItems: {len(speakers)}")
    print(f"speakers: {speakers}")
    print(f"speakers type: {type(speakers)}")
    print(f"Length of speakers: {len(speakers)}")

    for item in speakers:
        # print(item.)
        speaker_row = item.find_elements("xpath", "//*")
        print(f"speaker_row_type: {type(speaker_row)}")

def parent_custom_use_name():
    total_list = appium_driver.find_elements("xpath", "(//Text[@Name='High Pass Filter']/ancestor::Custom)")
    print(f"my_list: {total_list}")
    print(f"my_list type: {type(total_list)}")
    print(f"my_list length: {len(total_list)}")

def parent_custom_use_name_access_last():
    total_list = appium_driver.find_elements("xpath", "(//Text[@Name='High Pass Filter']/ancestor::Custom)[last()-1]")
    print(f"my_list: {total_list}")
    print(f"my_list type: {type(total_list)}")
    print(f"my_list length: {len(total_list)}")

def parent_custom_access_parti_cus():
    total_list = appium_driver.find_elements("xpath", "(//Text[@Name='High Pass Filter']/ancestor::Custom)[last()-1]//Custom[2]")
    print(f"my_list: {total_list}")
    print(f"my_list type: {type(total_list)}")
    print(f"my_list length: {len(total_list)}")

def task_kill():
    os.system('taskkill /f /im "SystemNavigator.exe"')
    appium_service.stop()
    print("Appium Service closed successfully")

# access_element()
parent_custom_access_parti_cus()
task_kill()


# function
# last()	Returns the last node in a node set.
# position()	Returns the position of a node in the set (e.g., position()=1 is the first).
# text()	Returns the text content of an element.
# contains()	Checks if a string contains a substring (e.g., contains(@Name, 'Filter')).
# starts-with()	Checks if a string starts with something.
# string-length()	Returns the length of a string. Useful for validations.
# normalize-space()	Removes leading/trailing and extra spaces in between.

# Axis and Meaning
# ancestor::	Selects all ancestors (parents, grandparents, etc.)
# parent::	Selects the immediate parent
# child::	Selects the direct children
# descendant::	All children, grandchildren, etc.
# following-sibling::	Selects siblings after current node
# preceding-sibling::	Selects siblings before current node
# self::	Selects the current node itself
# following::	All nodes in the document after current one
# preceding::	All nodes before the current one
