# GitHub Setup Guide

Complete step-by-step instructions for creating and publishing the Keep-Alive Windows repository on GitHub.

## 📋 Prerequisites

Before starting, you'll need:

1. **GitHub Account** - Sign up at https://github.com (free)
2. **Git Installed** - Download from https://git-scm.com/
3. **All repository files** - You should have the entire `keep-alive-windows` folder

## 🚀 Step 1: Create a New Repository on GitHub

### 1.1 Go to GitHub
- Visit https://github.com
- Log in to your account

### 1.2 Create New Repository
- Click **+** icon (top right) → **New repository**
- Or go to https://github.com/new

### 1.3 Configure Repository Settings

Fill in the following information:

```
Repository name:        keep-alive-windows
Description:           A lightweight Windows utility to prevent system sleep
                       and keep Microsoft Teams showing "Active"

Visibility:            Public ✓ (so others can access it)
Initialize repository: No (we'll push our files)
```

**Additional Settings:**
- **License:** MIT (select from dropdown) ✓
- **Add .gitignore:** Python (we'll override with ours)
- **Add README:** No (we have our own)

### 1.4 Create Repository
Click **"Create repository"** button

---

## 💻 Step 2: Set Up Git Locally

### 2.1 Open Command Prompt or PowerShell

```bash
# Navigate to your keep-alive-windows folder
cd C:\path\to\keep-alive-windows
```

### 2.2 Initialize Git Repository

```bash
# Initialize git
git init

# Configure your user info
git config user.name "Your Name"
git config user.email "your.email@example.com"

# Or configure globally (for all repositories)
git config --global user.name "Your Name"
git config --global user.email "your.email@example.com"
```

### 2.3 Add Remote Repository

Replace `yourusername` with your actual GitHub username:

```bash
git remote add origin https://github.com/yourusername/keep-alive-windows.git
```

Verify it worked:
```bash
git remote -v
```

You should see:
```
origin  https://github.com/yourusername/keep-alive-windows.git (fetch)
origin  https://github.com/yourusername/keep-alive-windows.git (push)
```

---

## 📤 Step 3: Prepare Files for Upload

### 3.1 Rename README for GitHub

The main README for GitHub should be named `README.md`:

```bash
# Rename the GitHub README to main README
ren README_GITHUB.md README.md
```

### 3.2 Verify All Files Are Present

You should have these files:

```
keep-alive-windows/
├── README.md                 ✓ (renamed from README_GITHUB.md)
├── 00_START_HERE.txt        ✓
├── GETTING_STARTED.md       ✓
├── QUICK_START.md           ✓
├── ADVANCED_SETUP.md        ✓
├── REPO_ANALYSIS.md         ✓
├── INDEX.md                 ✓
├── CONTRIBUTING.md          ✓
├── CHANGELOG.md             ✓
├── LICENSE                  ✓
├── keepalive.py             ✓
├── start.bat                ✓
├── build_exe.bat            ✓
├── install.bat              ✓
├── uninstall.bat            ✓
├── examples.bat             ✓
├── install_dependencies.bat ✓
├── requirements.txt         ✓
├── logo.svg                 ✓
├── .gitignore               ✓
└── GITHUB_SETUP_GUIDE.md    ✓ (this file)
```

### 3.3 Delete Temporary Files

Remove any files you don't want to upload:

```bash
# Examples (remove if present)
del debug.log
del *.tmp
rmdir backup /s /q
```

---

## 🔄 Step 4: Commit and Push Files

### 4.1 Add All Files to Git

```bash
# Add all files
git add .

# Verify files are staged
git status
```

You should see all files listed in green (staged for commit).

### 4.2 Create Initial Commit

```bash
git commit -m "Initial commit: Keep-Alive Windows v1.0.0

- Portable Windows utility to prevent system sleep
- Optional activity simulation for Teams/Slack
- Interactive and command-line interfaces
- Comprehensive documentation
- One-click .EXE builder"
```

### 4.3 Push to GitHub

```bash
# Push to remote repository (use main as default branch)
git branch -M main
git push -u origin main
```

**First time users:** You may be prompted to authenticate with GitHub
- Modern Git uses OAuth or personal access tokens
- Follow GitHub's prompts to authenticate

---

## ✅ Step 5: Verify Upload

### 5.1 Check GitHub Repository

1. Go to https://github.com/yourusername/keep-alive-windows
2. Verify all files are there:
   - README.md shows on home page
   - All files in file list
   - Commit history visible

### 5.2 Verify README Display

- The README.md should display beautifully on the repository page
- Check that logo.svg displays correctly
- Verify formatting and links work

### 5.3 Check File Raw Content

- Click on any file (e.g., keepalive.py)
- Click "Raw" to verify content is correct

---

## 🏷️ Step 6: Add Release Tags

### 6.1 Create Version Tag

```bash
# Create a tag for the release
git tag -a v1.0.0 -m "Release v1.0.0 - Initial release

Features:
- Windows sleep prevention
- Activity simulation
- Interactive and CLI modes
- Comprehensive documentation"

# Push the tag to GitHub
git push origin v1.0.0
```

### 6.2 Create GitHub Release

1. Go to your repository
2. Click **Releases** (right side)
3. Click **"Create a new release"**
4. **Tag version:** v1.0.0
5. **Release title:** Keep-Alive Windows v1.0.0
6. **Description:**

```markdown
## 🎉 Initial Release - Keep-Alive Windows v1.0.0

A lightweight, portable Windows utility to prevent system sleep
and keep Microsoft Teams/Slack showing "Active".

### Features
✨ Windows sleep prevention using native APIs
✨ Optional activity simulation (mouse/keyboard)
✨ Interactive menu and command-line interfaces
✨ Portable - no installation needed
✨ Two versions: Python and standalone .EXE
✨ Comprehensive documentation (7 guides)

### Installation
- **Easiest:** Download ZIP, extract, run start.bat
- **Standalone:** Use pre-built .EXE (no Python needed)
- **Build from source:** Python 3.7+

### Documentation
- 📖 [00_START_HERE.txt](https://github.com/yourusername/keep-alive-windows/blob/main/00_START_HERE.txt) - Quick overview
- 📖 [GETTING_STARTED.md](https://github.com/yourusername/keep-alive-windows/blob/main/GETTING_STARTED.md) - Beginner guide
- 📖 [README.md](https://github.com/yourusername/keep-alive-windows/blob/main/README.md) - Complete reference

### Original Project Credit
This is a Windows port of [keep-alive](https://github.com/stigoleg/keep-alive) by Stig Ole Grønn
- Original: Go implementation
- This: Python port with Windows optimizations
- Both: MIT Licensed

### License
MIT License - Free for personal and commercial use

### Files Included
- `keepalive.py` - Main application (600 lines)
- `start.bat` - Quick launcher
- `build_exe.bat` - Build standalone .EXE
- `install.bat` / `uninstall.bat` - Installation helpers
- Comprehensive documentation (7 guides)
- Logo and assets
```

7. **Assets:** Attach .EXE if built (optional)
8. **Pre-release:** Unchecked
9. Click **"Publish release"**

---

## 📝 Step 7: Add Repository Topics

1. Go to your repository main page
2. Click **About** (⚙️) on the right sidebar
3. Click **Edit**
4. Add these topics:

```
windows
utility
sleep-prevention
teams
slack
automation
automation-tools
python
portable
```

5. Save

---

## 🔗 Step 8: Add Repository Description

1. Click **About** (⚙️) on the right sidebar
2. Edit description:

```
A lightweight Windows utility to prevent system sleep and keep Teams/Slack showing Active. Portable, no installation needed.
```

3. Add website (optional): https://github.com/yourusername/keep-alive-windows
4. Save

---

## 📊 Step 9: Enable GitHub Features

### 9.1 Enable Issues
1. Go to Settings
2. Under **Features**, check **Issues** ✓

### 9.2 Enable Discussions (Optional)
1. Go to Settings
2. Under **Features**, check **Discussions** ✓
3. This enables community discussions

### 9.3 Enable Releases
1. Should be automatic
2. Verify in **Releases** tab

---

## 🎨 Step 10: Customize Repository Appearance

### 10.1 Add Repository Image

1. Edit README.md
2. The logo.svg should already display
3. Ensure it shows at the top

### 10.2 Add Badges

The README.md already includes badges for:
- Release version
- License
- Python version
- Windows compatibility
- Status

---

## 🔐 Step 11: Security Settings (Optional)

### 11.1 Require Reviews (If Collaborators)
1. Go to Settings → Branches
2. Set branch protection rules if needed

### 11.2 Enable Dependabot (Optional)
1. Go to Settings → Security & analysis
2. Enable Dependabot alerts

---

## 📢 Step 12: Promote Your Repository

Share your new repository!

### Social Media
```
Just released Keep-Alive Windows v1.0.0 on GitHub! 🎉

A lightweight utility to keep Windows awake and Teams showing "Active".
✨ Portable | ✨ No installation | ✨ Open source | ✨ MIT licensed

🔗 github.com/yourusername/keep-alive-windows

Based on @stigoleg's keep-alive project 👏

#GitHub #Windows #OpenSource #Teams
```

### Communities
- Reddit: r/Windows, r/opensource, r/github
- Product Hunt (optional)
- Hacker News (optional)

### Documentation
Update these links in your shared materials:
```
GitHub: https://github.com/yourusername/keep-alive-windows
Issues: https://github.com/yourusername/keep-alive-windows/issues
Releases: https://github.com/yourusername/keep-alive-windows/releases
```

---

## 🔄 Step 13: Future Updates

### Making Changes

When you make changes locally:

```bash
# Make edits to files
# ...

# Stage changes
git add .

# Commit
git commit -m "Description of changes"

# Push to GitHub
git push origin main
```

### Creating New Releases

When ready to release a new version:

```bash
# Update version in files if needed

# Commit changes
git add .
git commit -m "Release v1.1.0 - New features"

# Create tag
git tag -a v1.1.0 -m "Release v1.1.0"

# Push changes and tag
git push origin main
git push origin v1.1.0

# Then create release on GitHub (go to Releases page)
```

---

## 🆘 Troubleshooting

### "Repository not found"
```bash
# Check remote URL
git remote -v

# If wrong, update it
git remote set-url origin https://github.com/yourusername/keep-alive-windows.git
```

### "Authentication failed"
```bash
# GitHub now requires token authentication
# You'll be prompted to create a personal access token
# Or set up SSH keys (see GitHub docs)
```

### "Everything is up-to-date"
```bash
# Check if changes were committed
git status

# If nothing to commit, ensure you made edits
```

### ".gitignore not working"
```bash
# Remove cached files
git rm -r --cached .

# Re-add files
git add .

# Commit
git commit -m "Respect .gitignore"
```

---

## ✨ Quick Reference Commands

```bash
# Initial setup
git init
git remote add origin https://github.com/yourusername/keep-alive-windows.git
git add .
git commit -m "Initial commit"
git branch -M main
git push -u origin main

# Later updates
git add .
git commit -m "Your message"
git push origin main

# Create release
git tag -a v1.0.0 -m "Release message"
git push origin v1.0.0
```

---

## 📚 Useful Resources

- [GitHub Quickstart](https://docs.github.com/en/get-started)
- [Git Handbook](https://guides.github.com/introduction/git-handbook/)
- [GitHub Markdown Cheatsheet](https://github.com/adam-p/markdown-here/wiki/Markdown-Cheatsheet)
- [Choose a License](https://choosealicense.com/)

---

## 🎉 Congratulations!

You've successfully created and published Keep-Alive Windows on GitHub!

Your repository is now:
- ✅ Public and accessible to everyone
- ✅ Properly documented with professional README
- ✅ Tagged with version and release
- ✅ Ready for collaboration
- ✅ Discoverable via GitHub search

### Next Steps

1. **Monitor Issues** - Users may find bugs or suggest features
2. **Respond to PRs** - Accept quality contributions
3. **Update Documentation** - Keep guides current
4. **Release Updates** - Create new releases as you improve the tool
5. **Promote** - Share with your network and communities

---

**Good luck with Keep-Alive Windows! 🚀**

For help, visit: https://docs.github.com/
