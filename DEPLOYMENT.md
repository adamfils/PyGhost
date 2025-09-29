# PyGhost PyPI Deployment Guide

This guide walks you through deploying PyGhost to PyPI so users can install it with `pip install pyghost`.

## Prerequisites

1. **PyPI Account**: Create accounts on both [PyPI](https://pypi.org/account/register/) and [TestPyPI](https://test.pypi.org/account/register/)
2. **API Tokens**: Generate API tokens for secure uploads
3. **Build Tools**: Install required packaging tools

## Setup Instructions

### Step 1: Install Build Tools

```bash
# Install required tools
python3 -m pip install --upgrade pip
python3 -m pip install --upgrade build
python3 -m pip install --upgrade twine

# Verify installations
python3 -m build --help
python3 -m twine --help
```

### Step 2: Configure PyPI Credentials

#### Using API Tokens (Recommended)

1. **TestPyPI Token**: Go to [TestPyPI Account Settings](https://test.pypi.org/manage/account/#api-tokens) → Create API token
2. **PyPI Token**: Go to [PyPI Account Settings](https://pypi.org/manage/account/#api-tokens) → Create API token
3. **Save tokens securely** - you won't see them again!

## Building the Package

### Step 3: Build the Package

```bash
# Navigate to project directory
cd /path/to/PyGhost

# Clean previous builds (optional)
rm -rf build/ dist/ *.egg-info/

# Build the package
python3 -m build

# Validate the package
python3 -m twine check dist/*
```

This creates two files in the `dist/` directory:
- `pyghost-1.0.0.tar.gz` (source distribution)
- `pyghost-1.0.0-py3-none-any.whl` (built distribution)

### Step 4: Test on TestPyPI First

**Always test on TestPyPI before uploading to production PyPI!**

```bash
# Upload to TestPyPI
python3 -m twine upload --repository-url https://test.pypi.org/legacy/ dist/*
```

When prompted for credentials:
- **Username**: `__token__`
- **Password**: Your TestPyPI API token (including the `pypi-` prefix)

#### Test Installation from TestPyPI

```bash
# Create a virtual environment for testing
python3 -m venv test_env
source test_env/bin/activate  # On Windows: test_env\Scripts\activate

# Install from TestPyPI
python3 -m pip install --index-url https://test.pypi.org/simple/ --no-deps pyghost

# Test the installation
python3 -c "from pyghost import GhostClient; print(' PyGhost imported successfully!')"

# Clean up
deactivate
rm -rf test_env
```

## Production Deployment

### Step 5: Upload to PyPI

Once testing is successful on TestPyPI:

```bash
# Upload to production PyPI
python3 -m twine upload dist/*
```

When prompted for credentials:
- **Username**: `__token__`
- **Password**: Your PyPI API token (including the `pypi-` prefix)

#### Verify Production Upload

```bash
# Install from PyPI
python3 -m pip install pyghost

# Test the installation
python3 -c "from pyghost import GhostClient; print(' PyGhost is live on PyPI!')"
```

## Version Management

### Updating Versions

1. **Update version in multiple files:**
   - `setup.py` → `version="1.0.1"`
   - `pyproject.toml` → `version = "1.0.1"`
   - `pyghost/__init__.py` → `__version__ = "1.0.1"`

2. **Create a git tag:**
   ```bash
   git tag v1.0.1
   git push origin v1.0.1
   ```

3. **Rebuild and upload:**
   ```bash
   python3 -m build
   python3 -m twine check dist/*
   python3 -m twine upload --repository-url https://test.pypi.org/legacy/ dist/*  # Test first
   python3 -m twine upload dist/*  # Then production
   ```

## Troubleshooting

### Common Issues

**1. Package already exists:**
```
ERROR: File already exists. See https://pypi.org/help/#file-name-reuse
```
**Solution:** Increment version number and rebuild.

**2. Authentication failed:**
```
ERROR: Invalid or non-existent authentication information.
```
**Solution:** Check API tokens. Use `__token__` as username and full token (with `pypi-` prefix) as password.

**3. Package validation failed:**
```
ERROR: `long_description` has syntax errors in markup
```
**Solution:** Check README.md formatting and run `twine check` again.

### Validation Commands

```bash
# Check package structure
python3 -m build --help
python3 setup.py check --strict --metadata

# Validate distribution
python3 -m twine check dist/*

# Test import locally
python3 -c "import pyghost; print(pyghost.__version__)"
```

## Post-Deployment

### Monitor Your Package

1. **PyPI Statistics**: Check [PyPI project page](https://pypi.org/project/pyghost/)
2. **Download Stats**: Monitor adoption and usage
3. **Issues**: Watch for user-reported issues on GitHub

### Maintenance

- **Regular Updates**: Keep dependencies updated
- **Security**: Monitor for security vulnerabilities
- **Documentation**: Keep README and docs current
- **Compatibility**: Test with new Python versions

## Quick Reference

### Essential Commands

```bash
# Build package
python3 -m build

# Check package
python3 -m twine check dist/*

# Upload to TestPyPI
python3 -m twine upload --repository-url https://test.pypi.org/legacy/ dist/*

# Upload to PyPI
python3 -m twine upload dist/*

# Install from PyPI
python3 -m pip install pyghost
```

### File Checklist

- `setup.py` - Package configuration
- `pyproject.toml` - Modern packaging config
- `README.md` - Project documentation
- `LICENSE` - License file
- `MANIFEST.in` - File inclusion rules
- `requirements.txt` - Dependencies
- `pyghost/py.typed` - Type hints marker

### Credential Setup

For TestPyPI and PyPI uploads, you'll be prompted for:
- **Username**: `__token__`
- **Password**: Your API token (e.g., `pypi-AgEIcHlwaS5vcmcC...`)

## Success!

Once deployed, users can install PyGhost with:

```bash
pip install pyghost
```

And use it immediately:

```python
from pyghost import GhostClient

client = GhostClient(
    site_url="https://your-site.ghost.io",
    admin_api_key="your_api_key"
)

# Create a post
post = client.posts.create(
    title="Hello from PyGhost!",
    content="This post was created using PyGhost from PyPI!"
)
```

## Additional Resources

- [Python Packaging User Guide](https://packaging.python.org/)
- [TestPyPI](https://test.pypi.org/) - For testing uploads
- [PyPI](https://pypi.org/) - Production package index
- [Twine Documentation](https://twine.readthedocs.io/)

---

**Need help?** Check the [Python Packaging documentation](https://packaging.python.org/) or open an issue on GitHub.
