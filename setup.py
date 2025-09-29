from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

with open("requirements.txt", "r", encoding="utf-8") as fh:
    requirements = [line.strip() for line in fh if line.strip() and not line.startswith("#")]

setup(
    name="pyghost",
    version="1.0.0",
    author="PyGhost Contributors",
    author_email="",
    description="A Python wrapper for Ghost Admin API",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/your-username/pyghost",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.7",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Topic :: Software Development :: Libraries :: Python Modules",
        "Topic :: Internet :: WWW/HTTP :: Dynamic Content :: Content Management System",
    ],
    python_requires=">=3.7",
    install_requires=requirements,
    keywords="ghost, cms, api, blog, publishing",
    project_urls={
        "Bug Reports": "https://github.com/your-username/pyghost/issues",
        "Source": "https://github.com/your-username/pyghost",
        "Documentation": "https://github.com/your-username/pyghost#readme",
    },
)
