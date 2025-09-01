"""
User seeder for creating initial users.
"""

from typing import Dict, Any, List
from bson import ObjectId
from faker import Faker
from .base_seeder import BaseSeeder, logger
from app.services.auth.utils.password_utils import hash_password

class UserSeeder(BaseSeeder):
    """Seeder for system users."""
    
    def __init__(self, num_users: int = 0):
        super().__init__()
        self.collection_name = "users"
        self.num_users = num_users
        self.role_seeder = None
        self.faker = Faker()
        self._prepare_data()
    
    def _prepare_data(self):
        """Prepare user data with initial users."""
        self.data = [
            # Super Admin User
            {
                "name": "Steve Arce",
                "first_name": "Steve",
                "last_name": "Arce",
                "email": "steve.arce@aii.cr",
                "phone_number": "+50687191972",
                "password_hash": hash_password("admin123"),
                "role_ids": [],  # Will be populated after roles are seeded
                "department_id": None,
                "is_super_admin": True,
                "avatar_url": None,
                "bio": "System administrator with full access",
                "timezone": "UTC",
                "language": "en",
                "status": "active",
                "is_active": True,
                "is_online": False,
                "last_seen": None,
                "last_login": None,
                "max_concurrent_chats": 20,
                "auto_assignment_enabled": True,
                "notification_preferences": {
                    "email_notifications": True,
                    "push_notifications": True,
                    "sound_notifications": True,
                    "desktop_notifications": True
                },
                "total_conversations": 0,
                "average_response_time": None,
                "customer_satisfaction_rating": None
            },
            # Employee User
            {
                "name": "John Employee",
                "first_name": "John",
                "last_name": "Employee",
                "email": "employee@example.com",
                "phone_number": "+1234567891",
                "password_hash": hash_password("employee123"),
                "role_ids": [],  # Will be populated after roles are seeded
                "department_id": None,
                "is_super_admin": False,
                "avatar_url": None,
                "bio": "Customer service agent",
                "timezone": "America/New_York",
                "language": "en",
                "status": "active",
                "is_active": True,
                "is_online": False,
                "last_seen": None,
                "last_login": None,
                "max_concurrent_chats": 5,
                "auto_assignment_enabled": True,
                "notification_preferences": {
                    "email_notifications": True,
                    "push_notifications": True,
                    "sound_notifications": True,
                    "desktop_notifications": True
                },
                "total_conversations": 0,
                "average_response_time": None,
                "customer_satisfaction_rating": None
            }
        ]
        
        # Add additional users if requested
        if self.num_users > 0:
            self._add_additional_users()
    
    def _add_additional_users(self):
        """Add additional users using Faker for realistic data."""
        for i in range(self.num_users):
            first_name = self.faker.first_name()
            last_name = self.faker.last_name()
            user = {
                "name": f"{first_name} {last_name}",
                "first_name": first_name,
                "last_name": last_name,
                "email": self.faker.email(),
                "phone_number": self.faker.phone_number(),
                "password_hash": hash_password("password123"),
                "role_ids": [],  # Will be populated after roles are seeded
                "department_id": None,
                "is_super_admin": False,
                "avatar_url": None,
                "bio": self.faker.text(max_nb_chars=100),
                "timezone": self.faker.timezone(),
                "language": "en",
                "status": "active",
                "is_active": True,
                "is_online": False,
                "last_seen": None,
                "last_login": None,
                "max_concurrent_chats": self.faker.random_int(min=3, max=8),
                "auto_assignment_enabled": self.faker.boolean(),
                "notification_preferences": {
                    "email_notifications": self.faker.boolean(),
                    "push_notifications": self.faker.boolean(),
                    "sound_notifications": self.faker.boolean(),
                    "desktop_notifications": self.faker.boolean()
                },
                "total_conversations": self.faker.random_int(min=0, max=100),
                "average_response_time": self.faker.pyfloat(min_value=30, max_value=300),
                "customer_satisfaction_rating": self.faker.pyfloat(min_value=3.0, max_value=5.0)
            }
            
            self.data.append(user)
    
    def set_role_seeder(self, role_seeder):
        """Set the role seeder reference for getting role IDs."""
        self.role_seeder = role_seeder
    
    async def update_role_ids(self, database):
        """Update user role IDs after roles are seeded."""
        if not self.role_seeder:
            logger.warning("Role seeder not set, skipping role ID update")
            return
        
        collection = database[self.collection_name]
        
        # Update super admin user with super_admin role
        super_admin_role_id = self.role_seeder.get_role_id("super_admin")
        if super_admin_role_id:
            await collection.update_one(
                {"email": "admin@example.com"},
                {"$set": {"role_ids": [super_admin_role_id]}}
            )
            logger.info("Updated super admin user with super_admin role")
        
        # Update employee user with agent role
        agent_role_id = self.role_seeder.get_role_id("agent")
        if agent_role_id:
            await collection.update_one(
                {"email": "employee@example.com"},
                {"$set": {"role_ids": [agent_role_id]}}
            )
            logger.info("Updated employee user with agent role")
        
        # Update additional users with random roles
        if self.num_users > 0:
            await self._update_additional_user_roles(collection)
    
    async def _update_additional_user_roles(self, collection):
        """Update additional users with random role assignments."""
        # Get available role IDs (excluding super_admin)
        available_roles = [
            self.role_seeder.get_role_id("admin"),
            self.role_seeder.get_role_id("supervisor"),
            self.role_seeder.get_role_id("agent"),
            self.role_seeder.get_role_id("readonly")
        ]
        
        # Filter out empty role IDs
        available_roles = [role_id for role_id in available_roles if role_id]
        
        if not available_roles:
            logger.warning("No available roles found for additional users")
            return
        
        # Get all additional users (skip the first two which are admin and employee)
        additional_users = self.data[2:]
        
        for i, user in enumerate(additional_users):
            # Assign 1-2 random roles
            num_roles = self.faker.random_int(min=1, max=2)
            selected_roles = self.faker.random_elements(
                elements=available_roles,
                length=min(num_roles, len(available_roles)),
                unique=True
            )
            
            if selected_roles:
                await collection.update_one(
                    {"email": user["email"]},
                    {"$set": {"role_ids": selected_roles}}
                )
                logger.info(f"Updated additional user {user['email']} with {len(selected_roles)} roles")
    
    async def post_seed(self, database) -> None:
        """Post-seeding operations for users."""
        # Log user creation summary
        logger.info(f"Created {len(self.data)} users:")
        for user in self.data:
            role_info = "Super Admin" if user["is_super_admin"] else "Regular User"
            logger.info(f"  - {user['name']} ({user['email']}) - {role_info}")
        
        if self.num_users > 0:
            logger.info(f"  - Plus {self.num_users} additional users with random roles")
