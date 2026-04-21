"""
Couponami Scraper Module
Handles fetching categories and courses from Couponami website
Refactored with improved error handling, type hints, and configuration support
"""
import re
import time
from typing import Dict, List, Optional
import requests
from bs4 import BeautifulSoup

from .config import get_config, CATEGORY_GROUPS, SKIP_URL_PATTERNS
from .logger import get_logger
from .utils import format_category_name, clean_title


class ScraperError(Exception):
	""" Custom exception for scraper errors """
	pass


def _should_skip_link(href: str) -> bool:
	"""Check if a link should be skipped."""
	return any(skip in href for skip in SKIP_URL_PATTERNS)


class CouponamiScraper:
	"""
	Scraper for Couponami Udemy Coupons
	Features:
		- Category fetching with caching
		- Paginated course retrieval
		- Coupon link extraction
		- Retry logic for failed requests
	"""
	
	def __init__(self):
		"""Initialize the scraper with configuration and logger"""
		self.config = get_config()
		self.logger = get_logger()
		
		# Set up a session with default headers
		self.session = requests.Session()
		self.session.headers.update(
			{
				"User-Agent"     : self.config.scraping.user_agent,
				"Accept"         : "text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8",
				"Accept-Language": "en-US,en;q=0.5",
				"Connection"     : "keep-alive",
			}
		)
		
		# Cache for categories
		self._categories_cache: Optional[Dict[str, List[Dict[str, str]]]] = None
		
	@property
	def base_url(self) -> str:
		"""Get base URL from configuration."""
		return self.config.scraping.base_url
	
	def _make_request(
			self,
			url: str,
			method: str = 'GET',
			**kwargs
	) -> requests.Response:
		"""
		Make an HTTP request with retry logic.
		Args:
			url: Request URL
			method: HTTP method
			**kwargs: Additional arguments for requests
		Returns:
			Response object
		Raises:
			ScraperError: If all retries fail
		"""
		last_error = None
		
		for attempt in range(self.config.scraping.max_retries):
			try:
				response = self.session.request(method, url, timeout = self.config.browser.timeout, **kwargs)
				response.raise_for_status()
				return response
			
			except requests.RequestException as e:
				last_error = e
				self.logger.warning(f"Request attempt {attempt + 1} failed: {e}")
				
				if attempt < self.config.scraping.max_retries - 1:
					time.sleep(self.config.scraping.retry_delay)
		
		raise ScraperError(f"Failed to fetch {url} after {self.config.scraping.max_retries} attempts: {last_error}")
	
	def get_categories(self) -> Dict[str, List[Dict[str, str]]]:
		"""
		Fetch all available course categories.
		Returns:
			Dictionary with category groups and their subcategories
		"""
		
		# Return cache categories if available
		if self._categories_cache is not None:
			return self._categories_cache
		try:
			categories: Dict[str, List[Dict[str, str]]] = {}
			for group_name, category_slugs in CATEGORY_GROUPS.items():
				categories[group_name] = []
				
				for slug in category_slugs:
					categories[group_name].append({
						"name": format_category_name(slug),
						"slug": slug,
						"url" : f'{self.base_url}/category/{slug}'
					})
			
			# Cache the result
			self._categories_cache = categories
			self.logger.info(f"Loaded {sum(len(cats) for cats in categories.values())} categories")
			
			return categories
		except Exception as e:
			self.logger.error(f"Error fetching categories: {e}")
			return {}
	
	def get_courses_by_category(
			self,
			category_slug: str,
			page: int = 1,
			max_pages: int = 1
	) -> List[Dict[str, str]]:
		"""
		Fetch courses from a specific category.
		Args:
			category_slug: The category slug (e.g., 'python', 'web-development')
			page: Starting page number for pagination
			max_pages: Maximum number of pages to fetch
		Returns:
			List of course dictionaries with title, url, price, and expiry date
		"""
		all_courses: List[Dict[str, str]] = []
		
		for current_page in range(page, page + max_pages):
			try:
				courses = self._fetch_page(category_slug, current_page)
				
				if not courses:
					self.logger.debug(f"No courses found on page {current_page}, stopping pagination")
					break
				
				all_courses.extend(courses)
				self.logger.info(f"Found {len(courses)} courses on page {current_page}")
				
				# Small delay between pages to avoid rate limiting
				if current_page < page + max_pages - 1:
					time.sleep(self.config.scraping.request_delay)
			
			except ScraperError as e:
				self.logger.error(f"Error fetching page {current_page}: {e}")
				break
		
		self.logger.info(f"Total courses fetched: {len(all_courses)}")
		return all_courses
	
	def _fetch_page(self, category_slug: str, page: int) -> List[Dict[str, str]]:
		"""
		Fetch a single page of courses.
		Args:
			category_slug: Category slug
			page: Page number
		Returns:
			List of course dictionaries
		"""
		url = self.config.get_page_url(category_slug, page)
		self.logger.debug(f"Fetching: {url}")
		
		response = self._make_request(url)
		soup = BeautifulSoup(response.content, 'lxml')
		
		return self._parse_courses(soup, category_slug)
	
	def _parse_courses(self, soup: BeautifulSoup, category_slug: str) -> List[Dict[str, str]]:
		"""
		Parse courses from page HTML.

		Args:
			soup: BeautifulSoup object of the page
			category_slug: Category being parsed

		Returns:
			List of course dictionaries
		"""
		courses: List[Dict[str, str]] = []
		seen_urls: set = set()
		
		# Find all links on the page
		all_links = soup.find_all('a', href = True)
		page_html = str(soup)
		
		for link in all_links:
			href = link.get('href', '')
			
			# Skip non-course links
			if _should_skip_link(href):
				continue
			
			# Check if it's a valid course link
			if 'couponami.com' not in href or '/' not in href.split('couponami.com')[-1]:
				continue
			
			course_url = href if href.startswith('http') else self.base_url + href
			
			# Skip duplicates
			if course_url in seen_urls:
				continue
			
			# Get and clean title
			title = clean_title(link.get_text(strip = True))
			
			# Skip invalid titles
			if not title or len(title) < 10:
				continue
			
			# Skip numbered items from the "Popular" section
			if re.match(r'^\d+\-\)', title):
				continue
			
			# Extract price and expiry
			price_display, expiry_date = self._extract_course_metadata(link, page_html)
			
			course = {
				'title'   : title,
				'url'     : course_url,
				'category': category_slug,
				'price'   : price_display,
				'expiry'  : expiry_date
			}
			
			courses.append(course)
			seen_urls.add(course_url)
		
		return courses
	
	