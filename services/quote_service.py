"""
Quote Service - Handles fetching quotes from external API and local file
"""
import requests
import random
from typing import Optional, Dict, Any, List


class QuoteService:
    """Service for fetching random quotes from TheQuotesHub API or local file"""
    
    API_BASE_URL = "https://thequoteshub.com/api"
    FILE_URL = "https://matteo.vaccari.name/aw/files/quotes.txt"
    
    def __init__(self, timeout: int = 10):
        """
        Initialize the quote service
        
        Args:
            timeout: Request timeout in seconds
        """
        self.timeout = timeout
        self._cached_file_quotes = None
    
    def get_random_quote(self) -> Optional[Dict[str, Any]]:
        """
        Fetch a random quote from the API
        
        Returns:
            Dictionary containing quote data or None if request fails
            Example: {
                'text': 'Quote text',
                'author': 'Author name',
                'tags': ['tag1', 'tag2'],
                'id': 12345
            }
        """
        try:
            response = requests.get(self.API_BASE_URL, timeout=self.timeout)
            response.raise_for_status()
            return response.json()
        except Exception as e:
            print(f"Error fetching quote: {e}")
            return None
    
    def get_file_quotes(self) -> List[Dict[str, str]]:
        """
        Fetch and parse quotes from the text file
        
        Returns:
            List of quote dictionaries with 'text' and 'author' keys
        """
        if self._cached_file_quotes is not None:
            return self._cached_file_quotes
        
        try:
            response = requests.get(self.FILE_URL, timeout=self.timeout)
            response.raise_for_status()
            quotes = self._parse_quotes_file(response.text)
            self._cached_file_quotes = quotes
            return quotes
        except Exception as e:
            print(f"Error fetching quotes file: {e}")
            return []
    
    def _parse_quotes_file(self, content: str) -> List[Dict[str, str]]:
        """
        Parse the quotes text file format
        
        Format: 
        Quote text
        \tAuthor name
        %
        
        Args:
            content: Raw file content
            
        Returns:
            List of quote dictionaries
        """
        quotes = []
        
        # Split by % delimiter
        raw_quotes = content.split('%')
        
        for raw_quote in raw_quotes:
            # Skip empty entries
            if not raw_quote.strip():
                continue
            
            lines = raw_quote.strip().split('\n')
            
            if not lines:
                continue
            
            # Find the line that starts with a tab (author line)
            quote_lines = []
            author = "Unknown"
            
            for line in lines:
                if line.startswith('\t'):
                    # This is the author line - strip tab and leading dashes
                    author = line.strip().lstrip('-').strip()
                else:
                    # This is part of the quote text
                    quote_lines.append(line)
            
            quote_text = '\n'.join(quote_lines).strip()
            
            if quote_text:
                quotes.append({
                    'text': quote_text,
                    'author': author
                })
        
        return quotes
    
    def get_random_file_quote(self, search_term: Optional[str] = None) -> Optional[Dict[str, str]]:
        """
        Get a random quote from the file, optionally filtered by search term
        
        Args:
            search_term: Optional string to search for in quote text (case-insensitive)
            
        Returns:
            Dictionary with 'text' and 'author' or None if no quotes found
        """
        quotes = self.get_file_quotes()
        
        if not quotes:
            return None
        
        # Filter by search term if provided
        if search_term:
            filtered_quotes = [
                q for q in quotes 
                if search_term.lower() in q['text'].lower()
            ]
            if not filtered_quotes:
                return None
            quotes = filtered_quotes
        
        return random.choice(quotes)
    
    def format_quote(self, quote_data: Optional[Dict[str, Any]], source: str = 'api') -> Dict[str, Any]:
        """
        Format quote data into a consistent response structure
        
        Args:
            quote_data: Raw quote data from API or file
            source: 'api' or 'file' to indicate the source
            
        Returns:
            Formatted quote dictionary
        """
        if not quote_data:
            return {
                'success': False,
                'error': 'Unable to fetch quote'
            }
        
        if source == 'file':
            return {
                'success': True,
                'quote': {
                    'text': quote_data.get('text', ''),
                    'author': quote_data.get('author', 'Unknown'),
                    'tags': [],
                    'id': None
                }
            }
        
        # API format
        return {
            'success': True,
            'quote': {
                'text': quote_data.get('text', ''),
                'author': quote_data.get('author', 'Unknown'),
                'tags': quote_data.get('tags', []),
                'id': quote_data.get('id')
            }
        }
