# from time import sleep
# import win32con
# from appium import webdriver
# from appium.options.windows import WindowsOptions
# from appium.webdriver.appium_service import AppiumService
# import win32gui
#
# appium_service = AppiumService()
#
# def find_locator():
#     automation_id = driver.find_element("accessibility id","Content.Control.MainEdit")
#     container = automation_id
#
#     my_list1 = driver.find_elements("xpath", "//Custom")
#     print(f"Total Custom elements found: {len(my_list1)}")
#
#     for index, element in enumerate(my_list1):
#         try:
#             print(f"\nElement {index + 1}:")
#             print(f"  Text: {element.text}")
#             print(f"  Name: {element.get_attribute('Name')}")
#             print(f"  AutomationId: {element.get_attribute('AutomationId')}")
#             print(f"  ClassName: {element.get_attribute('ClassName')}")
#             print(f"  IsEnabled: {element.get_attribute('IsEnabled')}")
#             print(f"  BoundingRectangle: {element.get_attribute('BoundingRectangle')}")
#         except Exception as e:
#             print(f"  Error retrieving info: {e}")
#     # AutomationId
#     # Content.Control.MainEdit
#
#
# try:
#     appium_service.start(args=["--port", "4724"])
#
#     # app_path = r"C:\Program Files\QSC\SystemNavigator\SystemNavigator.exe"
#     app_path = r"C:\Program Files\QSC\SystemNavigator\SystemNavigator.exe"
#
#     windows_options = WindowsOptions()
#     windows_options.load_capabilities({
#         # "automationName": "windows",
#         "platformName": "Windows",
#         "deviceName": "WindowsPC",
#         "app": app_path
#     })
#
#
#     print("Before creating session")
#     driver = webdriver.Remote("http://127.0.0.1:4724", options=windows_options)
#     print("After creating session")
#     print(f"driver_capabilities: {driver.capabilities}")
#     sleep(5)
#
#
#     sys_nav_window = win32gui.FindWindow(None, "QSC System Navigator")
#     sys_nav_window_hex = hex(sys_nav_window)
#     win32gui.ShowWindow(sys_nav_window, win32con.SW_RESTORE)
#     win32gui.SetForegroundWindow(sys_nav_window)
#     Menu = driver.find_element("accessibility id", "Content.Control.HeaderMenu")
#     Menu.click()
#     sleep(2)
#     Control_list = driver.find_element("name", "Control - List View")
#     Control_list.click()
#     sleep(2)
#     Array_speaker = driver.find_element("name", "Array Speaker")
#     Array_speaker.click()
#     sleep(2)
#     Eq_filter = driver.find_element("name","EQ/Filters")
#     Eq_filter.click()
#     sleep(2)
#
#
#
#
# except KeyboardInterrupt:
#     appium_service.stop()
#     # pass
#
# except Exception as e:
#     print(e)
#
# finally:
#     appium_service.stop()
#     print("Appium Service closed successfully")




















#
# from appium import webdriver
# from appium.options.windows import WindowsOptions
# from appium.webdriver.appium_service import AppiumService
# from time import sleep
#
# from control_page import windows_options
#
# appium_service = AppiumService
#
# app_path = r"C:dfsfsf/"
# try:
#     appium_service.start(args=["--port", "4724"])
#     windows_options.load_capabilities(
#         {
#             "platformName":"Windows",
#             "devicename":"WindowsPC",
#             "app": app_path
#         }
#
#     )
#
#

