from time import sleep
import win32con
from appium import webdriver
from appium.options.windows import WindowsOptions
from appium.webdriver.appium_service import AppiumService
import win32gui

appium_service = AppiumService()

def delay_test(speaker_name,value):
    click_array_speaker = driver.find_element("name", speaker_name)
    click_array_speaker.click()

    my_list1 = driver.find_elements("xpath", "//Custom")
    array = my_list1[77]
    array.click()

    send_value = driver.find_element("accessibility id", "MainNumberPadEditor.numberpad_value")
    send_value.click()
    send_value.send_keys(value)
    sleep(1)
    enter = driver.find_element("accessibility id", "MainNumberPadEditor.numberpad_entry.numberpad_enter")
    enter.click()


def high_pass_filter(speaker_name,high_pass_ftr):
    click_array_speaker = driver.find_element("name",speaker_name)
    click_array_speaker.click()
    #
    my_list1 = driver.find_elements("xpath", "//Custom")
    array = my_list1[70]
    array.click()
    #
    no_hpf_crossover = driver.find_elements("name", high_pass_ftr)

    for item in no_hpf_crossover:
        print(item)
        print(type(item))
        print(item.text)

        item.click()
    """WORKING done with name"""



    # my_list2 = driver.find_elements("xpath", "//List")
    # high_pass_filter_container = my_list2[1]
    #
    # # high_pass_filter_items_list = high_pass_filter_container.find_elements("xpath","//ListItem")
    # high_pass_filter_items_list = high_pass_filter_container.find_elements("xpath","//Text")
    # # print(f"length of the selector: {selector1}")
    # # print(f"length of the selector: {len(selector1)}")
    # # print(f"type of the selector: {type(selector1)}")
    # # # selector1_elements = selector1.find_elements("xpath", ".//*")
    # # # print(f'selector1_elements: {selector1_elements}')
    # # # print(f'selector1_elements: {type(selector1_elements)}')
    # #
    # for item in high_pass_filter_items_list:
    #     print(f"item: {item}")
    #
    #     if item.text == high_pass_ftr:
    #         print(f"item_text: {item.text}")
    #         item.click()



        # print(f"item_text: {item.text}")
    #     # print(item.)
    #     speaker_row1 = item.find_elements("xpath", ".//*")
    #     print(f"speaker_row_type: {type(speaker_row1)}")
    #     print(f"speaker_row_len: {len(speaker_row1)}")
    #     printer = speaker_row1[2]
    #
    #     if printer == high_pass_ftr:
    #         printer.click()


        # if speaker_row1[2] == high_pass_ftr:
        #     print(f"Act Text = {speaker_row1[2]},Exp Text{high_pass_ftr}")
        #     speaker_row1[2].click()



def fader_test(speaker_name,value):
    my_list1 = driver.find_elements("xpath", "//List")

    print(f"my_list: {my_list1}")
    print(f"my_list type: {type(my_list1)}")
    print(f"Length of List controls: {len(my_list1)}")

    # Step 2: Access the second List
    container = my_list1[1]

    # Step 3: Find all ListItems inside it
    speakers = container.find_elements("xpath", ".//ListItem")
    print(f"Length of ListItems: {len(speakers)}")

    print(f"speakers: {speakers}")
    print(f"speakers type: {type(speakers)}")
    print(f"Length of speakers: {len(speakers)}")

    for item in speakers:
        # print(item.)
        speaker_row = item.find_elements("xpath", ".//*")
        print(f"speaker_row_type: {type(speaker_row)}")

        # for items in speaker_row:
        #     print(f'--{items.text}')

        if speaker_row[6].text == speaker_name:
            print(f"speaker_row[6].text: {speaker_row[6].text}")
            print(f"speaker_row[11].text: {speaker_row[11].text}")
            speaker_row[19].click()
            send_value = driver.find_element("accessibility id", "MainNumberPadEditor.numberpad_value")
            send_value.click()
            send_value.send_keys(value)
            sleep(1)
            enter = driver.find_element("accessibility id", "MainNumberPadEditor.numberpad_entry.numberpad_enter")
            enter.click()



