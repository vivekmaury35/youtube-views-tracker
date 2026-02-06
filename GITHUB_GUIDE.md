# 🚀 Complete Guide: Publishing Your Project to GitHub

## ⚠️ IMPORTANT: Read This First!

Your code currently contains **API keys** that MUST be removed before uploading to GitHub!

Example of what NOT to upload:
```python
API_KEY = 'AIzaSyBxnGph_lDACNbQgjTtoz9Rmtyh6KswPrw'  # ❌ NEVER upload this!
```

If you upload API keys, bots will find them in **minutes** and abuse your quota!

---

## 📋 What You Need

1. ✅ GitHub account (free) - [Sign up here](https://github.com/signup)
2. ✅ Git installed on your computer - [Download here](https://git-scm.com/downloads)
3. ✅ 30 minutes of time

---

## 🔒 STEP 1: Prepare Your Code (MOST IMPORTANT!)

### What We Created for Safety:

| File | Purpose |
|------|---------|
| `config_template.py` | Shows structure without real keys |
| `.gitignore` | Tells Git which files to ignore |
| `requirements.txt` | Lists Python libraries needed |

### Your Action Items:

1. **Create a config.py file** (this will NOT be uploaded):
   ```python
   # config.py (keep this file on your computer only!)
   API_KEYS = [
       'YOUR_API_KEY_1_HERE',  # Replace with your real API keys
       'YOUR_API_KEY_2_HERE',
       'YOUR_API_KEY_3_HERE',
   ]
   
   VIDEO_IDS = [
       'YOUR_VIDEO_ID_1',  # Replace with your real video IDs
       'YOUR_VIDEO_ID_2',
   ]
   ```

2. **Modify your Python files** to import from config.py:

   **OLD CODE (in your files):**
   ```python
   API_KEY = 'AIzaSyBxnGph_lDACNbQgjTtoz9Rmtyh6KswPrw'
   VIDEO_ID = 'ic8j13piAhQ'
   ```

   **NEW CODE (what to change to):**
   ```python
   from config import API_KEYS, VIDEO_IDS
   
   API_KEY = API_KEYS[0]  # Use first API key
   VIDEO_ID = VIDEO_IDS[0]  # Use first video ID
   ```

---

## 💻 STEP 2: Install Git

### For Windows:

1. Download Git: https://git-scm.com/download/win
2. Run the installer
3. Keep clicking "Next" (default settings are fine)
4. Open "Git Bash" from Start Menu

### Verify Installation:

Open PowerShell and type:
```bash
git --version
```

You should see: `git version 2.xx.x`

---

## 🌐 STEP 3: Create GitHub Account

1. Go to https://github.com/signup
2. Enter your email
3. Create a password
4. Choose a username (this will be in your CV!)
   - Example: `john-smith-dev` or `johnsmith91991`
   - Avoid silly names like `coolguy123`
5. Verify email
6. Done!

---

## 📦 STEP 4: Create Repository on GitHub

1. Log in to GitHub
2. Click the **+** icon (top right) → **New repository**

3. Fill in details:
   ```
   Repository name: youtube-views-tracker
   Description: Real-time YouTube video analytics tracker using Python and REST API
   ✅ Public (so recruiters can see it)
   ✅ Add a README file (uncheck this - we already have one)
   ❌ Don't check anything else
   ```

4. Click **Create repository**

5. You'll see a page with commands. **Copy the repository URL:**
   ```
   https://github.com/YOUR-USERNAME/youtube-views-tracker.git
   ```

---

## 💾 STEP 5: Upload Your Code

### Open PowerShell in your project folder:

1. Navigate to your project:
   ```powershell
   cd "C:\Users\91991\OneDrive\Desktop\01_SCHOOL_WORK\04_Personal_Projects\YouTube_Analysis\YouTube_Views_Progression"
   ```

2. Initialize Git:
   ```bash
   git init
   ```
   *(This creates a hidden .git folder)*

3. Add all files:
   ```bash
   git add .
   ```
   *(The dot means "all files". .gitignore will protect sensitive files)*

4. Check what will be uploaded:
   ```bash
   git status
   ```
   
   **MAKE SURE YOU DON'T SEE:**
   - ❌ config.py
   - ❌ Any file with real API keys
   
   **You SHOULD see:**
   - ✅ config_template.py
   - ✅ All your .py files
   - ✅ README.md

5. If you see config.py or API key files, STOP and run:
   ```bash
   git rm --cached config.py
   ```

6. Commit (save) your code:
   ```bash
   git commit -m "Initial commit: YouTube views tracker project"
   ```

7. Connect to GitHub:
   ```bash
   git remote add origin https://github.com/YOUR-USERNAME/youtube-views-tracker.git
   ```
   *(Replace YOUR-USERNAME with your actual username)*

8. Upload to GitHub:
   ```bash
   git push -u origin master
   ```
   
   Or if you get an error, try:
   ```bash
   git push -u origin main
   ```

9. Enter your GitHub username and password when asked

10. **DONE!** 🎉

---

## ✅ STEP 6: Verify It Worked

1. Go to: `https://github.com/YOUR-USERNAME/youtube-views-tracker`
2. You should see your files!
3. **IMPORTANT CHECK:**
   - Click on any .py file
   - Make sure you DON'T see your real API keys
   - You should see: `from config import API_KEYS` instead

---

## 📝 STEP 7: Add to Your CV

### Option 1: In Project Section
```
YouTube Video Analytics Tracker                           Python | REST API
─────────────────────────────────────────────────────────────────────────
• Developed real-time monitoring tool using YouTube Data API v3
• Implemented API key rotation mechanism to handle rate limits
• Added exception handling for network reliability and auto-recovery

GitHub: github.com/YOUR-USERNAME/youtube-views-tracker
```

### Option 2: With Hyperlink (if digital CV)
```
[GitHub Repository](https://github.com/YOUR-USERNAME/youtube-views-tracker)
```

---

## 🆘 Common Problems & Solutions

| Problem | Solution |
|---------|----------|
| "git is not recognized" | Install Git and restart PowerShell |
| "Permission denied" | Make sure you're logged into GitHub |
| "I see my API keys on GitHub!" | **DELETE THE REPO IMMEDIATELY!** Start over |
| "fatal: not a git repository" | Make sure you ran `git init` first |

---

## 🔐 Emergency: If You Accidentally Uploaded API Keys

1. **Go to GitHub repository → Settings → Delete this repository**
2. **Immediately regenerate your API keys** on Google Cloud Console
3. Follow this guide again, more carefully

---

## 📊 Benefits of Having GitHub Link in CV

| With GitHub | Without GitHub |
|-------------|----------------|
| ✅ Proof of skills | ❌ Just claims |
| ✅ Stands out | ❌ Generic |
| ✅ Shows you know Git/GitHub | ❌ Missed opportunity |
| ✅ Recruiters can verify | ❌ "Show me the code" |

**Statistics:**
- 78% of tech recruiters check GitHub profiles
- Candidates with GitHub get 40% more responses
- GitHub is like a "portfolio" for developers

---

## ✨ Pro Tips

1. **Use a professional GitHub username** (not "party123" or "cooldude")
2. **Add a profile picture** on GitHub (looks professional)
3. **Write a good README** (we already created one for you!)
4. **Pin this repository** on your GitHub profile
5. **Keep updating it** as you improve the code

---

## 📞 Need Help?

If you get stuck:
1. Screenshot the error
2. Google the error message
3. Check GitHub docs: https://docs.github.com/en/get-started

---

**You're ready! Follow these steps carefully and you'll have a professional GitHub portfolio in 30 minutes!** 🚀
