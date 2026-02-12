from time import sleep
import win32con
from appium import webdriver
from appium.options.windows import WindowsOptions
from appium.webdriver.appium_service import AppiumService
import win32gui
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as ec
from selenium.webdriver.common.by import By
from appium.webdriver.common.appiumby import AppiumBy
import os



appium_service = AppiumService()

try:
    appium_service.start(args=["--port", "4730"])

    app_path = r"C:\Program Files\QSC\SystemNavigator\SystemNavigator.exe"

    windows_options = WindowsOptions()
    windows_options.load_capabilities({
        # "automationName": "windows",
        "platformName": "Windows",
        "deviceName": "WindowsPC",
        "app": app_path
    })

    print("Before creating session")
    appium_driver = webdriver.Remote("http://127.0.0.1:4730", options=windows_options)
    print("After creating session")
    print(f"driver_capabilities: {appium_driver.capabilities}")


    sys_nav_window = win32gui.FindWindow(None, "QSC System Navigator")
    win32gui.ShowWindow(sys_nav_window, win32con.SW_RESTORE)
    win32gui.SetForegroundWindow(sys_nav_window)

    sleep(10)

    wait = WebDriverWait(appium_driver, 10)

    wait.until(ec.element_to_be_clickable((AppiumBy.NAME, 'Design Files'))).click()

    wait.until(ec.element_to_be_clickable((AppiumBy.NAME, "Testing"))).click()

    wait.until(ec.element_to_be_clickable((AppiumBy.NAME, "Recall"))).click()

    wait.until(ec.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID, "Content.Control.HeaderMenu"))).click()

    wait.until(ec.element_to_be_clickable((AppiumBy.NAME, "Control - List View"))).click()

    wait.until(ec.element_to_be_clickable((AppiumBy.NAME, "Array Speaker"))).click()

    # wait.until(ec.element_to_be_clickable((AppiumBy.XPATH,"//Text[@Name='High Pass Filter']/ancestor::Custom[9]//Custom[3]"))).click()

    # base = appium_driver.find_element(AppiumBy.XPATH, "//Text[@Name='High Pass Filter']./ancestor::Custom[9]")
    # second_text = base.find_element(AppiumBy.XPATH, "//Text[2]")
    # second_text.click()

    ancestors = appium_driver.find_elements(AppiumBy.XPATH, "//Text[@Name='High Pass Filter']/ancestor::Custom")

    if len(ancestors) > 8:
        # Select Ancestor 8
        target_ancestor = ancestors[8]

        # Find all child Custom elements inside this ancestor
        child_customs = target_ancestor.find_elements(AppiumBy.XPATH, ".//Custom")

        third_child = target_ancestor.find_elements(AppiumBy.XPATH, ".//Text")
        clicker = third_child[1]
        clicker.click()

        # Get the text values
        text_0 = third_child[0].text
        text_1 = third_child[1].text
    #
    #     print(f'text_0: {text_0}')
    #     print(f'text_1: {text_1}')
        # Click the second child Custom if available
        # if len(child_customs) >= 4:
        #     second_child = child_customs[4]
        #     print(
        #         f"Clicking second child Custom: Name={second_child.get_attribute('Name')} | ClassName={second_child.get_attribute('ClassName')}")
        #     second_child.click()
        #     printer = second_child.text
        #     print(f"printer : {printer}")


        # else:
        #     print("Less than 2 Custom children found inside Ancestor 8.")

    # else:
    #     print("Ancestor 8 does not exist.")
    #
    #
    wait.until(ec.element_to_be_clickable((AppiumBy.NAME, "80 Hz QSC Crossover"))).click()
    result = appium_driver.find_elements(AppiumBy.XPATH, "//Custom")
    print(f"Total Custom elements found 2: {len(result)}")

except KeyboardInterrupt:
    appium_service.stop()
    # pass

except Exception as e:
    print(e)

finally:
    os.system('taskkill /f /im "SystemNavigator.exe"')
    appium_service.stop()
    print("Appium Service closed successfully")