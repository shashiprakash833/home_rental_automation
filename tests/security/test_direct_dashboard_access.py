def test_dashboard_access_without_login(driver):
    driver.get("http://localhost/HOME-RENTAL/tenant_dashboard.php")
    assert "login.php" in driver.current_url
