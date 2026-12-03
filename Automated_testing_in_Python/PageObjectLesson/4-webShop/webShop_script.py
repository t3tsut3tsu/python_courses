from selenium import webdriver
from selenium.webdriver.common.by import By
from PageObjectLesson.configuration import ConfigProvider


def config():
    return ConfigProvider("../configuration.ini")


config_obj = config()
main_page = config_obj.get("pageObject", "url_calculate")
driver = webdriver.Firefox()


def shop_form_input():
    driver.get(main_page)
    login = driver.find_element(By.CSS_SELECTOR, "#user-name")
    login.send_keys("standard_user")
    password = driver.find_element(By.CSS_SELECTOR, "#password")
    password.send_keys("secret_sauce")
    driver.find_element(By.CSS_SELECTOR, "#login-button").click()
    driver.quit()


shop_form_input()
