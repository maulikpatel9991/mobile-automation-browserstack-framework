# utils/browserstack_manager.py

import requests
from utils.logger import get_logger

logger = get_logger("browserstack")


class BrowserStackManager:

    def __init__(self, driver, config, log_file):
        self.driver = driver
        self.config = config
        self.log_file = log_file

    def upload_logs(self):
        try:
            session_id = self.driver.session_id

            logger.info(f"Uploading logs for session: {session_id}")

            url = f"https://api.browserstack.com/automate/sessions/{session_id}/logs"

            with open(self.log_file, "rb") as f:
                response = requests.post(
                    url,
                    auth=(
                        self.config.bs()["username"],
                        self.config.bs()["access_key"]
                    ),
                    files={"file": f}
                )

            logger.info(f"BrowserStack log upload status: {response.status_code}")

        except Exception as e:
            logger.exception("Failed to upload BrowserStack logs")