from flask import Flask, render_template, request, jsonify, send_from_directory
import os
import json
from image_processor import ImageProcessor

app = Flask(__name__)
IMAGES_DIR = os.path.dirname(os.path.abspath(__file__))

processor = ImageProcessor(IMAGES_DIR)

@app.before_request
def load_or_process_images():
    """Load cache if exists, otherwise process images"""
    if not processor.data:
        if not processor.load_cache():
            print("Cache not found. Processing all images...")
            processor.process_all_images()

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

        results = processor.filter_by_range(min_val, max_val)

        return jsonify({
            'success': True,
            'count': len(results),
            'min': min_val,
            'max': max_val,
            'images': results
        })
    except ValueError:
        return jsonify({'success': False, 'error': 'Invalid number format'}), 400

@app.route('/images/<filename>')
def serve_image(filename):
    """Serve image files"""
    return send_from_directory(IMAGES_DIR, filename)

@app.route('/api/stats')
def get_stats():
    """Get overall statistics"""
    if not processor.data:
        return jsonify({'total_images': 0, 'total_numbers': 0})

    all_numbers = []
    for numbers in processor.data.values():
        all_numbers.extend(numbers)

    return jsonify({
        'total_images': len(processor.data),
        'total_unique_numbers': len(set(all_numbers)),
        'min_number': min(all_numbers) if all_numbers else 0,
        'max_number': max(all_numbers) if all_numbers else 0
    })

if __name__ == '__main__':
    app.run(debug=True, port=5000, host='0.0.0.0')
