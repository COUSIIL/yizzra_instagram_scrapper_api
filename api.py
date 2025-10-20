from flask import Flask, request, jsonify
from flask_cors import CORS
import subprocess
import json
import pandas as pd

# Import your existing modules
from scraper import scrape_instagram_reels
from data_processor import process_reel_data, calculate_engagement_statistics

# Initialize Flask app
app = Flask(__name__)
CORS(app)  # Enable CORS for all routes

@app.route('/', methods=['GET'])
def index():
    """
    Root endpoint to check if the API is running.
    """
    return jsonify({'status': 'ok', 'message': 'OKComputer_Instagram Reels Scraper API is running!'})

# We will add other endpoints in the next steps.

@app.route('/api/scrap', methods=['GET'])
def scrap_reels():
    """
    Scrapes Instagram Reels based on a hashtag.
    Query parameters:
        - tag: The hashtag to search for (required).
        - limit: The maximum number of reels to scrape (optional, default=50).
    """
    # Get 'tag' from query parameters
    tag = request.args.get('tag')
    if not tag:
        return jsonify({'status': 'error', 'message': 'Missing required parameter: tag'}), 400

    # Get 'limit' from query parameters, with a default value and type conversion
    try:
        limit = int(request.args.get('limit', 50))
    except ValueError:
        return jsonify({'status': 'error', 'message': 'Invalid limit parameter: must be an integer'}), 400

    try:
        # Call the scraper function
        results = scrape_instagram_reels(keyword=tag, limit=limit)

        if not results:
            return jsonify({'status': 'ok', 'message': f'No reels found for tag: {tag}', 'data': []})

        # Convert datetime objects to ISO format strings for JSON compatibility
        from datetime import datetime
        for reel in results:
            if 'upload_date' in reel and isinstance(reel['upload_date'], datetime):
                reel['upload_date'] = reel['upload_date'].isoformat()

        return jsonify({'status': 'ok', 'count': len(results), 'data': results})

    except Exception as e:
        # Log the exception for debugging
        print(f"Error during scraping for tag '{tag}': {e}")
        return jsonify({'status': 'error', 'message': f'An unexpected error occurred: {str(e)}'}), 500

@app.route('/api/process', methods=['POST'])
def process_data():
    """
    Processes a list of reel data.
    Accepts a JSON payload with a 'reels' key.
    """
    # Check if the request contains JSON data
    if not request.is_json:
        return jsonify({'status': 'error', 'message': 'Invalid request: Content-Type must be application/json'}), 415

    # Get data from POST request
    data = request.get_json()
    if not data or 'reels' not in data:
        return jsonify({'status': 'error', 'message': 'Missing "reels" key in JSON payload'}), 400

    reels = data['reels']
    if not isinstance(reels, list):
        return jsonify({'status': 'error', 'message': '"reels" must be a list of reel objects'}), 400

    try:
        # Process the data using the data_processor module
        df = process_reel_data(reels)

        if df.empty:
            return jsonify({'status': 'ok', 'message': 'No data to process', 'statistics': {}, 'processed_data': []})

        # Calculate statistics
        stats = calculate_engagement_statistics(df)

        # Custom JSON encoder to handle special data types
        def custom_json_encoder(obj):
            from datetime import datetime, date
            from numpy import int64, float64
            if isinstance(obj, (datetime, date)):
                return obj.isoformat()
            if isinstance(obj, int64):
                return int(obj)
            if isinstance(obj, float64):
                return float(obj)
            if isinstance(obj, pd.Timestamp):
                return obj.isoformat()
            raise TypeError(f"Type {type(obj)} not serializable")

        # Convert DataFrame and stats to JSON-compatible format
        processed_data = df.to_dict(orient='records')

        # Manually serialize the data to handle complex types
        stats_json_str = json.dumps(stats, default=custom_json_encoder)
        stats_serializable = json.loads(stats_json_str)

        processed_data_json_str = json.dumps(processed_data, default=custom_json_encoder)
        processed_data_serializable = json.loads(processed_data_json_str)

        return jsonify({
            'status': 'ok',
            'statistics': stats_serializable,
            'processed_data': processed_data_serializable
        })

    except Exception as e:
        # Log the exception for debugging
        print(f"Error during data processing: {e}")
        return jsonify({'status': 'error', 'message': f'An unexpected error occurred: {str(e)}'}), 500

if __name__ == '__main__':
    # Running in debug mode is not recommended for production
    # On a shared server, you would typically use the server's WSGI capabilities.
    app.run(debug=True, port=5000)
