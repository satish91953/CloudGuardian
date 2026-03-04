# Authentication System

CloudGuardian now includes a complete authentication system with JWT-based login and registration.

## Features

- **User Registration**: Create new accounts with username, email, and password
- **User Login**: Secure login with JWT token authentication
- **Protected Routes**: Chat and MCP Servers pages require authentication
- **Session Persistence**: Login state persists across page refreshes
- **Logout**: Secure logout that clears tokens and redirects to login

## Backend Components

### User Model (`backend/app/models/user.py`)
- Stores user credentials with bcrypt password hashing
- Supports active/inactive users and superuser roles
- Includes timestamps for created/updated tracking

### Authentication API (`backend/app/api/v1/auth.py`)
- `POST /api/v1/auth/register` - Register a new user
- `POST /api/v1/auth/login` - Login and receive JWT token
- `GET /api/v1/auth/me` - Get current user info (TODO: implement auth dependency)

### Security (`backend/app/core/security.py`)
- JWT token creation and validation
- Password hashing with bcrypt
- Token expiration (default: 30 minutes)

## Frontend Components

### Login Page (`frontend/src/app/login/page.tsx`)
- Modern, responsive login/register interface
- Tab-based switching between login and registration
- Password visibility toggle
- Form validation and error handling
- Auto-redirects if already logged in

### Auth Context (`frontend/src/contexts/AuthContext.tsx`)
- Global authentication state management
- Token and user persistence in localStorage
- Login, register, and logout functions
- Automatic API token injection

### Protected Routes (`frontend/src/components/auth/ProtectedRoute.tsx`)
- Wrapper component for protected pages
- Redirects to login if not authenticated
- Shows loading state during auth check

## Usage

### Creating an Admin User

Run the admin creation script:

```bash
cd backend
python -m scripts.create_admin
```

Follow the prompts to create an admin user.

### Registering a New User

1. Navigate to `/login`
2. Click the "Register" tab
3. Fill in username, email, password, and optional full name
4. Click "Create Account"
5. You'll be automatically logged in and redirected to `/chat`

### Logging In

1. Navigate to `/login`
2. Enter your username (or email) and password
3. Click "Login"
4. You'll be redirected to `/chat`

### Logging Out

1. Click the "Logout" button in the chat header
2. You'll be redirected to the login page

## Security Notes

- Passwords are hashed using bcrypt before storage
- JWT tokens expire after 30 minutes (configurable in `settings.ACCESS_TOKEN_EXPIRE_MINUTES`)
- Tokens are stored in localStorage (consider httpOnly cookies for production)
- API automatically includes Bearer token in Authorization header
- Unauthorized requests (401) automatically redirect to login

## Environment Variables

Make sure to set a strong `SECRET_KEY` in your `.env` file:

```env
SECRET_KEY=your-very-secure-secret-key-here-change-in-production
```

## Database Migration

The User model will be automatically created when you start the backend. If you need to create a migration manually:

```bash
cd backend
alembic revision --autogenerate -m "Add user model"
alembic upgrade head
```

## Future Enhancements

- [ ] Password reset functionality
- [ ] Email verification
- [ ] Two-factor authentication
- [ ] Role-based access control (RBAC)
- [ ] Session management
- [ ] Remember me functionality
- [ ] OAuth integration (Google, GitHub, etc.)

