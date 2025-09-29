#!/usr/bin/env python3
"""
Build script for PyGhost package.
This script builds the package and performs basic validation.
"""

import os
import subprocess
import sys
import shutil
from pathlib import Path


def run_command(cmd, description):
    """Run a command and handle errors."""
    print(f"🔄 {description}...")
    try:
        result = subprocess.run(cmd, shell=True, check=True, capture_output=True, text=True)
        print(f"✅ {description} completed successfully")
        return result.stdout
    except subprocess.CalledProcessError as e:
        print(f"❌ {description} failed:")
        print(f"Error: {e.stderr}")
        sys.exit(1)


def clean_build_dirs():
    """Clean previous build directories."""
    dirs_to_clean = ['build', 'dist', 'pyghost.egg-info']
    for dir_name in dirs_to_clean:
        if os.path.exists(dir_name):
            shutil.rmtree(dir_name)
            print(f"🧹 Cleaned {dir_name}/")


def validate_package_structure():
    """Validate that all required files exist."""
    required_files = [
        'setup.py',
        'pyproject.toml',
        'README.md',
        'LICENSE',
        'requirements.txt',
        'MANIFEST.in',
        'pyghost/__init__.py',
        'pyghost/py.typed'
    ]
    
    missing_files = []
    for file_path in required_files:
        if not os.path.exists(file_path):
            missing_files.append(file_path)
    
    if missing_files:
        print("❌ Missing required files:")
        for file_path in missing_files:
            print(f"   - {file_path}")
        sys.exit(1)
    
    print("✅ All required files present")


def main():
    """Main build process."""
    print("🚀 Building PyGhost package for PyPI deployment")
    print("=" * 50)
    
    # Validate package structure
    validate_package_structure()
    
    # Clean previous builds
    clean_build_dirs()
    
    # Build the package
    run_command("python3 -m build", "Building package")
    
    # Check the built package
    run_command("python3 -m twine check dist/*", "Validating package")
    
    # Show build results
    print("\n📦 Build Results:")
    if os.path.exists('dist'):
        for file in os.listdir('dist'):
            file_path = os.path.join('dist', file)
            size = os.path.getsize(file_path)
            print(f"   📄 {file} ({size:,} bytes)")
    
    print("\n🎉 Package built successfully!")
    print("\n📋 Next steps:")
    print("1. Test upload to TestPyPI:")
    print("   python3 -m twine upload --repository-url https://test.pypi.org/legacy/ dist/*")
    print("2. Test installation:")
    print("   python3 -m pip install --index-url https://test.pypi.org/simple/ --no-deps pyghost")
    print("3. Upload to PyPI:")
    print("   python3 -m twine upload dist/*")
    print("\n💡 Remember to use '__token__' as username and your API token as password!")


if __name__ == "__main__":
    main()
