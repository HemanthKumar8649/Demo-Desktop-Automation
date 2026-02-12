
import time
import sys
from appium import webdriver
from appium.options.windows import WindowsOptions
from utils import load_locators, get_element
from appium.webdriver.appium_service import AppiumService
import pyautogui
import pyperclip

class NumpadTest:
    def __init__(self, driver, locators, area_name, control_name, button_test, unit):
        self.driver = driver
        self.locators = locators
        self.area_name = area_name
        self.control_name = control_name
        self.button_test = button_test
        self.unit = unit

        # Validate unit
        if unit == "Metric":
            self.unit_string = "m"
        else:
            raise ValueError(f"Unsupported unit: {unit}")

        # Run the test
        if button_test == "NumberButtons":
            self.numpad_numbers_validation()
        else:
            raise ValueError(f"Unsupported button test: {button_test}")

    def numpad_numbers_validation(self):
        """Test numbers 1 to 10 on the control using key press simulation."""
        time.sleep(10)
        if self.area_name == "Stage" and self.control_name == "Left End (X)":
            print(f" Starting numpad test: {self.area_name} ,{self.control_name}")
            target = get_element(self.driver, self.locators["Stage_Left End(X)"])
            test = target.text
            print(test)
            target.click()
            target.send_keys("3")    #IsKeyboardFocusable = True and Controltype = 50006


            # for i in range(1, 2):
            #     print(f"Typing: {i}")
            #
            #     target.click()
            #     target.send_keys(str(i))
            #     target.send_keys("\ue007")  # Press Enter
            #     time.sleep(0.5)
            #
            #     text = target.text  #  FIXED: Use property, not method
            #     if str(i) + "" + self.unit_string in text:
            #         print(f"{i} verified in Stage_Incline")
            #     else:
            #         print(f"{i} not found in Stage_Incline")
            #
            #     # Clear (simulate backspace)
            #     target.click()
            #     target.send_keys("\ue003" * len(str(i)))  # Press backspace multiple times


def setup_driver(app_path):
    """Setup Appium driver for WinAppDriver."""
    appium_service = AppiumService()

    appium_service.start(args=["--port", "4724"])

    windows_options = WindowsOptions()
    windows_options.load_capabilities({
        # "automationName": "windows",
        "platformName": "Windows",
        "deviceName": "WindowsPC",
        "app": app_path
    })

    print("Before creating session")
    return  webdriver.Remote("http://127.0.0.1:4724", options=windows_options)



# MAIN
if __name__ == "__main__":
    # Configurable test parameters
    area_name = "Stage"
    control_name = "Left End (X)"
    button_test = "NumberButtons"
    unit = "Metric"

    try:
        print(" Launching app...")
        driver = setup_driver(r"C:\Program Files\QSC\SystemNavigator\SystemNavigator.exe")
        time.sleep(10)

        locators = load_locators("locators.json")

        print(" Starting test...")
        NumpadTest(driver, locators, area_name, control_name, button_test, unit)

    except Exception as e:
        print(f" Test execution failed: {e}")

    finally:
        driver.quit()
        print(" Appium session closed.")


