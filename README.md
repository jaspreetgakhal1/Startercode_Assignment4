# Movie Ticket Booking System

CSCN73010 - Software Quality III: Build and Release

Assignment 4 - Packaging and Automated Acceptance Testing

## Project Overview

A Python-based movie ticket booking system that validates customer age, ticket quantity and seat availability according to the defined business requirements.

## Development Environment

- Python 3.13.3
- pytest >= 9.2.0
- setuptools >= 61
- build 1.6.1

## Installation and Setup

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -e ".[test]"
python -m pip install build
```

## Application Packaging

Generate the source distribution (.tar.gz) and wheel distribution (.whl):

```powershell
python -m build
```

Both distribution artifacts are generated within the dist directory.

## Automated Testing

Run all unit and acceptance tests:

```powershell
python -m pytest tests -v
```

## Test Results

- Unit tests: 2/2 passed
- Acceptance tests: 7/7 passed
- Total: 9/9 passed
