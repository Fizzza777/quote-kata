"""
Flask API for Quote of the Day (QOTD)
"""
from flask import Flask, render_template, jsonify, request
from services.quote_service import QuoteService

app = Flask(__name__)
quote_service = QuoteService()


@app.route('/')
def home():
    """Home page with welcome message and two quote options"""
    return render_template('home.html')


@app.route('/quote')
def get_quote():
    """
    Get and display a random quote from API
    
    Returns:
        HTML page with quote data
    """
    quote_data = quote_service.get_random_quote()
    formatted_quote = quote_service.format_quote(quote_data, source='api')
    
    if formatted_quote['success']:
        return render_template(
            'quote.html',
            success=True,
            quote=formatted_quote['quote'],
            refresh_url='/quote'
        )
    else:
        return render_template(
            'quote.html',
            success=False,
            error=formatted_quote.get('error', 'Unable to fetch quote'),
            refresh_url='/quote'
        ), 503


@app.route('/quote/file')
def get_file_quote():
    """
    Get and display a random quote from text file
    Supports optional ?q=search_term parameter
    
    Returns:
        HTML page with quote data
    """
    search_term = request.args.get('q', '').strip()
    
    quote_data = quote_service.get_random_file_quote(search_term if search_term else None)
    formatted_quote = quote_service.format_quote(quote_data, source='file')
    
    refresh_url = '/quote/file'
    if search_term:
        refresh_url = f'/quote/file?q={search_term}'
    
    if formatted_quote['success']:
        return render_template(
            'quote.html',
            success=True,
            quote=formatted_quote['quote'],
            refresh_url=refresh_url
        )
    else:
        error_msg = formatted_quote.get('error', 'Unable to fetch quote')
        if search_term:
            error_msg = f'No quotes found containing "{search_term}"'
        
        return render_template(
            'quote.html',
            success=False,
            error=error_msg,
            refresh_url=refresh_url
        ), 404


@app.route('/api/quote')
def api_quote():
    """
    API endpoint for JSON response from API
    Kept for programmatic access
    """
    quote_data = quote_service.get_random_quote()
    formatted_quote = quote_service.format_quote(quote_data, source='api')
    
    status_code = 200 if formatted_quote['success'] else 503
    return jsonify(formatted_quote), status_code


@app.route('/api/quote/file')
def api_file_quote():
    """
    API endpoint for JSON response from file
    Supports optional ?q=search_term parameter
    """
    search_term = request.args.get('q', '').strip()
    quote_data = quote_service.get_random_file_quote(search_term if search_term else None)
    formatted_quote = quote_service.format_quote(quote_data, source='file')
    
    status_code = 200 if formatted_quote['success'] else 404
    return jsonify(formatted_quote), status_code


@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors"""
    return render_template(
        'quote.html',
        success=False,
        error='Page not found',
        refresh_url='/'
    ), 404


@app.errorhandler(500)
def internal_error(error):
    """Handle 500 errors"""
    return render_template(
        'quote.html',
        success=False,
        error='Internal server error',
        refresh_url='/'
    ), 500


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5001)
