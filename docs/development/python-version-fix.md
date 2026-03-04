# Python Version Compatibility Fix

## Issue

If you're seeing build errors like:
```
ERROR: Failed building wheel for asyncpg
ERROR: Failed building wheel for pydantic-core
```

You're likely using **Python 3.14**, which is too new and not yet supported by these packages.

## Solution: Use Python 3.11 or 3.12

### Step 1: Check Current Python Version

```bash
python --version
# If it shows 3.14.x, you need to downgrade
```

### Step 2: Install Python 3.12

**macOS (Homebrew):**
```bash
brew install python@3.12
```

**macOS (pyenv):**
```bash
pyenv install 3.12.7
pyenv global 3.12.7
```

**Linux (apt):**
```bash
sudo apt update
sudo apt install python3.12 python3.12-venv
```

**Windows:**
Download Python 3.12 from [python.org](https://www.python.org/downloads/)

### Step 3: Create New Virtual Environment

```bash
# Remove old venv
rm -rf venv

# Create new venv with Python 3.12
python3.12 -m venv venv

# Activate
source venv/bin/activate  # macOS/Linux
# OR
venv\Scripts\activate    # Windows

# Verify version
python --version  # Should show 3.12.x
```

### Step 4: Reinstall Dependencies

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

### Step 5: Verify Installation

```bash
python -c "import asyncpg; import pydantic; print('Success!')"
```

## Alternative: Use Docker

If you continue having Python version issues, use Docker instead:

```bash
cd docker
docker compose up -d
```

This uses the correct Python version in the container.

