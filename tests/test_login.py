from pages.login_page import LoginPage

def test_valid_login(driver):
    login_page = LoginPage(driver)
    login_page.open()
    login_page.login("tenant", "tenant123")

    assert "tenant_dashboard.php" in driver.current_url
