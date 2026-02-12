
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
    sleep(2)

    # len_back = appium_driver.find_element(
    #     AppiumBy.XPATH, "(//Text[@Name='Control - Drilldown']/ancestor::Custom[3])"
    # )
    # len_back.click()

    appium_driver.find_element(
        AppiumBy.XPATH,
        "(//Text[@Name='Control - Drilldown']/ancestor::Custom)[4]//Custom[2]"
    ).click()

    sleep(5)



    # # Find all Custom elements inside the ancestor
    # customs = ancestor.find_elements(AppiumBy.XPATH, ".//Custom")
    # print(f"Total Custom elements inside ancestor: {len(customs)}")
    #
    # # Print each Custom name
    # for i, custom in enumerate(customs):
    #     print(f"Custom[{i}] = {custom.get_attribute('Name')}")





    # text_element = ancestor.find_elements(AppiumBy.XPATH, ".//Custom")[2]
    # text_element.click()


    # click_back = len_back[2]
    # click_back.click()

    # print(f'len_back{len(ancestor)}')
    # print(f'type(len_back):{type(len_back)}')
    # print(f'len(len_back):{len(len_back)}')



    # wait.until(ec.element_to_be_clickable((AppiumBy.NAME, "80 Hz QSC Crossover"))).click()
    #
    # appium_driver.find_element(
    #     AppiumBy.XPATH, "(//Text[@Name='High Pass Filter']/ancestor::Custom)[last()-1]//Custom[2]"
    # ).click()
    #
    # sleep(5)


except KeyboardInterrupt:
    appium_service.stop()
    # pass

except Exception as e:
    print(e)

finally:
    os.system('taskkill /f /im "SystemNavigator.exe"')
    appium_service.stop()
    print("Appium Service closed successfully")