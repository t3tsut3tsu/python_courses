from selenium import webdriver
from selenium.webdriver.common.by import By
from PageObjectLesson.configuration import ConfigProvider


def config():
    return ConfigProvider("../configuration.ini")


config_obj = config()
main_page = config_obj.get("pageObject", "url_script")
driver = webdriver.Firefox()


def form_script():
    driver.get(main_page)
    first_name = driver.find_element(By.CSS_SELECTOR, ".form-control[name='first-name']")
    first_name.send_keys("Иван")
    last_name = driver.find_element(By.CSS_SELECTOR, ".form-control[name='last-name']")
    last_name.send_keys("Петров")
    address_input = driver.find_element(By.CSS_SELECTOR, ".form-control[name='address']")
    address_input.send_keys("Ленина, 55-3")
    # zip_code = driver.find_element(By.CSS_SELECTOR, ".form-control[name='zip-code']")
    city = driver.find_element(By.CSS_SELECTOR, ".form-control[name='city']")
    city.send_keys("Москва")
    country = driver.find_element(By.CSS_SELECTOR, ".form-control[name='country']")
    country.send_keys("Россия")
    # email = driver.find_element(By.CSS_SELECTOR, ".form-control[name='e-mail']")
    # phone_num = driver.find_element(By.CSS_SELECTOR, ".form-control[name='phone']")
    job_position = driver.find_element(By.CSS_SELECTOR, ".form-control[name='job-position']")
    job_position.send_keys("QA")
    company = driver.find_element(By.CSS_SELECTOR, ".form-control[name='company']")
    company.send_keys("Merion")

    submit = driver.find_element(By.CSS_SELECTOR, ".btn.btn-outline-primary.mt-3")
    submit.click()

    print(driver.find_element(By.CSS_SELECTOR, ".alert.py-2.alert-danger").value_of_css_property("background-color"))

    driver.quit()


form_script()
