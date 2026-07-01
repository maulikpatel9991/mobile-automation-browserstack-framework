# utils/driver_utils.py

from appium.webdriver.common.appiumby import AppiumBy

class DriverUtils:

    def __init__(self, driver):
        self.driver = driver

    def find(self, by, locator):
        return self.driver.find_element(by, locator)

    def click(self, by, locator):
        self.find(by, locator).click()

    def type(self, by, locator, text):
        el = self.find(by, locator)
        el.clear()
        el.send_keys(text)