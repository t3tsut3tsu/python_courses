from selenium import webdriver
from selenium.webdriver.common.by import By
from PageObjectLesson.configuration import ConfigProvider

def config():
    return ConfigProvider("../configuration.ini")

config_obj = config()
main_page = config_obj.get("pageObject", "url_button")
driver = webdriver.Firefox()


def rename_button():
    driver.get(main_page + "/textinput")
    input_field = driver.find_element(By.CSS_SELECTOR, "#newButtonName")
    input_field.send_keys("Merion")
    button_to_click = driver.find_element(By.CSS_SELECTOR, "#updatingButton")
    button_to_click.click()
    print(button_to_click.text)
    driver.quit()

rename_button()