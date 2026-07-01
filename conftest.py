# conftest.py

import pytest
import allure
from drivers.driver_factory import create_driver
from utils.logger import get_logger

logger = get_logger("test")


# -------------------------
# CLI OPTIONS
# -------------------------
def pytest_addoption(parser):
    parser.addoption("--env", action="store", help="Test environment")
    parser.addoption("--platform", action="store", help="android / ios")
    parser.addoption("--execution", action="store", help="local / browserstack")


# -------------------------
# TEST LIFECYCLE LOGGING
# -------------------------
@pytest.hookimpl(tryfirst=True)
def pytest_runtest_setup(item):
    logger.info(f"🚀 START TEST: {item.name}")


@pytest.hookimpl(trylast=True)
def pytest_runtest_teardown(item):
    logger.info(f"🧹 END TEST: {item.name}")


# -------------------------
# DRIVER FIXTURE
# -------------------------
@pytest.fixture(scope="function")
def driver(request):
    logger.info("========== DRIVER FIXTURE START ==========")
    logger.info(f"Running test: {request.node.name}")

    driver = None

    try:
        # Create driver
        driver = create_driver(request.config)

        logger.info(f"Driver created | Session ID: {driver.session_id}")

        yield driver

    except Exception as e:
        logger.exception(f"❌ Driver setup failed for test: {request.node.name}")
        raise

    finally:
        if driver:
            try:
                logger.info(f"Quitting driver | Session ID: {driver.session_id}")
                driver.quit()
                logger.info("Driver quit successfully")

            except Exception as e:
                logger.exception("Error while quitting driver")

        logger.info("========== DRIVER FIXTURE END ==========")


# -------------------------
# TEST RESULT HANDLER
# -------------------------
@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item):
    outcome = yield
    rep = outcome.get_result()

    driver = item.funcargs.get("driver", None)

    if rep.when == "call":

        if rep.failed:
            logger.error(f"❌ TEST FAILED: {item.name}")
            logger.error(f"ERROR: {rep.longrepr}")

            if driver:
                try:
                    allure.attach(
                        driver.get_screenshot_as_png(),
                        name=f"{item.name}_failure",
                        attachment_type=allure.attachment_type.PNG
                    )
                    logger.info("Screenshot attached to Allure report")
                except Exception as e:
                    logger.exception("Failed to attach screenshot")

        elif rep.passed:
            logger.info(f"✅ TEST PASSED: {item.name}")