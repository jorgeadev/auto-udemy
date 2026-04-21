# Global logger instance
from datetime import datetime
import logging
from logging.handlers import RotatingFileHandler
from pathlib import Path
import sys
import threading
from typing import Optional


class AutoUdemyLogger:
	"""
	Custom Logger for Auto Udemy Application
	"""

	_instance: Optional["AutoUdemyLogger"] = None
	_lock = threading.Lock()

	def __new__(cls, *args, **kwargs):
		""" Ensure a singleton pattern with thread safety """
		if cls._instance is None:
			with cls._lock:
				if cls._instance is None:
					cls._instance = super().__new__(cls)
					cls._instance._initialized = False
		return cls._instance

	def __init__(
		self,
		log_dir: str = "logs",
		log_level: str = "DEBUG",
		console_level: str = "INFO",
		max_file_size: int = 5 * 1024 * 1024,  # 5MB
		backup_count: int = 5
	):
		"""
		Initialize the logger instance
		Args:
			log_dir: Directory for log files
			log_level: File logging level
			console_level: Console logging level  
			max_file_size: Maximum size of each log file
			backup_count: Number of backup files to keep
		"""

		if self._initialized:
			return

		self._initialized = True
		self._setup_log_dir(log_dir)
		self._setup_logger(log_level, console_level, max_file_size, backup_count)

	def _setup_log_dir(self, log_dir: str):
		""" Set up the log directory """
		# Get the project root directory (parent of src)
		current_dir = Path(__file__).parent
		project_root = current_dir.parent
		self.log_dir = project_root / log_dir

		# Create a logs directory if it doesn't exist
		self.log_dir.mkdir(parents=True, exist_ok=True)

	def _setup_logger(self, log_level: str, console_level: str, max_file_size: int, backup_count: int):
		""" Set up the logger with file and console handlers and formatters """

		# Create log filename with timestamp
		timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
		log_file = self.log_dir / f"auto_udemy_{timestamp}.log"

		# Configure logger
		self.logger = logging.getLogger("AutoUdemyLogger")
		self.logger.setLevel(getattr(logging, log_level.upper(), logging.DEBUG))

		# Remove existing handlers
		self.logger.handlers.clear()

		# Format strings
		file_format = "%(asctime)s - %(levelname)s - [%(filename)s:%(lineno)d] - %(message)s"
		console_format = "%(asctime)s - %(levelname)s - %(message)s"
		date_format = "%Y-%m-%d %H:%M:%S"

		# File handler with rotation
		file_handler = RotatingFileHandler(
			log_file,
			maxBytes=max_file_size,
			backupCount=backup_count,
			encoding="utf-8"
		)
		file_handler.setLevel(getattr(logging, log_level.upper(), logging.DEBUG))
		file_handler.setFormatter(logging.Formatter(file_format, date_format))

		# Console handler with colors
		console_handler = logging.StreamHandler(sys.stdout)
		console_handler.setLevel(getattr(logging, console_level.upper(), logging.INFO))
		console_handler.setFormatter(ColoredFormatter(console_format, date_format))

		self.logger.addHandler(file_handler)
		self.logger.addHandler(console_handler)

		# Store log file path
		self.log_file = log_file
        
		# Log session start
		self._log_session_start()
	
	def _log_session_start(self):
		""" Log the start of a new logging session """
		separator = "=" * 80
		self.logger.info(separator)
		self.logger.info("Auto Udemy - Logging Session Started")
		self.logger.info(f"Log File: {self.log_file}")
		self.logger.info(f"Timestamp: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
		self.logger.info(f"Python version: {sys.version}")
		self.logger.info(separator)
		
	def info(self, message: str) -> None:
		""" Log info message """
		self.logger.info(message)
	
	def debug(self, message: str) -> None:
		"""Log debug message."""
		self.logger.debug(message)
	
	def warning(self, message: str) -> None:
		"""Log warning message."""
		self.logger.warning(message)
	
	def error(self, message: str, exc_info: bool = False) -> None:
		"""Log an error message with optional exception info."""
		self.logger.error(message, exc_info = exc_info)
	
	def critical(self, message: str, exc_info: bool = False) -> None:
		"""Log critical message with optional exception info."""
		self.logger.critical(message, exc_info = exc_info)
	
	def success(self, message: str) -> None:
		"""Log the success message with special formatting."""
		record = self.logger.makeRecord(
			self.logger.name, logging.INFO, "", 0,
			f"[SUCCESS] ✅ {message}", None, None
		)
		record.custom_level = 'SUCCESS'
		self.logger.handle(record)

_logger: Optional[AutoUdemyLogger] = None
_logger_lock = threading.Lock()

def get_logger():
	"""	Get or create a logger instance (thread-safe)	"""
	global _logger
	if _logger is None:
		with _logger_lock:
			if _logger is None:
				print("Initializing Auto Udemy Logger...")
				_logger = AutoUdemyLogger()
	return _logger

class ColoredFormatter(logging.Formatter):
	""" Custom formatter to add colors to console logs based on severity """

	# ANSI color codes
	COLOR_CODES = {
		logging.DEBUG: "\033[94m",    # Blue
		logging.INFO: "\033[92m",     # Green
		logging.WARNING: "\033[93m",  # Yellow
		logging.ERROR: "\033[91m",    # Red
		logging.CRITICAL: "\033[95m"  # Magenta
	}
	RESET_CODE = "\033[0m"

	def __init__(self, fmt: str, datefmt: str, use_colors: bool = True):
		super().__init__(fmt, datefmt)
		self.use_colors = use_colors and sys.platform != "win32"

	def format(self, record: logging.LogRecord) -> str:
		color_code = self.COLOR_CODES.get(record.levelno, self.RESET_CODE)
		record.msg = f"{color_code}{record.msg}{self.RESET_CODE}"
		return super().format(record)