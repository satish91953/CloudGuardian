# Installing Python 3.12

## Current Issue

You have Python 3.14.3 installed, but CloudGuardian requires Python 3.11 or 3.12 because some dependencies (asyncpg, pydantic-core) don't support Python 3.14 yet.

## Solution Options

### Option 1: Install Python 3.12 via Homebrew (Recommended)

Run these commands in your terminal:

```bash
# Install Python 3.12
brew install python@3.12

# Verify installation
python3.12 --version

# Create venv with Python 3.12
cd backend
rm -rf venv
python3.12 -m venv venv
source venv/bin/activate

# Verify you're using 3.12
python --version  # Should show 3.12.x

# Install dependencies
pip install --upgrade pip
pip install -r requirements.txt
```

### Option 2: Use pyenv (If Homebrew has permission issues)

```bash
# Install pyenv if not installed
brew install pyenv

# Add to shell profile (~/.zshrc)
echo 'export PYENV_ROOT="$HOME/.pyenv"' >> ~/.zshrc
echo 'command -v pyenv >/dev/null || export PATH="$PYENV_ROOT/bin:$PATH"' >> ~/.zshrc
echo 'eval "$(pyenv init -)"' >> ~/.zshrc

# Reload shell
source ~/.zshrc

# Install Python 3.12
pyenv install 3.12.7

# Set as local version for project
cd backend
pyenv local 3.12.7

# Create venv
python -m venv venv
source venv/bin/activate

# Verify version
python --version  # Should show 3.12.7

# Install dependencies
pip install --upgrade pip
pip install -r requirements.txt
```

### Option 3: Download Python 3.12 Directly

1. Visit: https://www.python.org/downloads/release/python-3127/
2. Download macOS installer for your architecture (ARM64 for Apple Silicon, x86_64 for Intel)
3. Run the installer
4. Python 3.12 will be installed at `/usr/local/bin/python3.12` or `/opt/homebrew/bin/python3.12`

Then:
```bash
cd backend
rm -rf venv
/usr/local/bin/python3.12 -m venv venv  # or /opt/homebrew/bin/python3.12
source venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt
```

### Option 4: Use Docker (Easiest, No Python Version Issues)

If you continue having Python version issues, use Docker instead:

```bash
cd docker
docker compose up -d
```

This uses the correct Python version in the container automatically.

## Verify Installation

After installing Python 3.12 and creating the venv:

```bash
# Should show 3.12.x (NOT 3.14.x)
python --version

# Should work without errors
pip install -r requirements.txt
```

## Troubleshooting

### "command not found: python3.12"

Python 3.12 is not installed. Use one of the options above to install it.

### "Permission denied" with Homebrew

Fix Homebrew permissions:
```bash
sudo chown -R $(whoami) /opt/homebrew
brew install python@3.12
```

Or use Option 2 (pyenv) or Option 3 (direct download) instead.

### Still getting build errors

1. Make sure you're using Python 3.12:
   ```bash
   python --version
   ```

2. Make sure venv is activated:
   ```bash
   which python  # Should show path to venv/bin/python
   ```

3. Try upgrading pip first:
   ```bash
   pip install --upgrade pip setuptools wheel
   pip install -r requirements.txt
   ```

