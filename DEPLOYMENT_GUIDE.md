# Vercel Deployment Guide - Complete Setup

Your app is ready for deployment! Follow these exact steps:

---

## ✅ STEP 1: Create GitHub Repository (Manual - 1 min)

1. Go to: https://github.com/new
2. Repository name: `matchstats-image-filter` (or any name)
3. Make it **Public** (Vercel needs to access it)
4. Click "Create Repository"
5. Copy the HTTPS URL (e.g., `https://github.com/yourusername/matchstats-image-filter.git`)

---

## ✅ STEP 2: Push Code to GitHub (Command Line)

Replace `YOUR_REPO_URL` with the URL from Step 1, then run in PowerShell:

```powershell
cd "F:\matchstats\WhatsApp Unknown 2026-08-02 at 1.52.23 PM"
git remote add origin YOUR_REPO_URL
git branch -M main
git push -u origin main
```

**Example:**
```powershell
git remote add origin https://github.com/yourusername/matchstats-image-filter.git
git branch -M main
git push -u origin main
```

It will ask for your GitHub credentials. Enter them.

---

## ✅ STEP 3: Deploy to Vercel (Command Line)

Once pushed to GitHub, run:

```powershell
cd "F:\matchstats\WhatsApp Unknown 2026-08-02 at 1.52.23 PM"
npx vercel --prod
```

**What will happen:**
1. Opens browser for Vercel authentication (if first time)
2. Asks for project name → Press Enter for default
3. Asks "Link to existing project?" → Type `N` (No) for new project
4. Asks for directory → Press Enter (default: .)
5. Asks to modify vercel.json → Type `N` (No)
6. Waits for deployment...
7. Shows you a live URL like: `https://matchstats-image-filter.vercel.app`

---

## 📋 Files Already Prepared:

✅ `app.py` - Flask server (ready for Vercel)
✅ `vercel.json` - Vercel configuration
✅ `.vercelignore` - Tells Vercel which files to ignore
✅ `extracted_data.json` - All 150 images analyzed & cached
✅ `requirements.txt` - Python dependencies
✅ `templates/` & `static/` - Web interface
✅ `.git/` - Git repository initialized & committed

---

## 🚀 After Deployment:

Once Vercel shows success:

1. **You get a live URL** → Share it with anyone!
2. **Click the URL** to test your app online
3. **Search works instantly** (uses cached data)
4. **Anyone can access it** from anywhere

---

## 🔄 Future Updates:

If you add more images later:

1. Run `python preprocess.py` locally to update `extracted_data.json`
2. Push to GitHub: 
   ```powershell
   git add extracted_data.json
   git commit -m "Update with new images"
   git push origin main
   ```
3. Vercel auto-deploys! (you'll see it redeploy automatically)

---

## ✨ Quick Checklist:

- [ ] Created GitHub repo at github.com
- [ ] Copied repo HTTPS URL
- [ ] Ran git push commands
- [ ] Ran `npx vercel --prod`
- [ ] Copied live URL
- [ ] Tested it online
- [ ] Shared with others!

---

## 🆘 Troubleshooting:

**"Permission denied" on git push?**
→ Make sure repo is Public in GitHub settings

**Vercel says "deployment failed"?**
→ Check that all files committed: `git status`
→ If untracked, run: `git add . && git commit -m "fix"`

**Images not showing?**
→ Make sure `extracted_data.json` is committed
→ Images are served from file system (included in deployment)

---

## Questions?

Run this to check setup status:
```powershell
cd "F:\matchstats\WhatsApp Unknown 2026-08-02 at 1.52.23 PM"
git status
git remote -v
```

---

**Ready? Let's go! 🚀**

Start with STEP 1 above!
