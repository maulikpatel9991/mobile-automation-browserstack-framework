# tests/test_google.py

def test_app_launch(driver):
    assert driver.session_id is not None