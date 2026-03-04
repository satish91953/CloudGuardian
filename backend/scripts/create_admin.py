"""
Script to create an admin user
Usage: python -m scripts.create_admin
"""
import asyncio
import sys
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from sqlalchemy.ext.asyncio import AsyncSession
from app.db.session import AsyncSessionLocal
from app.models.user import User
from app.core.security import get_password_hash
from sqlalchemy import select


async def create_admin():
    """Create an admin user"""
    username = input("Enter username (default: admin): ").strip() or "admin"
    email = input("Enter email (default: admin@cloudguardian.local): ").strip() or "admin@cloudguardian.local"
    password = input("Enter password (min 6 characters): ").strip()
    
    if len(password) < 6:
        print("Error: Password must be at least 6 characters")
        return
    
    async with AsyncSessionLocal() as session:
        # Check if user already exists
        result = await session.execute(select(User).where(User.username == username))
        existing_user = result.scalar_one_or_none()
        
        if existing_user:
            print(f"User '{username}' already exists!")
            update = input("Do you want to update the password? (y/n): ").strip().lower()
            if update == "y":
                existing_user.hashed_password = get_password_hash(password)
                existing_user.is_superuser = True
                await session.commit()
                print(f"Password updated for user '{username}'")
            return
        
        # Create new admin user
        hashed_password = get_password_hash(password)
        admin_user = User(
            username=username,
            email=email,
            hashed_password=hashed_password,
            is_active=True,
            is_superuser=True,
            full_name="Administrator"
        )
        
        session.add(admin_user)
        await session.commit()
        print(f"Admin user '{username}' created successfully!")


if __name__ == "__main__":
    asyncio.run(create_admin())

