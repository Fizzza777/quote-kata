# Quote of the Day API

A Flask-based web application that serves random quotes from two sources: [TheQuotesHub API](https://thequoteshub.com/api/) and a curated text file collection.

Url: https://codingdojo.org/kata/QotdCgi/


## Demo

![App Demo](demo.mov)

_Screen recording showing the full application workflow: home page, API quotes, file-based quotes, and search functionality._

## Features

- ✨ Clean, modular Flask application with UI
- 🎲 Dual quote sources: External API and local file collection
- 🔍 Search functionality for file-based quotes with `?q=search_term` parameter
- 🧪 Comprehensive unit tests with pytest and mocking
- 🏗️ Service layer architecture for separation of concerns
- 📝 Well-documented code with docstrings and type hints
- 🛡️ Error handling and graceful degradation
- 🎨 Responsive, gradient-themed UI with smooth animations
- 💾 Smart caching for file-based quotes

## UI Routes

- `GET /` - Home page with two quote options
- `GET /quote` - Display a random quote from TheQuotesHub API
- `GET /quote/file` - Display a random quote from text file
- `GET /quote/file?q=search` - Display a random quote containing "search"

## API Endpoints (JSON)

- `GET /api/quote` - Fetch a random quote from API (JSON)
- `GET /api/quote/file` - Fetch a random quote from file (JSON)
- `GET /api/quote/file?q=search` - Fetch filtered quote (JSON)

## Setup

### Prerequisites

- Python 3.8+

### Installation

1. Navigate to the repository

```bash
cd /Users/snavas/Sites/hackathon-2025/quote-kata
```

2. Create a virtual environment

```bash
python3 -m venv venv
source venv/bin/activate  # On Mac/Linux
```

3. Install dependencies

```bash
pip install -r requirements.txt
```

## Running the Application

### Development Server

```bash
python app.py
```

The application will be available at `http://localhost:5001`

### Example Usage

**Web Interface:**

- Visit `http://localhost:5001/` to see the home page
- Click "Get API Quote" for a random quote from TheQuotesHub
- Click "Get File Quote" to get a quote from the curated collection
- Use the search box to filter quotes by keyword

**API Requests:**

```bash
# Get random quote from API
curl http://localhost:5001/api/quote

# Get random quote from file
curl http://localhost:5001/api/quote/file

# Get quote containing "love"
curl http://localhost:5001/api/quote/file?q=love
```

**Response Example:**

```json
{
  "success": true,
  "quote": {
    "text": "The only way to do great work is to love what you do.",
    "author": "Steve Jobs",
    "tags": ["inspiration", "work"],
    "id": 12345
  }
}
```

## Testing

Run the test suite:

```bash
pytest
```

Run with verbose output:

```bash
pytest -v
```

Run with coverage:

```bash
pytest --cov=services tests/
```

## Project Structure

```
quote-kata/
├── app.py                      # Main Flask application
├── requirements.txt            # Python dependencies
├── services/
│   └── quote_service.py       # Quote fetching and parsing logic
├── templates/
│   ├── base.html              # Base template with styling
│   ├── home.html              # Home page template
│   └── quote.html             # Quote display template
├── tests/
│   └── test_quote_service.py  # Comprehensive unit tests
└── README.md                  # This file
```

## Design Decisions

### Architecture

- **Service Layer Pattern**: Separated business logic from Flask routes for better testability
- **Template Inheritance**: Used Jinja2 templates with base layout for consistent styling
- **Dual Data Sources**: Support for both external API and file-based quotes

### Technical Highlights

- **Smart Caching**: File quotes are cached after first load to reduce I/O
- **Flexible Searching**: Case-insensitive search across quote text
- **Error Handling**: Graceful degradation when external services are unavailable
- **Type Hints**: Python type hints throughout for better code clarity
- **Comprehensive Testing**: Unit tests with mocking to avoid external dependencies

### UI/UX

- **Gradient Design**: Modern purple gradient theme with smooth animations
- **Responsive Layout**: Card-based design that works on all screen sizes
- **Interactive Elements**: Smooth hover effects and form interactions
- **Clear Navigation**: Easy access to both quote sources and home page
