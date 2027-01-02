"""
Logging configuration for KPA Django project.
Comprehensive logging with JSON formatting for better Datadog integration.
"""

from pathlib import Path

from decouple import config

BASE_DIR = Path(__file__).resolve().parent.parent
LOG_BASE_PATH = Path(config("LOG_DIR", default=BASE_DIR / "logs")).expanduser()
LOG_BASE_PATH.mkdir(parents=True, exist_ok=True)

LOG_LEVEL = config("LOG_LEVEL", default="INFO").upper()
MAX_LOG_BYTES = config("LOG_MAX_BYTES", default=10 * 1024 * 1024, cast=int)
LOG_BACKUP_COUNT = config("LOG_BACKUP_COUNT", default=5, cast=int)

JSON_FORMAT = (
    "%(asctime)s %(levelname)s %(name)s %(pathname)s %(filename)s "
    "%(module)s %(funcName)s %(lineno)d %(message)s"
)

VERBOSE_FORMAT = "||".join(
    [
        "CREATED ON: %(asctime)s",
        "LEVEL: %(levelname)s",
        "LOGGER : %(name)s",
        "PATH: %(pathname)s",
        "FILE NAME: %(filename)s",
        "MODULE : %(module)s",
        "FUNCTION NAME : %(funcName)s",
        "LINE NO: %(lineno)d",
        "MESSAGE: %(message)s",
    ]
)


def _rotating_file_handler(filename, level="INFO"):
    return {
        "level": level,
        "class": "logging.handlers.RotatingFileHandler",
        "formatter": "json",
        "filename": str(LOG_BASE_PATH / filename),
        "maxBytes": MAX_LOG_BYTES,
        "backupCount": LOG_BACKUP_COUNT,
    }


LOGGING = {
    "version": 1,
    "disable_existing_loggers": False,
    "filters": {
        "require_debug_false": {
            "()": "django.utils.log.RequireDebugFalse",
        },
        "require_debug_true": {
            "()": "django.utils.log.RequireDebugTrue",
        },
    },
    "formatters": {
        "json": {
            "()": "pythonjsonlogger.jsonlogger.JsonFormatter",
            "format": JSON_FORMAT,
        },
        "verbose": {"format": VERBOSE_FORMAT},
        "simple": {"format": "%(levelname)s %(message)s"},
    },
    "handlers": {
        "console": {
            "level": LOG_LEVEL,
            "class": "logging.StreamHandler",
            "formatter": "json",
        },
        "django.file": _rotating_file_handler("django.log", LOG_LEVEL),
        "requests.file": _rotating_file_handler("requests.log", LOG_LEVEL),
        "errors.file": _rotating_file_handler("errors.log", "ERROR"),
        "forms_api.file": _rotating_file_handler("forms_api.log", LOG_LEVEL),
        "database.file": _rotating_file_handler("database.log", LOG_LEVEL),
        "mail_admins": {
            "level": "ERROR",
            "class": "django.utils.log.AdminEmailHandler",
            "filters": ["require_debug_false"],
            "formatter": "verbose",
            "include_html": True,
        },
    },
    "loggers": {
        "django": {
            "handlers": ["console", "django.file", "mail_admins"],
            "level": LOG_LEVEL,
            "propagate": True,
        },
        "django.request": {
            "handlers": ["console", "requests.file"],
            "level": LOG_LEVEL,
            "propagate": False,
        },
        "django.server": {
            "handlers": ["console", "requests.file"],
            "level": LOG_LEVEL,
            "propagate": False,
        },
        "django.db.backends": {
            "handlers": ["console", "database.file"],
            "level": LOG_LEVEL,
            "propagate": False,
        },
        "django.security": {
            "handlers": ["console", "errors.file", "mail_admins"],
            "level": "ERROR",
            "propagate": False,
        },
        "forms_api": {
            "handlers": ["console", "forms_api.file", "mail_admins"],
            "level": LOG_LEVEL,
            "propagate": False,
        },
        "kpa_project": {
            "handlers": ["console", "django.file", "mail_admins"],
            "level": LOG_LEVEL,
            "propagate": False,
        },
        "": {
            "handlers": ["console", "errors.file", "mail_admins"],
            "level": "ERROR",
            "propagate": True,
        },
    },
}
