# Contributing to Keep-Alive Windows

First off, thank you for considering contributing to Keep-Alive Windows! It's people like you that make this tool such a great solution.

## 📋 Code of Conduct

This project and everyone participating in it is governed by our Code of Conduct. By participating, you are expected to uphold this code.

## 🤔 How Can I Contribute?

### Reporting Bugs

Before creating bug reports, please check the issue list as you might find out that you don't need to create one. When you are creating a bug report, please include as many details as possible:

* **Use a clear and descriptive title**
* **Describe the exact steps which reproduce the problem**
* **Provide specific examples to demonstrate the steps**
* **Describe the behavior you observed after following the steps**
* **Explain which behavior you expected to see instead and why**
* **Include screenshots if applicable**
* **Include your environment details:**
  - Windows version
  - Python version
  - Any error messages from the log file

### Suggesting Enhancements

Enhancement suggestions are tracked as GitHub issues. When creating an enhancement suggestion, please include:

* **Use a clear and descriptive title**
* **Provide a step-by-step description of the suggested enhancement**
* **Provide specific examples to demonstrate the steps**
* **Describe the current behavior and expected behavior**
* **Explain why this enhancement would be useful**

### Pull Requests

* Fill in the required template
* Follow the Python styleguide
* End all files with a newline
* Avoid platform-specific code when possible

## 🎯 Development Process

### Getting Started

1. **Fork the repository**
   ```bash
   # Click "Fork" button on GitHub
   ```

2. **Clone your fork**
   ```bash
   git clone https://github.com/yourusername/keep-alive-windows.git
   cd keep-alive-windows
   ```

3. **Create a feature branch**
   ```bash
   git checkout -b feature/your-feature-name
   ```

4. **Set up development environment**
   ```bash
   # Install dependencies
   python -m pip install -r requirements.txt
   python -m pip install pyinstaller
   ```

5. **Make your changes**
   - Edit the code
   - Test thoroughly
   - Update documentation if needed

6. **Commit your changes**
   ```bash
   git commit -m "Add your commit message"
   ```

7. **Push to your fork**
   ```bash
   git push origin feature/your-feature-name
   ```

8. **Create a Pull Request**
   - Go to GitHub and click "New Pull Request"
   - Fill in the PR template
   - Describe your changes clearly

### Coding Standards

#### Python Style Guide

We follow PEP 8 with some additions:

* **Indentation:** 4 spaces (not tabs)
* **Line length:** Max 100 characters
* **Naming:**
  - `ClassName` for classes
  - `function_name` for functions
  - `CONSTANT_NAME` for constants
  - `_private_name` for private members

#### Example

```python
# Good
class KeepAliveManager:
    """Manages keep-alive functionality."""

    def __init__(self, duration):
        """Initialize with duration in seconds."""
        self.duration = duration
        self._active = False

# Bad
class KAManager:
    def __init__(self,d):
        self.d = d

```

#### Comments

```python
# Good - Explains WHY, not WHAT
if idle_time > ACTIVITY_INTERVAL:
    # Simulate activity to prevent Teams from showing "Away"
    simulate_activity()

# Bad - Obvious from code
if idle_time > ACTIVITY_INTERVAL:
    # Add 50 to idle time
    simulate_activity()
```

#### Docstrings

```python
def calculate_remaining(self):
    """Calculate remaining time until keep-alive stops.

    Returns:
        float: Remaining seconds, or None if no limit.

    Raises:
        ValueError: If no duration or deadline was set.
    """
    pass
```

### Testing

Before submitting a PR, please test:

1. **Functionality**
   ```bash
   python keepalive.py -d 1m -a  # Test 1 minute
   python keepalive.py            # Test interactive
   start.bat                       # Test batch launcher
   ```

2. **Error Cases**
   - Invalid duration format
   - Missing Python packages
   - File permission issues

3. **Portability**
   - Different Windows versions if possible
   - Both Python version and .EXE

### Documentation Updates

When updating documentation:

