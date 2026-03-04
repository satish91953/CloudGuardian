# Fixing Bcrypt/Passlib Compatibility Error

If you encounter errors like:
- `AttributeError: module 'bcrypt' has no attribute '__about__'`
- `ValueError: password cannot be longer than 72 bytes`

This is a compatibility issue between `passlib` and newer versions of `bcrypt`.

## Solution

The code has been updated to use `bcrypt` directly for password hashing, which avoids the passlib compatibility issues.

## Steps to Fix

1. **Rebuild the backend container** to get the updated code:

```bash
cd docker
docker compose -f docker-compose.yml up -d --build backend
```

2. **Wait for the backend to be healthy**:

```bash
docker compose ps backend
```

3. **Try creating the admin user again**:

```bash
docker compose -f docker-compose.yml exec backend python -m scripts.create_admin
```

## What Changed

- `get_password_hash()` now uses `bcrypt` directly instead of through `passlib`
- `verify_password()` tries `passlib` first (for backward compatibility) but falls back to direct `bcrypt` if needed
- Passwords are automatically truncated to 72 bytes (bcrypt's limit) if they're too long

## Alternative: Update Dependencies

If you want to keep using passlib, you can pin bcrypt to a compatible version in `requirements.txt`:

```txt
bcrypt==4.0.1
passlib[bcrypt]==1.7.4
```

Then rebuild:
```bash
cd docker
docker compose -f docker-compose.yml build backend
docker compose -f docker-compose.yml up -d backend
```

However, using bcrypt directly (current solution) is more reliable and avoids dependency conflicts.