def mute_function(speaker_name):
    #when you try to click the array speaker is not working in the mute_function.Its have the speaker row is 19 array.
        #So take a reference of fader_test that function particularly created for Array_speaker(1)

    my_list1 = driver.find_elements("xpath", "//List")

    print(f"my_list: {my_list1}")
    print(f"my_list type: {type(my_list1)}")
    print(f"Length of List controls: {len(my_list1)}")

    # Step 2: Access the second List
    container = my_list1[1]

    # Step 3: Find all ListItems inside it
    speakers = container.find_elements("xpath", ".//ListItem")
    print(f"Length of ListItems: {len(speakers)}")

    print(f"speakers: {speakers}")
    print(f"speakers type: {type(speakers)}")
    print(f"Length of speakers: {len(speakers)}")


    for item in speakers:
        # print(item.)
        speaker_row = item.find_elements("xpath", ".//*")
        print(f"speaker_row_type: {type(speaker_row)}")


        # for item in speaker_row:
        #     print(item.text)

        if speaker_row[7].text == speaker_name:
            print(f"speaker_row[7].text: {speaker_row[7].text}")
            # print(f"speaker_row[11].text: {speaker_row[11].text}")

            speaker_row[11].click()


try:
    appium_service.start(args=["--port", "4724"])

    # app_path = r"C:\Program Files\QSC\SystemNavigator\SystemNavigator.exe"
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
    sleep(5)
    # driver.activate_app(app_path)

    sys_nav_window = win32gui.FindWindow(None, "QSC System Navigator")
    sys_nav_window_hex = hex(sys_nav_window)
    win32gui.ShowWindow(sys_nav_window, win32con.SW_RESTORE)
    win32gui.SetForegroundWindow(sys_nav_window)



    element1 = driver.find_element("accessibility id", "Content.Control.HeaderMenu")
    element1.click()
    sleep(5)
    element2 = driver.find_element("name", "Control - List View")
    element2.click()
    sleep(3)
    # element = driver.find_elements("class name", "QObject")
    # Find the list control
    # Step 1: Find the List control
    sleep(2)

    # mute_function("Test Speaker 3")
    # fader_test('Array Speaker','10')
    # high_pass_filter('Array Speaker',"Riley 48 dB/oct")
    # high_pass_filter('Array Speaker',"Butterworth 24 dB/oct.")
    # high_pass_filter('Array Speaker',"Butterworth 12 dB/oct.")
    # delay_test("Array Speaker",'100')


except KeyboardInterrupt:
    appium_service.stop()
    # pass

except Exception as e:
    print(e)

finally:
    appium_service.stop()
    print("Appium Service closed successfully")




    my_list1 = driver.find_elements("xpath", "//Text")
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























    # Step 1: Locate the List
    # lists = driver.find_elements("xpath", "//List")
    # target_list = lists[0]  # Adjust index if needed
    #
    #
    #
    # # Step 2: Locate all Custom(50025) items inside the List
    # list_items = target_list.find_elements("xpath", ".//Custom")
    #
    # print(f"Found {len(list_items)} Custom items in the list.")
    #
    # # Step 3: Iterate through each item and find speaker by name
    # for item in list_items:
    #     try:
    #         name = item.get_attribute("Name")
    #         if name and "Array Speaker" in name:
    #             print(f"Found target speaker: {name}")
    #
    #             # Step 4: Look for the Mute button within this item
    #             try:
    #                 mute_button = item.find_element("name", "Mute")
    #                 mute_button.click()
    #                 print("Mute button clicked.")
    #                 break  # Exit after finding and clicking
    #             except:
    #                 print("Mute button not found in this item.")
    #     except:
    #         continue

    # element_text = target.text
    # print(element_text)
    # element3 = driver.find_elements("name", "Mute")
    # length = len(element3)
    # print(f" Length of thr element{length}")
    # target5 = element3[6]
    # target5.click()
    # element3.click()
    # sleep(3)

    # element3 = driver.find_element("accessibility id", "Content.Control.headerVenue.venueNameWrapper")
    # element3.click()
    # sleep(3)
    # element3 = driver.find_element("name", "Testing")
    # element3.click()
    # sleep(3)
    # element3 = driver.find_element("name", "Recall")
    # element3.click()
    # sleep(3)
    # element4 = driver.find_element("name", "Mute All")
    # element4.click()
    # sleep(3)
    # element5 = driver.find_element("name", "Unmute All")
    # element5.click()
    # sleep(3)
    # element6 = driver.find_element("name", "Test Speaker 1")
    # element6.click()
    # sleep(3)
    # element75 = driver.find_element("name", "Mute").text
    # element7 = driver.find_element("name", "Mute")
    # print(element75)
    # element7.click()
    # sleep(3)
    # element85 = driver.find_element("name", "Mute")
    # element85.click()
    # sleep(3)