* Update [README_GITHUB.md](README_GITHUB.md) for changes to public API
* Update [README.md](README.md) for usage changes
* Add entries to [CHANGELOG.md](CHANGELOG.md)
* Update docstrings for code changes

## 📝 Commit Messages

Use clear and descriptive commit messages:

```bash
# Good
git commit -m "Add mouse movement patterns using Bézier curves"
git commit -m "Fix: Handle Windows sleep API fallback"
git commit -m "Docs: Add advanced scheduling examples"

# Bad
git commit -m "Fix stuff"
git commit -m "Update"
git commit -m "asdfghjkl"
```

Format:
```
<type>: <subject>

<body>

<footer>
```

Types:
* **feat:** A new feature
* **fix:** A bug fix
* **docs:** Documentation changes
* **style:** Code style changes (formatting, missing semicolons, etc)
* **refactor:** Code refactoring
* **perf:** Performance improvements
* **test:** Adding or updating tests
* **chore:** Build process, dependency updates, etc

## 🔄 Pull Request Process

1. **Update documentation** if needed
2. **Add tests** for new functionality
3. **Ensure code follows** the style guide
4. **Test on multiple Windows versions** if possible
5. **Update CHANGELOG.md** with your changes
6. **Create PR** with descriptive title and body
7. **Respond to feedback** from reviewers
8. **Squash commits** if requested

### PR Title Format

```
[Type] Brief description

Examples:
[Feature] Add system tray integration
[Fix] Correct mouse movement calculations
[Docs] Update installation guide
```

### PR Description Template

```markdown
## Description
Brief description of changes

## Type of Change
- [ ] Bug fix
- [ ] New feature
- [ ] Breaking change
- [ ] Documentation update

## Testing
Describe testing done

## Checklist
- [ ] Code follows style guide
- [ ] Self-review completed
- [ ] Comments added for clarity
- [ ] Documentation updated
- [ ] No new warnings generated
- [ ] Tests added/updated
```

## 🎓 Development Tips

### Debugging

Enable debug logging:
```python
# In keepalive.py
logger.debug("Detailed debug information")
```

View logs:
```bash
type %USERPROFILE%\.keepalive\keepalive.log
```

### Building .EXE for Testing

```bash
# Build executable
build_exe.bat

# Test the .exe
dist\keepalive.exe -d 1m -a
```

### Common Issues

**Import errors**
```bash
# Reinstall dependencies
pip install -r requirements.txt --force-reinstall
```

**Permission errors**
```bash
# Run as Administrator
# Right-click Command Prompt → Run as administrator
```

**Build errors**
```bash
# Rebuild pyinstaller cache
rmdir /s /q build dist __pycache__
build_exe.bat
```

## 📚 Additional Notes

### Original Project Credit

This project is a Windows port of [keep-alive](https://github.com/stigoleg/keep-alive) by Stig Ole Grønn.

When contributing, please be respectful of the original project:
- Maintain compatibility with original functionality
- Credit the original author in code and documentation
- Follow the original spirit of the project

### Project Structure

```
keep-alive-windows/
├── keepalive.py           # Main application
├── start.bat              # Launcher script
├── build_exe.bat          # .EXE builder
├── install.bat            # Installation script
├── uninstall.bat          # Uninstallation script
├── requirements.txt       # Python dependencies
├── logo.svg              # Application logo
├── README_GITHUB.md      # GitHub README
├── README.md             # Detailed documentation
├── CHANGELOG.md          # Version history
├── CONTRIBUTING.md       # This file
└── [other docs]          # Additional guides
```

### Resources

* [Python Documentation](https://docs.python.org/)
* [PyAutoGUI Documentation](https://pyautogui.readthedocs.io/)
* [GitHub Help](https://help.github.com/)
* [Git Handbook](https://guides.github.com/introduction/git-handbook/)

## 🎉 Recognition

Contributors will be:
* Listed in [CHANGELOG.md](CHANGELOG.md)
* Credited in release notes
* Featured in our GitHub contributors page

Thank you for contributing to Keep-Alive Windows! 🙌
