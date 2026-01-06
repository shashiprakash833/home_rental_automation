import time
from pages.register_page import RegisterPage
from pages.login_page import LoginPage
from db.db_utils import fetch_one

def test_register_and_login_tenant(driver):
    username = f"tenant_test_{int(time.time())}"
    password = "Test@123"

    register_page = RegisterPage(driver)
    register_page.open()
    register_page.register(username, password, "tenant")

    user = fetch_one(
        "SELECT username, role FROM users WHERE username=%s",
        (username,)
    )

    assert user is not None
    assert user[0] == username
    assert user[1] == "tenant"

    login_page = LoginPage(driver)
    login_page.open()
    login_page.login(username, password)

    assert "tenant_dashboard.php" in driver.current_url
