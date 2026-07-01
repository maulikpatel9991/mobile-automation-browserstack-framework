# config/config_loader.py

import yaml
import os
from utils.logger import get_logger

logger = get_logger("config")


class Config:

    def __init__(self):
        path = os.path.join(os.path.dirname(__file__), "config.yaml")

        with open(path) as f:
            self.data = yaml.safe_load(f)

        logger.info("Config file loaded successfully")

    def override(self, pytest_config):
        logger.info("Applying CLI overrides (if any)")

        env = pytest_config.getoption("--env")
        platform = pytest_config.getoption("--platform")
        execution = pytest_config.getoption("--execution")

        if env:
            logger.info(f"Overriding env: {env}")
            self.data["env"] = env

        if platform:
            logger.info(f"Overriding platform: {platform}")
            self.data["platform"] = platform

        if execution:
            logger.info(f"Overriding execution: {execution}")
            self.data["execution"] = execution

        logger.info(f"Final config state: env={self.data['env']}, "
                    f"platform={self.data['platform']}, "
                    f"execution={self.data['execution']}")

    def get(self, key, default=None):
        return self.data.get(key, default)

    def get_env_config(self):
        try:
            env = self.data["env"]
            platform = self.data["platform"]

            config = self.data["environments"][env][platform]

            logger.info(f"Loaded environment config: {env} -> {platform}")
            return config

        except KeyError as e:
            logger.exception("Invalid environment configuration")
            raise Exception(f"Config missing key: {e}")

    def execution(self):
        return self.data.get("execution", "local")

    def platform(self):
        return self.data.get("platform", "android")

    def bs(self):
        return self.data.get("browserstack", {})

    def local(self):
        return self.data.get("local", {})