from time import sleep
import win32con
from appium import webdriver
from appium.options.windows import WindowsOptions
from appium.webdriver.appium_service import AppiumService
import win32gui



appium_service = AppiumService()

try:
    appium_service.start(args=["--port", "4724"])

    # app_path = r"C:\Windows\System32\calc.exe"
    # app_path = r"C:\Windows\System32\notepad.exe"
    app_path = r"C:\Program Files\QSC\SystemNavigator\SystemNavigator.exe"

    windows_options = WindowsOptions()
    windows_options.load_capabilities({
        # "automationName": "windows",
        "platformName": "Windows",
        "deviceName": "WindowsPC",
        "app": app_path
    })

    print("Before creating session")
    driver = webdriver.Remote("http://127.0.0.1:4724", options=windows_options)
    print("After creating session")
    print(f"driver_capabilities: {driver.capabilities}")
    sleep(15)

    sys_nav_window = win32gui.FindWindow(None, "QSC System Navigator")
    sleep(30)

    first =  driver.find_element("name", "0.0 m")
# for i in range(1, 10):
#     name_str = f"{i}.0 m"
    name_str = "1.0 m"

    first.click()
    first_text = first.text
    print(first_text)

    pyperclip.copy(name_str)
    pyautogui.hotkey("ctrl", "v")
    pyautogui.hotkey("enter")

    second = driver.find_element("name", name_str).text

    if first_text == second:
        print(f"Test for {name_str} Passed")
    else:
        print(f"Test for {name_str} Failed")

except KeyboardInterrupt:
    appium_service.stop()
    # pass

except Exception as e:
    print(e)

finally:
    appium_service.stop()
    print("Appium Service closed successfully")