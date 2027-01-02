from django.test import SimpleTestCase

from kpa_project.logging_config import LOGGING, LOG_BASE_PATH


class LoggingConfigTests(SimpleTestCase):
    def test_rotating_file_handlers_use_expected_defaults(self):
        file_handlers = (
            "django.file",
            "requests.file",
            "errors.file",
            "forms_api.file",
            "database.file",
        )

        for handler_name in file_handlers:
            handler = LOGGING["handlers"][handler_name]
            self.assertEqual(
                handler["class"],
                "logging.handlers.RotatingFileHandler",
            )
            self.assertEqual(handler["backupCount"], 5)

    def test_log_directory_is_created(self):
        self.assertTrue(LOG_BASE_PATH.is_dir())

    def test_project_loggers_use_named_handlers(self):
        for logger_name in ("forms_api", "kpa_project", "django.request"):
            logger_config = LOGGING["loggers"][logger_name]
            self.assertIn("console", logger_config["handlers"])
            self.assertLessEqual(
                len(logger_config["handlers"]),
                3,
            )
