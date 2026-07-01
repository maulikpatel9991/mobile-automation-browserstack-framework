# drivers/driver_factory.py

from appium import webdriver
from appium.options.android import UiAutomator2Options
from appium.options.ios import XCUITestOptions
from config.config_loader import Config
from utils.logger import get_logger

logger = get_logger("driver")


def create_driver(pytest_config=None):
    try:
        logger.info("========== DRIVER INITIALIZATION START ==========")

        config = Config()

        if pytest_config:
            logger.info("Applying pytest CLI overrides to config")
            config.override(pytest_config)

        execution = config.execution()
        platform = config.platform()
        env_caps = config.get_env_config()

        logger.info(f"Execution mode: {execution}")
        logger.info(f"Platform selected: {platform}")
        logger.info(f"Environment capabilities: {env_caps}")

        # Select options
        if platform == "android":
            options = UiAutomator2Options()
        else:
            options = XCUITestOptions()

        options.platform_name = platform.capitalize()
        options.device_name = env_caps["deviceName"]
        options.platform_version = env_caps["platformVersion"]
        options.app = env_caps["app"]

        logger.info("Base capabilities set successfully")

        if execution == "local":
            url = config.local()["url"]
            logger.info(f"Running locally on: {url}")

        else:
            url = config.bs()["url"]
            bs_config = config.bs()

            logger.info(f"Running on BrowserStack: {url}")

            options.set_capability("bstack:options", {
                "userName": bs_config["username"],
                "accessKey": bs_config["access_key"],
                "sessionName": f"{platform}-{config.get('env')}",
            })

            logger.info("BrowserStack capabilities attached")

        logger.info(f"Final Appium URL: {url}")
        logger.info(f"Final capabilities ready: {options.capabilities}")

        driver = webdriver.Remote(command_executor=url, options=options)
        driver.implicitly_wait(10)

        logger.info("Driver session created successfully")
        logger.info("========== DRIVER INITIALIZATION END ==========")

        return driver

    except Exception as e:
        logger.exception("❌ DRIVER INITIALIZATION FAILED")
        raise