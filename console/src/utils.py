import re


def format_category_name(slug: str) -> str:
	"""
	Format category slug to human-readable name.
	Args:
		slug: Category slug (e.g., 'web-development')
	Returns:
		Formatted name (e.g., 'Web Development')
	"""
	if not slug:
		return ""
	
	# Handle special cases
	special_cases = {
		'cpp'     : 'C++',
		'csharp'  : 'C#',
		'ios'     : 'iOS',
		'aws'     : 'AWS',
		'3d-model': '3D Model',
		'node-js' : 'Node.js',
		'vue-js'  : 'Vue.js',
	}
	
	if slug.lower() in special_cases:
		return special_cases[slug.lower()]
	
	return slug.replace('-', ' ').title()


def clean_title(title: str) -> str:
	"""
	Clean and normalize the course title.
	Args:
		title: Raw course title
	Returns:
		Cleaned title with normalized whitespace and removed prefixes
	"""
	if not title:
		return ""
	
	# Remove extra whitespace and normalize
	title = ' '.join(title.split())
	
	# Remove common prefixes (case-insensitive)
	prefixes_to_remove = [
		r'^\[FREE\]\s*',
		r'^\[Free\]\s*',
		r'^FREE\s*[-:]\s*',
		r'^Free\s*[-:]\s*',
		r'^\d+\-\)\s*',  # Numbered items like "1-)"
	]
	
	for pattern in prefixes_to_remove:
		title = re.sub(pattern, '', title, flags = re.IGNORECASE)
	
	# Remove trailing/leading punctuation artifacts
	title = title.strip(' -:[]')
	
	return title.strip()