# Creating Your First User

CloudGuardian does **not** have default credentials. You need to create your first user account.

## Option 1: Register via Web UI (Easiest)

1. Navigate to the login page: `http://localhost:3000/login`
2. Click the **"Register"** tab
3. Fill in the registration form:
   - **Username**: Choose any username (min 3 characters)
   - **Email**: Your email address
   - **Password**: At least 6 characters
   - **Full Name**: Optional
4. Click **"Create Account"**
5. You'll be automatically logged in and redirected to the chat page

**Note**: Regular users created via registration are NOT admin users by default.

## Option 2: Create Admin User via Script

If you need an admin user with superuser privileges, use the admin creation script:

### Using Docker:

```bash
# From the project root directory
cd docker

# Enter the backend container
docker compose -f docker-compose.yml exec backend bash

# Run the admin creation script
python -m scripts.create_admin
```

Or run it directly without entering the container:

```bash
# From the project root directory
cd docker
docker compose -f docker-compose.yml exec backend python -m scripts.create_admin
```

### Without Docker:

```bash
cd backend

# Activate your virtual environment
source venv/bin/activate  # or: . venv/bin/activate

# Run the admin creation script
python -m scripts.create_admin
```

The script will prompt you for:
- **Username** (default: `admin`)
- **Email** (default: `admin@cloudguardian.local`)
- **Password** (min 6 characters - you must enter this)

Example:
```
Enter username (default: admin): admin
Enter email (default: admin@cloudguardian.local): admin@example.com
Enter password (min 6 characters): your-secure-password
Admin user 'admin' created successfully!
```

## Default Values (Script Only)

When using the `create_admin.py` script:
- **Default Username**: `admin`
- **Default Email**: `admin@cloudguardian.local`
- **Password**: You must provide this (no default)

## Important Notes

1. **No Default Credentials**: There are no pre-configured users. You must create at least one user to use the system.

2. **First User**: The first user you create can be either:
   - A regular user (via registration page)
   - An admin user (via script)

3. **Admin vs Regular Users**: 
   - Admin users have `is_superuser=True` (created via script)
   - Regular users have `is_superuser=False` (created via registration)

4. **Security**: Always use strong passwords, especially for admin accounts.

## Troubleshooting

### "Username already registered"
- The username already exists. Choose a different username or use the script to update the password.

### "Email already registered"
- The email is already in use. Use a different email or log in with the existing account.

### "Cannot connect to backend API"
- Make sure the backend is running: `docker compose ps`
- Start the backend: `docker compose up -d backend`
- Check backend logs: `docker compose logs backend`

## Quick Start Example

**Fastest way to get started:**

1. Start all services:
   ```bash
   cd docker
   docker compose up -d
   ```

2. Wait for services to be healthy (check with `docker compose ps`)

3. Open `http://localhost:3000/login` in your browser

4. Click "Register" tab and create your account

5. Start using CloudGuardian!

