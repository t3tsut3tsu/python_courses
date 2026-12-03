from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

browser = webdriver.Firefox()

browser.get("https://the-internet.herokuapp.com/dynamic_controls")

element = browser.find_element(By.CSS_SELECTOR, "input")
element.send_keys(Keys.SHIFT+'e')
element.clear()
element.send_keys("67")

remove = browser.find_element(By.CSS_SELECTOR, '[onclick="swapCheckbox()"]')
remove.click()

browser.quit()
