"""
Tests for Quote Service
"""
import pytest
from unittest.mock import patch, Mock
from services.quote_service import QuoteService


class TestQuoteService:
    """Test suite for QuoteService"""
    
    def setup_method(self):
        """Set up test fixtures"""
        self.service = QuoteService()
        self.mock_quote_data = {
            'text': 'Test quote',
            'author': 'Test Author',
            'tags': ['test', 'sample'],
            'id': 12345,
            'author_id': 'Test+Author'
        }
        self.mock_file_content = """Quote one
\tAuthor One
%
Quote two contains python
\tAuthor Two
%
Quote three
\tAuthor Three
%"""
    
    @patch('services.quote_service.requests.get')
    def test_get_random_quote_success(self, mock_get):
        """Test successful quote fetch from API"""
        mock_response = Mock()
        mock_response.json.return_value = self.mock_quote_data
        mock_response.raise_for_status.return_value = None
        mock_get.return_value = mock_response
        
        result = self.service.get_random_quote()
        
        assert result == self.mock_quote_data
        mock_get.assert_called_once_with(
            'https://thequoteshub.com/api',
            timeout=10
        )
    
    @patch('services.quote_service.requests.get')
    def test_get_random_quote_request_failure(self, mock_get):
        """Test quote fetch with request failure"""
        mock_get.side_effect = Exception("Connection error")
        
        result = self.service.get_random_quote()
        
        assert result is None
    
    @patch('services.quote_service.requests.get')
    def test_get_file_quotes_success(self, mock_get):
        """Test successful file quote fetch"""
        mock_response = Mock()
        mock_response.text = self.mock_file_content
        mock_response.raise_for_status.return_value = None
        mock_get.return_value = mock_response
        
        result = self.service.get_file_quotes()
        
        assert len(result) == 3
        assert result[0]['text'] == 'Quote one'
        assert result[0]['author'] == 'Author One'
        assert result[1]['text'] == 'Quote two contains python'
    
    @patch('services.quote_service.requests.get')
    def test_get_file_quotes_caching(self, mock_get):
        """Test that file quotes are cached"""
        mock_response = Mock()
        mock_response.text = self.mock_file_content
        mock_response.raise_for_status.return_value = None
        mock_get.return_value = mock_response
        
        # First call
        result1 = self.service.get_file_quotes()
        # Second call
        result2 = self.service.get_file_quotes()
        
        # Should only call the API once due to caching
        assert mock_get.call_count == 1
        assert result1 == result2
    
    @patch('services.quote_service.requests.get')
    def test_get_random_file_quote_no_search(self, mock_get):
        """Test getting random quote from file without search"""
        mock_response = Mock()
        mock_response.text = self.mock_file_content
        mock_response.raise_for_status.return_value = None
        mock_get.return_value = mock_response
        
        result = self.service.get_random_file_quote()
        
        assert result is not None
        assert 'text' in result
        assert 'author' in result
    
    @patch('services.quote_service.requests.get')
    def test_get_random_file_quote_with_search(self, mock_get):
        """Test getting random quote from file with search term"""
        mock_response = Mock()
        mock_response.text = self.mock_file_content
        mock_response.raise_for_status.return_value = None
        mock_get.return_value = mock_response
        
        result = self.service.get_random_file_quote('python')
        
        assert result is not None
        assert 'python' in result['text'].lower()
    
    @patch('services.quote_service.requests.get')
    def test_get_random_file_quote_no_match(self, mock_get):
        """Test getting random quote with search term that doesn't match"""
        mock_response = Mock()
        mock_response.text = self.mock_file_content
        mock_response.raise_for_status.return_value = None
        mock_get.return_value = mock_response
        
        result = self.service.get_random_file_quote('nonexistent')
        
        assert result is None
    
    def test_format_quote_api_success(self):
        """Test formatting valid API quote data"""
        result = self.service.format_quote(self.mock_quote_data, source='api')
        
        assert result['success'] is True
        assert result['quote']['text'] == 'Test quote'
        assert result['quote']['author'] == 'Test Author'
        assert result['quote']['tags'] == ['test', 'sample']
        assert result['quote']['id'] == 12345
    
    def test_format_quote_file_success(self):
        """Test formatting valid file quote data"""
        file_quote = {'text': 'File quote', 'author': 'File Author'}
        result = self.service.format_quote(file_quote, source='file')
        
        assert result['success'] is True
        assert result['quote']['text'] == 'File quote'
        assert result['quote']['author'] == 'File Author'
        assert result['quote']['tags'] == []
        assert result['quote']['id'] is None
    
    def test_format_quote_none_data(self):
        """Test formatting with None data"""
        result = self.service.format_quote(None)
        
        assert result['success'] is False
        assert 'error' in result
    
    def test_format_quote_missing_fields(self):
        """Test formatting with missing fields"""
        incomplete_data = {'text': 'Only text'}
        result = self.service.format_quote(incomplete_data, source='api')
        
        assert result['success'] is True
        assert result['quote']['text'] == 'Only text'
        assert result['quote']['author'] == 'Unknown'
        assert result['quote']['tags'] == []
        assert result['quote']['id'] is None
