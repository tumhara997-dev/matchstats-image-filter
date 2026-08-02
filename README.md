# 🎯 Image Odds Filter - Cricket Match Statistics Search

A web application that analyzes cricket match statistics images and filters them by number ranges. Enter a range like "70 to 80" and instantly see all images containing numbers in that range.

## 📋 Features

- **Automatic OCR Analysis** - Extracts all numbers from images using AI
- **Fast Filtering** - Search by number range instantly
- **Beautiful Web Interface** - Responsive design works on desktop and mobile
- **Image Preview** - Click images to view full-size with extracted data

## 🚀 Quick Start

### Step 1: Pre-process Images (One-time, takes 30-60 minutes)

Run the preprocessing script to extract numbers from all your images:

```bash
python preprocess.py
```

This will:
- Analyze all JPEG/PNG images in the current folder
- Extract all numbers using AI (OCR)
- Save results to `extracted_data.json` (for instant lookups)
- Show you statistics about the numbers found

**Note**: First run downloads AI models (~200MB). Subsequent runs are much faster.

### Step 2: Start the Web Server

Once preprocessing is done:

```bash
python app.py
```

Then open your browser to: **http://localhost:5000**

## 💻 How to Use the Website

1. **Enter a number range** - Type minimum and maximum values (e.g., 70 and 80)
2. **Click Search** - See all images containing numbers in that range
3. **Click an image** - View full-size and see all numbers in it
4. **Try different ranges** - Search as many times as you want (very fast!)

## 📁 What's What

- `app.py` - The web server (run this after preprocessing)
- `preprocess.py` - Extracts numbers from images (run this first)
- `image_processor.py` - Core image analysis using AI
- `extracted_data.json` - Cache of extracted numbers (auto-generated)
- `templates/index.html` - Website interface
- `static/style.css` - Website styling
- `static/script.js` - Website functionality

## 🔧 Requirements

All Python packages are in `requirements.txt`:
- Flask (web server)
- EasyOCR (AI text recognition)
- Pillow (image processing)
- NumPy & OpenCV (supporting libraries)

Already installed? Skip `pip install -r requirements.txt`

## 📊 Example Workflow

```bash
# First time only - extract numbers from all images
python preprocess.py
# Wait 30-60 minutes...
# ✓ Processing complete!

# Now start the server
python app.py
# Open browser to http://localhost:5000

# Search for images with odds between 70-80
# (Results load instantly because numbers are cached)
```

## ⏱️ Timing

- **Preprocessing**: 30-60 minutes (first time only)
- **Web searches**: Instant (<1 second)
- **Restarting app**: <10 seconds

## 🌐 Deploying to the Internet

Once it works locally, you can deploy to:
- **Heroku** - Free tier available
- **Render** - Easy deployment
- **AWS/Google Cloud** - Scalable option
- **Your own server**

Just provide the `extracted_data.json` cache file and the `app.py` + `templates/` + `static/` folders.

## ❓ FAQ

**Q: Why does preprocessing take so long?**
A: It's analyzing 150+ images using AI (OCR). This is CPU-intensive but only happens once.

**Q: Can I stop preprocessing and resume later?**
A: Yes, restart the script. It will process images it hasn't seen yet.

**Q: What if I add new images?**
A: Run `python preprocess.py` again to update the cache.

**Q: Can multiple people use this at once?**
A: Yes! Deploy to a server and share the URL. Lookups are very fast.

**Q: My browser shows "Processing"?**
A: The app is waiting for preprocessing to complete. Check terminal for progress.

---

Built for cricket match statistics analysis. Works with any images containing numbers!
