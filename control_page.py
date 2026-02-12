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


    verify_hpf_btn = driver.find_elements("xpath", "//Text")
    index = verify_hpf_btn[23]
    verify_text = index.text
    print(f'verify_text: {verify_text}')

    click_hpf_btn = driver.find_elements("xpath", "//Custom")
    index = click_hpf_btn[71] # or 72
    index.click()
    no_hpf_crossover = driver.find_elements("name", high_pass_ftr)

    for item in no_hpf_crossover:
        print(item)
        print(type(item))
        print(item.text)
        item.click()

    if high_pass_ftr == 'Butterworth 12 dB/oct.':
        high_pass_ftr_text = 'BW 12dB/oct'
    else:
        high_pass_ftr_text = ''
    print(f'high_pass_ftr_text:{high_pass_ftr_text}')
    result = driver.find_elements("xpath", "//Text")
    index = result[34]
    print_result = index.text
    print(f'result_text: {print_result}')
    #
    if print_result == high_pass_ftr_text:
        print("Test Case Passed ")
    else:
        print("Test Case Failed ")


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
    #when you try to click the array speaker is not working in the mute_function.Its have the speaker row is tottal19th array.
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


    sys_nav_window = win32gui.FindWindow(None, "QSC System Navigator")
    win32gui.ShowWindow(sys_nav_window, win32con.SW_RESTORE)
    win32gui.SetForegroundWindow(sys_nav_window)

    Design_files = driver.find_element("name","Design Files")
    Design_files.click()
    sleep(3)
    File_name = driver.find_element("name", "Testing")
    File_name.click()
    sleep(3)
    Recall = driver.find_element("name", "Recall")
    Recall.click()
    sleep(3)
    Menu = driver.find_element("accessibility id", "Content.Control.HeaderMenu")
    Menu.click()
    sleep(5)
    Control_list = driver.find_element("name", "Control - List View")
    Control_list.click()
    sleep(3)




    # mute_function("Test Speaker 3")
    # fader_test('Array Speaker','10')
    # high_pass_filter('Array Speaker',"Riley 48 dB/oct")
    # high_pass_filter('Array Speaker',"Butterworth 24 dB/oct.")
    high_pass_filter('Array Speaker',"Butterworth 12 dB/oct.")
    # delay_test("Array Speaker",'100')


except KeyboardInterrupt:
    appium_service.stop()
    # pass

except Exception as e:
    print(e)

finally:
    appium_service.stop()
    print("Appium Service closed successfully")


























