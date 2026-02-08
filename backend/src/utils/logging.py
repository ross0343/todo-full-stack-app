import logging
import sys
from datetime import datetime
from typing import Any, Dict, Optional
from enum import Enum


class LogLevel(Enum):
    DEBUG = "DEBUG"
    INFO = "INFO"
    WARNING = "WARNING"
    ERROR = "ERROR"
    CRITICAL = "CRITICAL"


class TodoLogger:
    """
    Custom logger for the todo application with structured logging.
    """
    def __init__(self, name: str = "TodoApp", level: LogLevel = LogLevel.INFO):
        self.logger = logging.getLogger(name)
        self.logger.setLevel(getattr(logging, level.value))

        # Create handler if not already configured
        if not self.logger.handlers:
            handler = logging.StreamHandler(sys.stdout)
            formatter = logging.Formatter(
                '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
            )
            handler.setFormatter(formatter)
            self.logger.addHandler(handler)

    def _log(self, level: LogLevel, message: str, extra: Optional[Dict[str, Any]] = None):
        """Internal method to log with additional context."""
        log_method = getattr(self.logger, level.value.lower())
        if extra:
            message = f"{message} | Context: {extra}"
        log_method(message)

    def debug(self, message: str, extra: Optional[Dict[str, Any]] = None):
        self._log(LogLevel.DEBUG, message, extra)

    def info(self, message: str, extra: Optional[Dict[str, Any]] = None):
        self._log(LogLevel.INFO, message, extra)

    def warning(self, message: str, extra: Optional[Dict[str, Any]] = None):
        self._log(LogLevel.WARNING, message, extra)

    def error(self, message: str, extra: Optional[Dict[str, Any]] = None):
        self._log(LogLevel.ERROR, message, extra)

    def critical(self, message: str, extra: Optional[Dict[str, Any]] = None):
        self._log(LogLevel.CRITICAL, message, extra)


# Create a global logger instance
app_logger = TodoLogger()


def get_logger(name: str = "TodoApp") -> TodoLogger:
    """Get a logger instance with the specified name."""
    return TodoLogger(name=name)


# Context manager for logging function execution
class LogExecution:
    def __init__(self, logger: TodoLogger, operation: str):
        self.logger = logger
        self.operation = operation
        self.start_time = None

    def __enter__(self):
        self.start_time = datetime.now()
        self.logger.info(f"Starting {self.operation}")
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        duration = datetime.now() - self.start_time
        if exc_type is None:
            self.logger.info(f"Completed {self.operation} in {duration.total_seconds():.2f}s")
        else:
            self.logger.error(
                f"Failed {self.operation} after {duration.total_seconds():.2f}s",
                extra={"error": str(exc_val), "type": exc_type.__name__}
            )