import time

from selenium import webdriver
from selenium.common import ElementNotVisibleException
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager

# 1. 브라우저 꺼짐 방지 옵션 설정 ##주석
chrome_options = Options()
chrome_options.add_experimental_option("detach", False)  # 스크립트가 끝나도 브라우저가 꺼지지 않게하려면 True 로 변경
chrome_options.add_argument("--start-maximized")  # 브라우저 창 최대화

# 2. 드라이버 자동 설치 및 서비스 설정 (가장 중요한 부분!)
service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service, options=chrome_options)

url = "https://ej31.github.io/learn-for-selector/"
driver.get(url)
time.sleep(2)

el_login_id = driver.find_element(By.ID, "loginId")
el_login_id.send_keys("admin")
time.sleep(2)

el_login_pw = driver.find_element(By.ID, "loginPw")
el_login_pw.send_keys("1234")
time.sleep(2)

driver.find_element(By.CSS_SELECTOR, ".btn_action_primary").click()
time.sleep(2)

alert = driver.switch_to.alert
if '성공' not in alert.text:
    raise ElementNotVisibleException('얼럿 없음')

alert.accept()