from pages.register_page import RegisterPage

def test_duplicate_registration(driver):
    register_page = RegisterPage(driver)
    register_page.open()
    register_page.register("tenant", "tenant123", "tenant")

    assert "already exists" in driver.page_source.lower()
