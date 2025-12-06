import os

# --- CONFIGURATION ---
NEW_NAME = "oddoreven-checker-hafizmdph"
NEW_VERSION = "0.1.1"
AUTHOR_NAME = "hafizmdph"
AUTHOR_EMAIL = "hafizmdph@example.com" # You can change this
# ---------------------

content = f"""[build-system]
requires = ["setuptools>=61.0", "wheel"]
build-backend = "setuptools.build_meta"

[project]
name = "{NEW_NAME}"
version = "{NEW_VERSION}"
description = "A simple Python library to check if numbers are odd or even."
readme = "README.md"
license = {{ text = "MIT" }}
authors = [
  {{ name = "{AUTHOR_NAME}", email = "{AUTHOR_EMAIL}" }}
]
requires-python = ">=3.7"
keywords = ["odd", "even", "math", "numbers"]

classifiers = [
  "Programming Language :: Python :: 3",
  "Operating System :: OS Independent",
]

[tool.setuptools.packages.find]
where = ["src"]

[project.scripts]
oddoreven = "oddoreven.checker:main"
"""

with open("pyproject.toml", "w", encoding="utf-8") as f:
    f.write(content.strip())

print(f"Rewrote pyproject.toml with author: {AUTHOR_NAME} and version: {NEW_VERSION}")
