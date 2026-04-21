"""
Auto Udemy - Main GUI Application
Browse and redeem free Udemy courses from Couponami
"""
import threading
from datetime import datetime
import tkinter as tk
from tkinter import ttk, messagebox
from typing import Dict, List, Optional
from .scraper import CouponamiScraper
from .config import get_config
from .logger import get_logger


class AutoUdemyGUI:
	"""Main GUI Application Class for Auto Udemy"""
	
	def __init__(self, root):
		self.root = root
		self.config = get_config()
		self.logger = get_logger()
		
		# Configure the main window
		self.root.title(self.config.ui.window_title)
		self.root.geometry(self.config.ui.window_geometry)
		self.root.configure(bg = self.config.ui.primary_bg)
		
		# Initialize components
		self.scraper = CouponamiScraper()
		
		# State variables
		self.categories: Dict[str, List[Dict]] = { }
		self.current_courses: List[Dict] = []
		self.current_page: int = 1
		self.max_pages_per_load: int = 3
		self.filter_from_date: Optional[datetime] = None
		
		# UI state variables
		self.use_brave_automation = tk.BooleanVar(value = True)
		self.auto_enroll = tk.BooleanVar(value = True)
		self.show_paid_only = tk.BooleanVar(value = False)
		self.thread_count = tk.IntVar(value = 2)
		
		# Auto-redeem state
		self.auto_redeem_running: bool = False
		self.auto_redeem_stop_flag: bool = False
		self.current_redeem_index: int = 0
		
		# Setup UI and load initial data
		self._setup_ui()
		self._load_categories()
	
	def _setup_ui(self):
		""" Set up the GUI components """
		self._create_header()
		self._create_status_label()
		self._create_category_frame()
		self._create_courses_frame()
	
	def _create_header(self):
		""" Create the header section of the GUI """
		title_frame = tk.Frame(self.root, bg = self.config.ui.header_bg, pady = 15)
		title_frame.pack(fill = tk.X)
		
		title_label = tk.Label(
			title_frame,
			text = "Auto Udemy - Free Course Redeemer",
			font = self.config.ui.title_font,
			bg = self.config.ui.header_bg,
			fg = self.config.ui.header_fg
		)
		title_label.pack()
		
		subtitle_label = tk.Label(
			title_frame,
			text = "Discover and redeem free Udemy courses from Couponami",
			font = self.config.ui.subtitle_font,
			fg = '#ecf0f1',
			bg = self.config.ui.header_bg
		)
		subtitle_label.pack()
	
	def _create_category_frame(self) -> None:
		""" Create the category selection frame """
		category_frame = tk.LabelFrame(
			self.root,
			text = "📚 Select Category",
			font = ('Arial', 12, 'bold'),
			bg = '#ecf0f1',
			padx = 15,
			pady = 15
		)
		category_frame.pack(fill = tk.X, padx = 20, pady = 10)
		
		# Category Group Dropdown
		tk.Label(
			category_frame,
			text = "Category Group:",
			font = self.config.ui.label_font,
			bg = '#ecf0f1'
		).grid(row = 0, column = 0, sticky = 'w', pady = 5)
		
		self.category_group_var = tk.StringVar()
		self.category_group_combo = ttk.Combobox(
			category_frame,
			textvariable = self.category_group_var,
			state = 'readonly',
			width = 30,
			font = self.config.ui.label_font
		)
		self.category_group_combo.grid(row = 0, column = 1, padx = 10, pady = 5)
		self.category_group_combo.bind('<<ComboboxSelected>>', self._on_group_selected)

		# Specific Category Dropdown
		tk.Label(
			category_frame,
			text = "Specific Category:",
			font = self.config.ui.label_font,
			bg = '#ecf0f1'
		).grid(row = 1, column = 0, sticky = 'w', pady = 5)

		self.category_var = tk.StringVar()
		self.category_combo = ttk.Combobox(
			category_frame,
			textvariable = self.category_var,
			state = 'readonly',
			width = 30,
			font = self.config.ui.label_font
		)
		self.category_combo.grid(row = 1, column = 1, padx = 10, pady = 5)
		self.category_combo.bind('<<ComboboxSelected>>', lambda e: self._load_courses())

		# Load Courses Button
		self.load_btn = tk.Button(
			category_frame,
			text = "🔍 Load Courses",
			command = self._load_courses,
			bg = self.config.ui.accent_color,
			fg = 'white',
			font = self.config.ui.label_font,
			padx = 20,
			pady = 5,
			cursor = 'hand2'
		)
		self.load_btn.grid(row = 1, column = 2, padx = 10, pady = 5)

		# Pages per load
		tk.Label(
			category_frame,
			text = "Pages per load:",
			font = self.config.ui.label_font,
			bg = '#ecf0f1'
		).grid(row = 2, column = 0, sticky = 'w', pady = 5)

		self.pages_var = tk.StringVar(value = "3")
		pages_spinbox = tk.Spinbox(
			category_frame,
			from_ = 1,
			to = 10,
			textvariable = self.pages_var,
			width = 10,
			font = self.config.ui.label_font
		)
		pages_spinbox.grid(row = 2, column = 1, sticky = 'w', padx = 10, pady = 5)

		# # Paid courses filter
		# paid_filter_check = tk.Checkbutton(
		# 	category_frame,
		# 	text = "💰 Show Only Paid Courses",
		# 	variable = self.show_paid_only,
		# 	font = self.config.ui.label_font,
		# 	bg = '#ecf0f1',
		# 	command = self._apply_filter
		# )
		# paid_filter_check.grid(row = 2, column = 2, sticky = 'w', padx = 10, pady = 5)
		#
		# # Load the all paid courses button
		# self.load_all_paid_btn = tk.Button(
		# 	category_frame,
		# 	text = "💎 Load All Paid Courses",
		# 	command = self._load_all_paid_courses,
		# 	bg = self.config.ui.warning_color,
		# 	fg = 'white',
		# 	font = self.config.ui.label_font,
		# 	padx = 20,
		# 	pady = 5,
		# 	cursor = 'hand2'
		# )
		# self.load_all_paid_btn.grid(row = 3, column = 0, columnspan = 2, sticky = 'w', padx = 10, pady = 5)

		# # Date filter
		# tk.Label(
		# 	category_frame,
		# 	text = "From Date (YYYY-MM-DD):",
		# 	font = self.config.ui.label_font,
		# 	bg = '#ecf0f1'
		# ).grid(row = 4, column = 0, sticky = 'w', pady = 5)
		#
		# self.date_var = tk.StringVar()
		# date_entry = tk.Entry(
		# 	category_frame,
		# 	textvariable = self.date_var,
		# 	width = 15,
		# 	font = self.config.ui.label_font
		# )
		# date_entry.grid(row = 4, column = 1, sticky = 'w', padx = 10, pady = 5)
		#
		# self.apply_date_filter_btn = tk.Button(
		# 	category_frame,
		# 	text = "📅 Apply Date Filter",
		# 	command = self._apply_date_filter,
		# 	bg = '#16a085',
		# 	fg = 'white',
		# 	font = self.config.ui.label_font,
		# 	padx = 20,
		# 	pady = 5,
		# 	cursor = 'hand2'
		# )
		# self.apply_date_filter_btn.grid(row = 4, column = 2, padx = 10, pady = 5)
		#
		# # Load more button
		# self.load_more_btn = tk.Button(
		# 	category_frame,
		# 	text = "📄 Load More Pages",
		# 	command = self._load_more_courses,
		# 	bg = '#9b59b6',
		# 	fg = 'white',
		# 	font = self.config.ui.label_font,
		# 	padx = 20,
		# 	pady = 5,
		# 	cursor = 'hand2',
		# 	state = tk.DISABLED
		# )
		# self.load_more_btn.grid(row = 5, column = 0, columnspan = 3, padx = 10, pady = 5)
	
	def _create_status_label(self) -> None:
		""" Create the status label at the bottom of the GUI """
		self.status_label = tk.Label(
			self.root,
			text = "Ready - Select a category to start",
			font = ('Arial', 9),
			bg = self.config.ui.primary_bg,
			fg = '#7f8c8d'
		)
		self.status_label.pack(pady = 5)
		
	def _create_courses_frame(self) -> None:
		""" Create the courses list frame """
		courses_frame = tk.LabelFrame(
			self.root,
			text = "📖 Available Courses",
			font = ('Arial', 12, 'bold'),
			bg = '#ecf0f1',
			padx = 15,
			pady = 15
		)
		courses_frame.pack(fill = tk.BOTH, expand = True, padx = 20, pady = 10)
		
		# Create Treeview
		columns = ('Title', 'Category', 'Price', 'Expiry')
		self.courses_tree = ttk.Treeview(
			courses_frame,
			columns = columns,
			show = 'tree headings',
			height = 15
		)
		
		# Configure columns
		self.courses_tree.heading('#0', text = '#')
		self.courses_tree.heading('Title', text = 'Course Title')
		self.courses_tree.heading('Category', text = 'Category')
		self.courses_tree.heading('Price', text = 'Price')
		self.courses_tree.heading('Expiry', text = 'Expires')
		
		self.courses_tree.column('#0', width = 50, anchor = 'center')
		self.courses_tree.column('Title', width = 450)
		self.courses_tree.column('Category', width = 130)
		self.courses_tree.column('Price', width = 120)
		self.courses_tree.column('Expiry', width = 130)
		
		# Scrollbar
		scrollbar = ttk.Scrollbar(
			courses_frame,
			orient = tk.VERTICAL,
			command = self.courses_tree.yview
		)
		self.courses_tree.configure(yscrollcommand = scrollbar.set)
		
		self.courses_tree.pack(side = tk.LEFT, fill = tk.BOTH, expand = True)
		scrollbar.pack(side = tk.RIGHT, fill = tk.Y)
		
		# Double-click to redeem
		# self.courses_tree.bind('<Double-Button-1>', self._redeem_course)
	
	# ==================== Category Methods ====================
	def _load_categories(self) -> None:
		""" Load categories from Couponami """
		self._update_status("Loading categories...")
		
		def fetch():
			self.categories = self.scraper.get_categories()
			self.root.after(0, self._update_category_dropdowns)
		
		threading.Thread(target = fetch, daemon = True).start()
	
	def _update_category_dropdowns(self) -> None:
		""" Update the category dropdowns with fetched data """
		if self.categories:
			groups = list(self.categories.keys())
			self.category_group_combo['values'] = groups
			if groups:
				self.category_group_combo.current(0)
				self._on_group_selected()
			self._update_status(f"Loaded {len(groups)} category groups")
		else:
			self._update_status("Failed to load categories")
			messagebox.showerror("Error", "Failed to load categories from Couponami")
	
	def _on_group_selected(self, event=None) -> None:
		""" Handle category group selection """
		group = self.category_group_var.get()
		if group and group in self.categories:
			categories = [cat["name"] for cat in self.categories[group]]
			self.category_combo["values"] = categories
			if categories:
				self.category_combo.current(0)
				self._update_status(f"Selected {group} - {len(categories)} categories available")
	
	# ==================== Course Loading Methods ====================
	def _load_courses(self) -> None:
		""" Load courses for the selected category """
		category_name = self.category_var.get()
		group = self.category_group_var.get()
		
		if not category_name or not group:
			messagebox.showwarning("Warning", "Please select a category first")
			return
		
		category_slug = self._get_category_slug(group, category_name)
		if not category_slug:
			messagebox.showerror("Error", "Category not found")
			return
		
		self.current_page = 1
		max_pages = self._get_pages_count()

		self._update_status(f"Loading {max_pages} page(s) of courses for {category_name}...")
		self.load_btn.config(state = tk.DISABLED)
		# self.load_more_btn.config(state = tk.DISABLED)

		def fetch():
			courses = self.scraper.get_courses_by_category(category_slug, page = 1, max_pages = max_pages)
			self.current_courses = courses
			self.current_page = max_pages + 1
			# self.root.after(0, lambda: self._display_courses(courses))

		threading.Thread(target = fetch, daemon = True).start()
	
	def _get_category_slug(self, group: str, category_name: str) -> Optional[str]:
		""" Get category slug from group and name """
		for cat in self.categories.get(group, []):
			if cat["name"] == category_name:
				return cat["slug"]
		return None
	
	def _get_pages_count(self) -> int:
		""" Get the pages count from UI """
		try:
			return int(self.pages_var.get())
		except ValueError:
			return 3
	
	# ==================== Course Display Methods ====================
	def _update_status(self, message: str) -> None:
		""" Update the status label """
		self.status_label.config(text = f"Status: {message}")

def main():
	"""Main Entry Point for Auto Udemy GUI Application"""
	root = tk.Tk()
	AutoUdemyGUI(root)
	root.mainloop()


if __name__ == "__main__":
	main()
