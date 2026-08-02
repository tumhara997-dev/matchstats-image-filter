#!/usr/bin/env python
"""
Pre-process images to extract numbers and save to cache.
Run this once to create extracted_data.json, then the web app will be fast.
"""
from image_processor import ImageProcessor
import os
import sys

def main():
    current_dir = os.path.dirname(os.path.abspath(__file__))
    processor = ImageProcessor(current_dir)

    print("=" * 60)
    print("Image Preprocessing - Extract Numbers from All Images")
    print("=" * 60)
    print(f"\nSearching for images in: {current_dir}")
    print("\nThis may take 30-60 minutes for 150+ images...")
    print("Your computer will use the CPU to read text from images.\n")

    processor.process_all_images()

    print("\n" + "=" * 60)
    print("✓ Processing complete!")
    print("=" * 60)
    print(f"Cache saved to: extracted_data.json")
    print(f"Total images processed: {len(processor.data)}")

    if processor.data:
        all_numbers = []
        for numbers in processor.data.values():
            all_numbers.extend(numbers)
        print(f"Unique numbers found: {len(set(all_numbers))}")
        print(f"Number range: {min(all_numbers)} to {max(all_numbers)}")

    print("\nYou can now run: python app.py")

if __name__ == '__main__':
    main()
