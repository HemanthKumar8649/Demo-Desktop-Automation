from time import sleep
import win32con
from appium import webdriver
from appium.options.windows import WindowsOptions
from appium.webdriver.appium_service import AppiumService
import win32gui
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as ec
from appium.webdriver.common.appiumby import AppiumBy
import os
import json

appium_service = AppiumService()

try:
    appium_service.start(args=["--port", "4730"])

    app_path = r"C:\Program Files\QSC\SystemNavigator\SystemNavigator.exe"

    windows_options = WindowsOptions()
    windows_options.load_capabilities({
        # "automationName": "windows",
        "platformName": "Windows",
        # "deviceName": "WindowsPC",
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

    wait.until(ec.element_to_be_clickable((AppiumBy.NAME,"Array Speaker"))).click()

    sleep(2)

    def hpf_json():
        with open("Result.json","r") as file:
            data = json.load(file)
            return data["Settings"]["High Pass Filter"]

    def hpf_result_json():
        with open("Result.json","r") as file:
            data = json.load(file)
            return data["Settings"]["HPF"]

    filters = hpf_json()
    filter_result = hpf_result_json()

    for hpf_flt, expected_result in zip(filters, filter_result):
        try:

            appium_driver.find_element(
                AppiumBy.XPATH, "(//Text[@Name='High Pass Filter']/ancestor::Custom)[last()-1]//Custom[2]"
            ).click()

            wait.until(ec.element_to_be_clickable((AppiumBy.NAME, hpf_flt))).click()

            # wait.until(ec.presence_of_element_located((AppiumBy.NAME, hpf_flt))).click()

            ancestor = appium_driver.find_element(AppiumBy.XPATH, "(//Text[@Name='High Pass "
                                                                  "Filter']/ancestor::Custom)[last()-1]")
            text_element = ancestor.find_elements(AppiumBy.XPATH, ".//Text")[1]
            result_txt = text_element.text
            print(f'result_txt: {result_txt}')

            if result_txt == expected_result:
                print(f"Test Pass ; Expected :{expected_result} - Got :{result_txt}")

            else:
                print(f"Test Fail ; Expected :{expected_result} - Got :{result_txt}")

        except Exception as e:
             print(f"High Pass Filter '{hpf_flt}' not found: {e}")

except KeyboardInterrupt:
    appium_service.stop()
    # pass

except Exception as e:
    print(e)

finally:
    os.system('taskkill /f /im "SystemNavigator.exe"')
    appium_service.stop()
    print("Appium Service closed successfully")