import pytest
from selenium import webdriver
from selenium.webdriver.common.bidi.browser import Browser
from selenium.webdriver.common.by import By
import time
import math
def calc(x):
  return str(math.log(abs(12*math.sin(x))))

class Test():
    def test1(self):
        try:
            browser = webdriver.Chrome()
            link = "https://SunInJuly.github.io/execute_script.html"
            browser.get(link)
            x=browser.find_element(By.ID, "input_value")
            x=x.text
            x=int(x)
            y=calc(x)
            answer=browser.find_element(By.ID, "answer")
            answer.click()
            answer.send_keys(y)
            checkbox=browser.find_element(By.ID, "robotCheckbox")
            checkbox.click()
            option1=browser.find_element(By.ID, "robotsRule")
            browser.execute_script("return arguments[0].click();", option1)
            button = browser.find_element(By.TAG_NAME, "button")
            browser.execute_script("return arguments[0].scrollIntoView(true);", button)
            button.click()
        finally:
            time.sleep(10)
            browser.quit()