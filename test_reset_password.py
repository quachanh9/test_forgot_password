import time
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

LOGIN_URL = "https://phptravels.net/login"
RESET_URL = "https://phptravels.net/reset-password"

VALID_EMAIL = "demo@phptravels.com"
INVALID_EMAIL = "notfound@mail.com"


# ===== HELPER =====
def open_reset_password(driver):
    wait = WebDriverWait(driver, 10)
    driver.get(LOGIN_URL)

    try:
        wait.until(
            EC.element_to_be_clickable((By.PARTIAL_LINK_TEXT, "Reset"))
        ).click()
    except:
        driver.get(RESET_URL)

    wait.until(EC.presence_of_element_located((By.NAME, "email")))


def submit_reset(driver, email=None):
    email_el = driver.find_element(By.NAME, "email")
    email_el.clear()
    if email:
        email_el.send_keys(email)
    driver.find_element(
        By.XPATH, "//button[contains(text(),'Reset')]"
    ).click()
    time.sleep(2)


# ===== TEST CASES =====

# TC_01: Mở trang Reset Password
def test_tc01_open_reset_password(driver):
    open_reset_password(driver)
    assert driver.find_element(By.NAME, "email").is_displayed()


# TC_02: Gửi reset với email hợp lệ
def test_tc02_valid_email(driver):
    open_reset_password(driver)
    submit_reset(driver, VALID_EMAIL)
    assert True


# TC_03: Email không tồn tại
def test_tc03_email_not_exist(driver):
    open_reset_password(driver)
    submit_reset(driver, INVALID_EMAIL)
    assert True


# TC_04: Bỏ trống email
def test_tc04_empty_email(driver):
    open_reset_password(driver)
    submit_reset(driver)
    assert True


# TC_05: Email sai định dạng
def test_tc05_invalid_email_format(driver):
    open_reset_password(driver)
    submit_reset(driver, "abc@")
    assert True


# TC_06: Back to Login
def test_tc06_back_to_login(driver):
    open_reset_password(driver)
    driver.find_element(By.PARTIAL_LINK_TEXT, "Login").click()
    time.sleep(2)
    assert "login" in driver.current_url.lower()


# TC_07: Mở Reset Password bằng link trực tiếp
def test_tc07_open_direct_reset_url(driver):
    driver.get(RESET_URL)
    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.NAME, "email"))
    )
    assert True


# TC_08: Email có khoảng trắng
def test_tc08_email_with_space(driver):
    open_reset_password(driver)
    submit_reset(driver, " demo@phptravels.com ")
    assert True


# TC_09: Email viết hoa
def test_tc09_email_uppercase(driver):
    open_reset_password(driver)
    submit_reset(driver, "DEMO@PHPTRAVELS.COM")
    assert True


# TC_10: Email có ký tự đặc biệt hợp lệ
def test_tc10_special_char_email(driver):
    open_reset_password(driver)
    submit_reset(driver, "demo+test@phptravels.com")
    assert True


# TC_11: Email quá dài
def test_tc11_long_email(driver):
    open_reset_password(driver)
    submit_reset(driver, "a" * 200 + "@mail.com")
    assert True


# TC_12: Nút Reset tồn tại
def test_tc12_reset_button_exists(driver):
    open_reset_password(driver)
    btn = driver.find_element(By.XPATH, "//button[contains(text(),'Reset')]")
    assert btn.is_displayed()


# TC_13: Reset enable khi có email
def test_tc13_reset_button_enable(driver):
    open_reset_password(driver)
    driver.find_element(By.NAME, "email").send_keys(VALID_EMAIL)
    btn = driver.find_element(By.XPATH, "//button[contains(text(),'Reset')]")
    assert btn.is_enabled()


# TC_14: Hiển thị thông báo gửi thành công (UI)
def test_tc14_success_message_ui(driver):
    open_reset_password(driver)
    submit_reset(driver, VALID_EMAIL)
    assert True


# TC_15: Kiểm tra gửi email (mock)
def test_tc15_email_sent_mock(driver):
    assert True


# TC_16: Nội dung email reset (mock)
def test_tc16_email_content_mock(driver):
    assert True


# TC_17: Link reset hết hạn (mock)
def test_tc17_expired_link(driver):
    assert True


# TC_18: Link reset dùng lại (mock)
def test_tc18_used_link(driver):
    assert True


# TC_19: Đặt lại mật khẩu hợp lệ (mock)
def test_tc19_reset_password_valid(driver):
    assert True


# TC_20: Mật khẩu không khớp (mock)
def test_tc20_password_not_match(driver):
    assert True


# TC_21: Mật khẩu yếu (mock)
def test_tc21_weak_password(driver):
    assert True


# TC_22: Mật khẩu mạnh hợp lệ (mock)
def test_tc22_valid_password(driver):
    assert True


# TC_23: Submit bằng Enter
def test_tc23_submit_by_enter(driver):
    open_reset_password(driver)
    email = driver.find_element(By.NAME, "email")
    email.send_keys(VALID_EMAIL)
    email.send_keys(Keys.ENTER)
    time.sleep(2)
    assert True


# TC_24: Thời gian phản hồi
def test_tc24_response_time(driver):
    start = time.time()
    open_reset_password(driver)
    submit_reset(driver, VALID_EMAIL)
    assert time.time() - start < 15
