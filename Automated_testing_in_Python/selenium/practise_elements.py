from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.options import Options
import time

# 1 click the button

"""browser = webdriver.Firefox()
browser.get("http://the-internet.herokuapp.com/add_remove_elements/")

element_add = browser.find_element(By.CSS_SELECTOR, '[onclick="addElement()"]')
for i in range(5):
    element_add.click()

element_remove = browser.find_elements(By.CSS_SELECTOR, '[class="added-manually"]')
print(len(element_remove))


browser.quit()"""

# 2 click the button no id

"""browser = webdriver.Firefox()
browser.get("http://uitestingplayground.com/dynamicid")

element = browser.find_element(By.CSS_SELECTOR, '[class="btn btn-primary"]')
for i in range(3):
    element.click()

browser.quit()"""

# 3 click the button with css

"""browser = webdriver.Firefox()
browser.get("http://uitestingplayground.com/classattr")

element = browser.find_element(By.CSS_SELECTOR, ".btn.btn-primary")
element.click()

browser.quit()"""

# 4 modal window

"""browser = webdriver.Firefox()
browser.get("http://the-internet.herokuapp.com/entry_ad")

time.sleep(3)
element = browser.find_element(By.CSS_SELECTOR, '[class="modal-footer"]')
element.click()

element_text = browser.find_element(By.CSS_SELECTOR, '#content')
print(element_text.text)

browser.quit()"""

# 5 input field

"""browser = webdriver.Firefox()
browser.get("http://the-internet.herokuapp.com/inputs")

element = browser.find_element(By.CSS_SELECTOR, "input")
element.send_keys("1000")
element.clear()
element.send_keys("2000")

browser.quit()"""

# 6 authorisation field

"""browser = webdriver.Firefox()
browser.get("http://the-internet.herokuapp.com/login")

element_login = browser.find_element(By.CSS_SELECTOR, 'input[name="username"]')
element_password = browser.find_element(By.CSS_SELECTOR, 'input[name="password"]')
element_button = browser.find_element(By.CSS_SELECTOR, 'button[type="submit"]')

element_login.send_keys("tomsmith")
element_password.send_keys("SuperSecretPassword!")
element_button.click()

element_green = browser.find_element(By.CSS_SELECTOR, "#flash")
print(element_green.text)


browser.quit()"""

# 7 merion redirect

options = Options()
options.add_argument("--start-maximized")
options.add_experimental_option("excludeSwitches", ["enable-automation"])
options.add_experimental_option("useAutomationExtension", False)

driver = webdriver.Chrome()
driver.implicitly_wait(10)
driver.get("https://google.com")

driver.find_element(By.CSS_SELECTOR, "[name=q]").send_keys("Merion Academy" + Keys.RETURN)

driver.find_element(By.CSS_SELECTOR, "h3").click()

if driver.current_url.startswith("https://wiki.merionet.ru"):
    print("Добро пожаловать в Merion Academy!")
else:
    print("Мы попали куда-то не туда...")

driver.quit()
