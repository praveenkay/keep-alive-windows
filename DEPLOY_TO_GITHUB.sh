#!/bin/bash

#####################################################################
# Keep-Alive Windows - GitHub Deployment Script
# This script will help you push the repository to GitHub
#####################################################################

set -e

echo ""
echo "╔════════════════════════════════════════════════════════════╗"
echo "║   Keep-Alive Windows - GitHub Deployment                  ║"
echo "║   This script will push to your GitHub repository          ║"
echo "╚════════════════════════════════════════════════════════════╝"
echo ""

# Step 1: Get GitHub username
echo "STEP 1: GitHub Account Information"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
read -p "Enter your GitHub username: " GITHUB_USERNAME

if [ -z "$GITHUB_USERNAME" ]; then
    echo "❌ GitHub username is required!"
    exit 1
fi

REPO_URL="https://github.com/$GITHUB_USERNAME/keep-alive-windows.git"

echo "✓ GitHub username: $GITHUB_USERNAME"
echo "✓ Repository URL: $REPO_URL"
echo ""

# Step 2: Configure local git
echo "STEP 2: Configure Git"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
read -p "Enter your name for git commits: " GIT_NAME
read -p "Enter your email for git commits: " GIT_EMAIL

if [ -z "$GIT_NAME" ] || [ -z "$GIT_EMAIL" ]; then
    echo "❌ Name and email are required!"
    exit 1
fi

git config user.name "$GIT_NAME"
git config user.email "$GIT_EMAIL"

echo "✓ Git configured with:"
echo "  Name: $GIT_NAME"
echo "  Email: $GIT_EMAIL"
echo ""

# Step 3: Add remote
echo "STEP 3: Add GitHub Remote"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"

# Check if remote already exists
if git remote get-url origin &>/dev/null; then
    echo "⚠️  Remote origin already exists"
    read -p "Update it to $REPO_URL? (y/n) " -n 1 -r
    echo
    if [[ $REPLY =~ ^[Yy]$ ]]; then
        git remote set-url origin "$REPO_URL"
        echo "✓ Remote updated"
    fi
else
    git remote add origin "$REPO_URL"
    echo "✓ Remote added: $REPO_URL"
fi
echo ""

# Step 4: Prepare branch
echo "STEP 4: Prepare Main Branch"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"

if git rev-parse --verify main &>/dev/null; then
    echo "✓ Main branch already exists"
elif git rev-parse --verify master &>/dev/null; then
    echo "Renaming master to main..."
    git branch -M main
    echo "✓ Branch renamed to main"
else
    echo "✓ No branch changes needed"
fi
echo ""

# Step 5: Summary before push
echo "STEP 5: Ready to Push!"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""
echo "Summary:"
echo "  • Repository: $REPO_URL"
echo "  • Branch: main"
echo "  • Commits: $(git rev-list --count HEAD)"
echo "  • Files: $(git ls-files | wc -l)"
echo ""
echo "⚠️  IMPORTANT!"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "Before pushing, you MUST:"
echo ""
echo "1. Create the GitHub repository at:"
echo "   https://github.com/new"
echo ""
echo "2. Name it: 'keep-alive-windows'"
echo "3. Make it: PUBLIC"
echo "4. DO NOT initialize with README (we have our own)"
echo "5. DO NOT add .gitignore or license (we have them)"
echo ""
echo "Then come back and run this command:"
echo "  git push -u origin main"
echo ""
read -p "Have you created the GitHub repository? (y/n) " -n 1 -r
echo
if [[ ! $REPLY =~ ^[Yy]$ ]]; then
    echo "Please create the repository first at https://github.com/new"
    exit 1
fi
echo ""

# Step 6: Push to GitHub
echo "STEP 6: Pushing to GitHub"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "Pushing to $REPO_URL..."
echo ""

if git push -u origin main; then
    echo ""
    echo "✅ Successfully pushed to GitHub!"
    echo ""
else
    echo ""
    echo "❌ Push failed!"
    echo ""
    echo "This might be due to:"
    echo "  1. Network issues"
    echo "  2. Authentication failure"
    echo "  3. Repository doesn't exist at: $REPO_URL"
    echo ""
    echo "Try creating the repository manually at https://github.com/new"
    echo "Then run: git push -u origin main"
    exit 1
fi

# Step 7: Create release tag
echo "STEP 7: Creating Release Tag"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"

if git tag -a v1.0.0 -m "Release v1.0.0 - Keep-Alive Windows

Features:
- Portable Windows utility to prevent system sleep
- Optional activity simulation for Teams/Slack
- Clean, well-documented code
- Comprehensive documentation
- Professional branding
- MIT License" 2>/dev/null || git tag -d v1.0.0 2>/dev/null; then
    git push origin v1.0.0
    echo "✓ Release tag v1.0.0 created and pushed"
fi
echo ""

# Step 8: Success!
echo "╔════════════════════════════════════════════════════════════╗"
echo "║   ✅ DEPLOYMENT COMPLETE!                                  ║"
echo "╚════════════════════════════════════════════════════════════╝"
echo ""
echo "Your repository is now LIVE on GitHub!"
echo ""
echo "Next steps:"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "1. ✓ Repository: https://github.com/$GITHUB_USERNAME/keep-alive-windows"
echo "2. Add repository description and topics in Settings"
echo "3. Share with the world!"
echo ""
echo "Topics to add (Settings → About):"
echo "  windows, utility, sleep-prevention, teams, slack,"
echo "  automation, python, portable, open-source"
echo ""
echo "Share on:"
echo "  • Twitter / X"
echo "  • Reddit (r/windows, r/opensource)"
echo "  • Product Hunt"
echo "  • Dev.to"
echo "  • Hacker News"
echo ""
echo "Happy coding! 🚀"
echo ""
