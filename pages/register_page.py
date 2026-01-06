from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

class RegisterPage:
    URL = "http://localhost/HOME-RENTAL/register.php"

    def __init__(self, driver):
        self.driver = driver

    def open(self):
        self.driver.get(self.URL)

    def register(self, username, password, role):
        self.driver.find_element(By.NAME, "username").send_keys(username)
        self.driver.find_element(By.NAME, "password").send_keys(password)

        Select(self.driver.find_element(By.NAME, "role")).select_by_value(role)

        self.driver.find_element(By.NAME, "register").click()
