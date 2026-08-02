import easyocr
import cv2
import numpy as np
import os
import json
import re
from PIL import Image

class ImageProcessor:
    def __init__(self, image_dir, cache_file='extracted_data.json'):
        self.image_dir = image_dir
        self.cache_file = cache_file
        self.reader = easyocr.Reader(['en'], gpu=False)
        self.data = {}

    def detect_boxes(self, image_path):
        """Detect colored boxes/badges in image and extract numbers from them"""
        try:
            img = cv2.imread(image_path)
            if img is None:
                return []

            hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)

            # Define color ranges for boxes (common colors: red, blue, orange, etc)
            # Lower bound and upper bound for HSV
            color_ranges = [
                ((0, 50, 50), (10, 255, 255)),      # Red lower
                ((170, 50, 50), (180, 255, 255)),   # Red upper
                ((100, 50, 50), (130, 255, 255)),   # Blue
                ((10, 50, 50), (25, 255, 255)),     # Orange/Yellow
                ((80, 50, 50), (100, 255, 255)),    # Green
            ]

            all_numbers = []

            for lower, upper in color_ranges:
                lower = np.array(lower)
                upper = np.array(upper)
                mask = cv2.inRange(hsv, lower, upper)

                # Find contours (boxes)
                contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

                for contour in contours:
                    x, y, w, h = cv2.boundingRect(contour)

                    # Filter for box-like shapes (min size, aspect ratio ~1:1)
                    if w > 20 and h > 20 and 0.5 < w/h < 2:
                        # Extract region of interest (ROI)
                        roi = img[max(0, y-5):min(img.shape[0], y+h+5),
                                   max(0, x-5):min(img.shape[1], x+w+5)]

                        if roi.size > 0:
                            # OCR on just the box
                            result = self.reader.readtext(roi)
                            box_text = ' '.join([text[1] for text in result])

                            # Extract numbers from box
                            numbers = re.findall(r'\d+', box_text)
                            all_numbers.extend([int(n) for n in numbers])

            return sorted(list(set(all_numbers)))

        except Exception as e:
            print(f"Error processing {image_path}: {e}")
            return []

    def process_image(self, image_path):
        """Process a single image - extract numbers ONLY from boxes"""
        return self.detect_boxes(image_path)

    def process_all_images(self):
        """Process all images in directory"""
        image_extensions = {'.jpg', '.jpeg', '.png', '.bmp', '.gif'}
        files = [f for f in os.listdir(self.image_dir)
                if os.path.splitext(f.lower())[1] in image_extensions]

        print(f"Found {len(files)} images to process...")
        print("Detecting and extracting numbers from boxes only...\n")

        for idx, filename in enumerate(files, 1):
            image_path = os.path.join(self.image_dir, filename)
            print(f"[{idx}/{len(files)}] Processing: {filename}")

            numbers = self.process_image(image_path)
            if numbers:
                print(f"  └─ Found numbers: {numbers}")
            self.data[filename] = numbers

        self.save_cache()
        print(f"\n✓ Processing complete! Saved {len(self.data)} images to cache.")

    def save_cache(self):
        """Save extracted data to JSON cache"""
        cache_path = os.path.join(self.image_dir, self.cache_file)
        with open(cache_path, 'w') as f:
            json.dump(self.data, f, indent=2)

    def load_cache(self):
        """Load extracted data from cache"""
        cache_path = os.path.join(self.image_dir, self.cache_file)
        if os.path.exists(cache_path):
            with open(cache_path, 'r') as f:
                self.data = json.load(f)
            return True
        return False

    def filter_by_range(self, min_val, max_val):
        """Find images containing numbers in the given range"""
        results = []
        for filename, numbers in self.data.items():
            matching_numbers = [n for n in numbers if min_val <= n <= max_val]
            if matching_numbers:
                results.append({
                    'filename': filename,
                    'matching_numbers': sorted(matching_numbers),
                    'all_numbers': numbers
                })
        return sorted(results, key=lambda x: x['filename'])
