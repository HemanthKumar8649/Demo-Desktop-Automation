from time import sleep
import win32con
from PIL.ImageChops import Image
from appium import webdriver
from appium.options.windows import WindowsOptions
from appium.webdriver.appium_service import AppiumService
import win32gui
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as ec
from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.common.by import By
import os


from PIL import Image
from io import BytesIO
from time import sleep
import numpy as np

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

    wait.until(ec.element_to_be_clickable((AppiumBy.NAME, "EQ/Filters"))).click()

    sleep(5)

#--------------------------------------filter_display using index--------------------------------------------
    def filter_display():
        filter_display1 = appium_driver.find_element(
            AppiumBy.XPATH,
            "(//Text[@Name='Composite']/ancestor::Custom)[last()-1]"
        )
        individual = filter_display1.find_element(AppiumBy.XPATH, ".//Custom[2]")
        individual.click()
        sleep(3)

        both = filter_display1.find_element(AppiumBy.XPATH, ".//Custom[3]")
        both.click()
        sleep(3)

        composite = filter_display1.find_element(AppiumBy.XPATH, ".//Custom[4]")
        composite.click()
        sleep(3)

        # toggle_state = child_custom.get_attribute("Toggle.ToggleState")
        # print(f"Toggle state: {toggle_state}")
        #
        # # Verify if it's selected
        # is_selected = child_custom.get_attribute("IsSelected")
        # if is_selected == 'true':
        #     print("Composite is selected.")
        # else:
        #     print("Composite is not selected.")




    def filter_display_verification():




        filter_display = appium_driver.find_element(
            AppiumBy.XPATH,
            "(//Text[@Name='Composite']/ancestor::Custom)[last()-1]"
        )
        individual = filter_display.find_element(AppiumBy.XPATH, ".//Custom[2]")
        individual.click()


        loc = individual.location
        size = individual.size
        x, y = loc['x'], loc['y']
        width, height = size['width'], size['height']


        screenshot = appium_driver.get_screenshot_as_png()
        image = Image.open(BytesIO(screenshot))


        element_img = image.crop((x, y, x + width, y + height))


        rgb_array = np.array(element_img)


        target_color = (171, 171, 171)  # This is #ABABAB

        # Check if any pixel matches the target color
        match_found = np.any(np.all(rgb_array == target_color, axis=-1))

        if match_found:
            print("Test Passed: #ABABAB color detected in the element.")
        else:
            print("Test Failed: #ABABAB color not found in the element.")

#--------------------------------------PEQ--------------------------------------------------------------

    def peg_test():
        from PIL import Image
        import io


        peg = appium_driver.find_element(
            AppiumBy.XPATH,
            "(//Text[@Name='PEQ']/ancestor::Custom)[last()-1]"
        )

        target_element = peg.find_element(AppiumBy.XPATH, ".//Custom[2]")
        target_element.click()
        sleep(5)

    # Try to get color (if supported)
        color = target_element.get_attribute("Color")
        print(f"Element Color: {color}")

        def peg_click(state):

            element = appium_driver.find_element(AppiumBy.XPATH, "(//Text[@Name='PEQ']/ancestor::Custom)[last()-1]")
            target_element = element.find_element(AppiumBy.XPATH, ".//Custom[2]")
            sleep(5)
            location = target_element.location
            print(f'location:{location}')
            size = target_element.size
            print(f'Size:{size}')
            screenshot_path = "screen.png"
            appium_driver.save_screenshot(screenshot_path)
            image = Image.open(screenshot_path)

            # Crop to the element
            left = location['x']
            print(f'Left:{left}')
            top = location['y']
            print(f'Top:{top}')
            right = left + size['width']
            print(f'Right:{right}')
            bottom = top + size['height']
            print(f'Bottom:{bottom}')
            element_image = image.crop((left, top, right, bottom))

            # Get pixel color from center
            center_x = (right - left) // 2
            print(f'center_x:{center_x}')
            center_y = (bottom - top) // 2
            print(f'center_y:{center_y}')
            rgb_color = element_image.getpixel((center_x, center_y))
            print(f"Center pixel color of element: {rgb_color}")

            if state == "Off":
                state = (216, 216, 216)
            elif state == "On":
                state = (55, 203, 134)

            if rgb_color == state:
                print("PEG button is already set to the given value")
            else:
                target_element.click()
                print("PEG Button is clicked")

        peg_click("Off")
        sleep(5)

