from flask import Flask, render_template, request, jsonify, redirect
import os
import json

app = Flask(__name__)
IMAGES_DIR = os.path.dirname(os.path.abspath(__file__))

# Cloudinary configuration
CLOUDINARY_URL_BASE = "https://res.cloudinary.com/Root/image/upload"

# Load cached data
cached_data = {}

def load_cache():
    """Load extracted data from cache"""
    global cached_data
    cache_path = os.path.join(IMAGES_DIR, 'extracted_data.json')
    if os.path.exists(cache_path):
        with open(cache_path, 'r') as f:
            cached_data = json.load(f)
    return cached_data

def filename_to_cloudinary_url(filename):
    """Convert filename to Cloudinary URL"""
    # Replace spaces with underscores for URL safety
    cloudinary_filename = filename.replace(' ', '_')
    return f"{CLOUDINARY_URL_BASE}/{cloudinary_filename}"

def filter_by_range(min_val, max_val):
    """Find images containing numbers in the given range"""
    results = []
    for filename, numbers in cached_data.items():
        matching_numbers = [n for n in numbers if min_val <= n <= max_val]
        if matching_numbers:
            cloudinary_url = filename_to_cloudinary_url(filename)
            results.append({
                'filename': filename,
                'url': cloudinary_url,
                'matching_numbers': sorted(matching_numbers),
                'all_numbers': numbers
            })
    return sorted(results, key=lambda x: x['filename'])

@app.before_request
def ensure_cache_loaded():
    """Load cache on first request"""
    if not cached_data:
        load_cache()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/filter', methods=['POST'])
def filter_images():
    """Filter images by number range"""
    try:
        data = request.json
        min_val = int(data.get('min', 0))
        max_val = int(data.get('max', 100))

        results = filter_by_range(min_val, max_val)

        return jsonify({
            'success': True,
            'count': len(results),
            'min': min_val,
            'max': max_val,
            'images': results
        })
    except ValueError:
        return jsonify({'success': False, 'error': 'Invalid number format'}), 400

@app.route('/images/<path:filename>')
def serve_image(filename):
    """Redirect to Cloudinary URL"""
    cloudinary_url = filename_to_cloudinary_url(filename)
    return redirect(cloudinary_url)

@app.route('/api/stats')
def get_stats():
    """Get overall statistics"""
    if not cached_data:
        return jsonify({'total_images': 0, 'total_numbers': 0})

    all_numbers = []
    for numbers in cached_data.values():
        all_numbers.extend(numbers)

    return jsonify({
        'total_images': len(cached_data),
        'total_unique_numbers': len(set(all_numbers)),
        'min_number': min(all_numbers) if all_numbers else 0,
        'max_number': max(all_numbers) if all_numbers else 0
    })

if __name__ == '__main__':
    app.run(debug=True, port=5000, host='0.0.0.0')
