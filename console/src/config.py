"""
Auto Udemy Configuration Module
Centralized configuration with environment variable support and validation
"""

import os
from pathlib import Path
from typing import List, Optional
from dataclasses import dataclass, field


class Config:
	"""
	Global Configuration for Auto Udemy Application
	Main configuration class that aggregates all configuration settings
    Supports loading from environment variables
	"""
	
	def __init__(self):
		self.browser = BrowserConfig()
		self.scraping = ScrapingConfig()
		self.enrollment = EnrollmentConfig()
		self.ui = UIConfig()
		self.logging = LoggingConfig()
		
		# Project root directory
		self._project_root: Optional[Path] = None
		
		# Load from environment variables if needed
		self._load_from_env()
	
	def _load_from_env(self):
		""" Load configuration settings from environment variables """
		# Browser settings
		timeout = os.getenv("AUTO_UDEMY_BROWSER_TIMEOUT")
		if timeout:
			self.browser.timeout = int(timeout)
		
		headless = os.getenv("AUTO_UDEMY_HEADLESS")
		if headless:
			self.browser.headless = headless.lower() in ("true", "1", "yes")
		
		# Scraping settings
		delay = os.getenv("AUTO_UDEMY_REQUEST_DELAY")
		if delay:
			self.scraping.request_delay = float(delay)
		
		retries = os.getenv("AUTO_UDEMY_MAX_RETRIES")
		if retries:
			self.scraping.max_retries = int(retries)
		
		# Enrollment settings
		auto_enroll = os.getenv("AUTO_UDEMY_AUTO_ENROLL")
		if auto_enroll:
			self.enrollment.auto_enroll = auto_enroll.lower() in ("true", "1", "yes")
		
		# Logging settings
		log_level = os.getenv("AUTO_UDEMY_LOG_LEVEL")
		if log_level:
			self.logging.log_level = log_level.upper()
	
	def get_category_url(self, category_slug: str) -> str:
		""" Generate the full URL for a category """
		return f"{self.scraping.base_url}/category/{category_slug}"
	
	def get_page_url(self, category_slug: str, page: int) -> str:
		""" Generate the full URL for a category page """
		base = self.get_category_url(category_slug)
		return f"{base}/{page}" if page > 1 else base


# Singleton instance
_config: Optional[Config] = None


def get_config() -> Config:
	""" Get or create the global configuration instance """
	global _config
	if _config is None:
		_config = Config()
	return _config

# Category definitions
CATEGORY_GROUPS = {
    "Development": [
        "android", "angular", "bootstrap", "c", "cpp", "csharp", "css",
        "data-structure", "debug-test", "development-tools", "django",
        "drupal", "e-commerce", "flask", "game-development", "git",
        "html", "ios", "java", "javascript", "jquery", "laravel",
        "machine-learning", "mobile-development", "mysql", "node-js",
        "php", "programming", "python", "react", "ruby", "spring",
        "sql", "swift", "unity", "vue-js", "web-development", "wordpress"
    ],
    "Graphic Design": [
        "3d-model", "after-effects", "animation", "graphic-design",
        "photography", "photoshop", "premiere-pro", "video-design"
    ],
    "Network & System": [
        "aws", "hosting", "linux", "mac", "network-security",
        "windows", "windows-server"
    ],
    "Other": [
        "academic", "blockchain", "business", "certification",
        "health-fitness", "languages", "lifestyle", "marketing",
        "music", "office-productivity", "personal-development",
        "social-media", "teaching"
    ]
}

# URL patterns to skip when scraping
SKIP_URL_PATTERNS = [
    "/category", "/language", "/search", "/contact", "/all", "/policies",
    "twitter.com", "facebook.com", "linkedin.com", "t.me", "/feed",
    "Popular | Last 5 Days"
]

@dataclass
class BrowserConfig:
	""" Browser-related configuration settings """
	timeout: int = 30
	page_load_timeout: int = 30
	implicit_wait: int = 10
	headless: bool = False
	user_agent: str = (
		"Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
		"AppleWebKit/537.36 (KHTML, like Gecko)"
		"Chrome/120.0.0.0"
		"Safari/537.36"
	)
	
	# Chrome profile settings
	use_persistent_profile: bool = True
	profile_dir_name: str = "chrome_udemy_profile"
	
	# Brave browser paths settings
	brave_paths: List[str] = field(default_factory = lambda: [
		r"C:\Program Files\BraveSoftware\Brave-Browser\Application\brave.exe",
		r"C:\Program Files (x86)\BraveSoftware\Brave-Browser\Application\brave.exe",
	])


@dataclass
class ScrapingConfig:
	""" Scraping related configuration settings """
	base_url: str = "https://www.couponami.com"
	request_delay: float = 1.0  # seconds between requests
	max_retries: int = 3
	retry_delay: float = 2.0  # seconds between retries
	max_pages_per_load: int = 3
	
	# Request headers
	user_agent: str = (
		"Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
		"AppleWebKit/537.36 (KHTML, like Gecko) "
		"Chrome/120.0.0.0 "
		"Safari/537.36"
	)


@dataclass
class EnrollmentConfig:
	""" Enrollment related configuration settings """
	auto_enroll: bool = True
	wait_after_click: float = 4.0  # seconds to wait after clicking enroll
	verification_timeout: int = 5  # seconds to wait for verification
	login_wait_time: int = 45  # seconds to wait for manual login on the first run
	
	# Sound notification settings
	play_success_sound: bool = True
	success_beep_frequencies: List[int] = field(default_factory = lambda: [800, 1000])
	success_beep_duration: int = 150  # milliseconds


@dataclass
class UIConfig:
	""" UI related configuration settings """
	window_title: str = "Auto Udemy - Free Course Redeemer"
	window_geometry: str = "1920x1080"
	
	# TODO: Change the colors and fonts as needed
	# Colors
	primary_bg: str = "#0f172b"
	header_bg: str = "#2c3e50"
	header_fg: str = "white"
	accent_color: str = "#3498db"
	success_color: str = "#27ae60"
	warning_color: str = "#f39c12"
	error_color: str = "#e74c3c"
	
	# Fonts
	title_font: tuple = ("Arial", 18, "bold")
	subtitle_font: tuple = ("Arial", 10)
	label_font: tuple = ("Arial", 10)
	button_font: tuple = ("Arial", 11, "bold")


@dataclass
class LoggingConfig:
	# TODO: See if these settings are needed because logger.py seems to have its own settings
	""" Logging related configuration settings """
	log_dir: str = "logs"
	log_level: str = "DEBUG"
	console_level: str = "INFO"
	log_format: str = "%(asctime)s - %(levelname)s - %(message)s"
	date_format: str = "%Y-%m-%d %H:%M:%S"
	max_log_files: int = 10  # Maximum number of log files to keep
