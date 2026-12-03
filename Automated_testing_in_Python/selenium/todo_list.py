from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Firefox()
driver.implicitly_wait(4)

driver.get("https://sky-todo-list.herokuapp.com/")

tasks = driver.find_elements(By.CSS_SELECTOR, "td")
for task in tasks:
    print(task.text)

driver.quit()