#--------------------------------------Gain,Freq,BW-----------------------------------------------------


    def gain_freq_bw():
        value = "100"
        gain_freq = appium_driver.find_element(AppiumBy.XPATH,"(//Text[@Name='HPF/Crossover']/ancestor::Custom)[last()-1]")
        click_gain1 = gain_freq.find_elements(AppiumBy.XPATH,"//Text")[3] #using index of the text
        found_text = click_gain1.text
        print(f'found_text:{found_text}')
        click_gain1.click()

        send_value = appium_driver.find_element("accessibility id", "MainNumberPadEditor.numberpad_value")
        send_value.click()

        send_value.send_keys(value)

        sleep(2)

        enter = appium_driver.find_element("accessibility id", "MainNumberPadEditor.numberpad_entry.numberpad_enter")
        enter.click()

        sleep(2)

        final_gain_freq = appium_driver.find_element(AppiumBy.XPATH,"(//Text[@Name='HPF/Crossover']/ancestor::Custom)[last()-1]")
        final_gain = final_gain_freq.find_elements(AppiumBy.XPATH,".//Text")[3]
        final_text_found = final_gain.text
        print(f'final_text_found:{final_text_found}')

        sleep(5)

#-------------------------------------------dynamic_type_gain,Freq,BW---------------------------------------------

    # container = appium_driver.find_element(AppiumBy.XPATH, "(//Text[@Name='HPF/Crossover']/ancestor::Custom)[last()-1]")
    # value_1 = container.find_elements(AppiumBy.XPATH, "//Text")[41]
    # value_1.click()
    # value_gain = container.find_elements(AppiumBy.XPATH, "//Text")[3]
    # value_feq = container.find_elements(AppiumBy.XPATH, "//Text")[4]

    def click_hpf_element(speaker, properties,  value):
        try:
            # Locate parent container
            container = appium_driver.find_element(
                AppiumBy.XPATH,
                "(//Text[@Name='HPF/Crossover']/ancestor::Custom)[last()-1]"
            )

            # Define element index mapping
            speaker1 = {
                "gain": 1,
                "frequency": 3,
                "bandwidth":5

            }

            speaker2 = {
                "gain": 7,
                "frequency": 9,
                "bandwidth": 11
            }


            if speaker == "1":
                element_map = speaker1
            elif speaker == "2":
                element_map = speaker2
            else:
                print(f"[Error] Unknown speaker: {speaker}")
                return

            # Validate property
            if properties not in element_map:
                print(f"[Error] Unknown property: {properties}")
                return

            # Get and click the target element
            text_elements = container.find_elements(AppiumBy.XPATH, ".//Text")
            target_index = element_map[properties]

            target_element = text_elements[target_index]
            sleep(2)
            current_result = target_element.text
            print(f'current_result:{current_result}')
            target_element.click()
            print(f"[Info] Clicked '{properties}' element at index {target_index}")

            sleep(2)

            send_value = appium_driver.find_element("accessibility id", "MainNumberPadEditor.numberpad_value")
            send_value.click()

            send_value.send_keys(value)

            sleep(2)

            enter = appium_driver.find_element("accessibility id", "MainNumberPadEditor.numberpad_entry.numberpad_enter")
            enter.click()

            sleep(2)

            act_result = target_element.text
            print(f'act_result:{act_result}')

            if act_result == value:
                print("Test is passed")

            else:
                print("Test is Failed")

            sleep(5)


        except Exception as e:
            print(f"[Exception] {str(e)}")


    # Example usage:
    click_hpf_element("1", "frequency","100")

    sleep(10)




except KeyboardInterrupt:
    appium_service.stop()
    # pass

except Exception as e:
    print(e)

finally:
    os.system('taskkill /f /im "SystemNavigator.exe"')
    appium_service.stop()
    print("Appium Service closed successfully")