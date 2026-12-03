from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from PageObjectLesson.configuration import ConfigProvider


def config():
    return ConfigProvider("../configuration.ini")


config_obj = config()
main_page = config_obj.get("pageObject", "url_calculate")
driver = webdriver.Firefox()


def calculator():
    driver.get(main_page)
    delay = driver.find_element(By.CSS_SELECTOR, "#delay")
    delay.send_keys(Keys.CONTROL, "a")
    delay.send_keys(Keys.DELETE)
    delay.send_keys('45')
    seven = driver.find_elements(By.CSS_SELECTOR, ".btn.btn-outline-primary")
    seven[0].click()
    plus = driver.find_elements(By.CSS_SELECTOR, ".operator.btn.btn-outline-success")
    plus[0].click()
    eight = driver.find_elements(By.CSS_SELECTOR, ".btn.btn-outline-primary")
    eight[1].click()
    driver.find_element(By.CSS_SELECTOR, ".btn.btn-outline-warning").click()

    result = '15'
    waiter = WebDriverWait(driver, 60, 0.01)
    waiter.until(EC.text_to_be_present_in_element((By.CSS_SELECTOR, ".screen"), result))
    print(driver.find_element(By.CSS_SELECTOR, ".screen").text)
    driver.quit()


calculator()
