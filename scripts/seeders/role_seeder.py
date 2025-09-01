"""
Role seeder for creating predefined roles with permissions.
"""

from typing import Dict, Any, List
from bson import ObjectId
from .base_seeder import BaseSeeder, logger
from app.db.models.auth.permission import PermissionCategory, PermissionAction

class RoleSeeder(BaseSeeder):
    """Seeder for system roles."""
    
    def __init__(self):
        super().__init__()
        self.collection_name = "roles"
        self.role_map: Dict[str, str] = {}  # name -> ObjectId mapping
        self.permission_seeder = None
        self._prepare_data()
    
    def _prepare_data(self):
        """Prepare role data with predefined roles."""
        self.data = [
            {
                "name": "super_admin",
                "display_name": "Super Administrator",
                "description": "Full system access with all permissions",
                "permission_ids": [],  # Will be populated after permissions are seeded
                "is_system_role": True,
                "is_active": True,
                "default_for_department": None,
                "parent_role_id": None,
                "inherits_permissions": False,
                "settings": {
                    "max_concurrent_chats": 20,
                    "can_transfer_chats": True,
                    "can_close_chats": True,
                    "can_view_all_chats": True,
                    "can_export_data": True,
                    "session_timeout_minutes": 1440  # 24 hours
                },
                "user_count": 0
            },
            {
                "name": "admin",
                "display_name": "Administrator",
                "description": "Administrative access with most permissions",
                "permission_ids": [],  # Will be populated after permissions are seeded
                "is_system_role": True,
                "is_active": True,
                "default_for_department": None,
                "parent_role_id": None,
                "inherits_permissions": False,
                "settings": {
                    "max_concurrent_chats": 15,
                    "can_transfer_chats": True,
                    "can_close_chats": True,
                    "can_view_all_chats": True,
                    "can_export_data": True,
                    "session_timeout_minutes": 480  # 8 hours
                },
                "user_count": 0
            },
            {
                "name": "supervisor",
                "display_name": "Supervisor",
                "description": "Management access with team oversight",
                "permission_ids": [],  # Will be populated after permissions are seeded
                "is_system_role": True,
                "is_active": True,
                "default_for_department": None,
                "parent_role_id": None,
                "inherits_permissions": False,
                "settings": {
                    "max_concurrent_chats": 10,
                    "can_transfer_chats": True,
                    "can_close_chats": True,
                    "can_view_all_chats": True,
                    "can_export_data": False,
                    "session_timeout_minutes": 480  # 8 hours
                },
                "user_count": 0
            },
            {
                "name": "agent",
                "display_name": "Customer Service Agent",
                "description": "Standard agent access for customer service",
                "permission_ids": [],  # Will be populated after permissions are seeded
                "is_system_role": True,
                "is_active": True,
                "default_for_department": None,
                "parent_role_id": None,
                "inherits_permissions": False,
                "settings": {
                    "max_concurrent_chats": 5,
                    "can_transfer_chats": True,
                    "can_close_chats": True,
                    "can_view_all_chats": False,
                    "can_export_data": False,
                    "session_timeout_minutes": 240  # 4 hours
                },
                "user_count": 0
            },
            {
                "name": "readonly",
                "display_name": "Read Only",
                "description": "Read-only access for monitoring",
                "permission_ids": [],  # Will be populated after permissions are seeded
                "is_system_role": True,
                "is_active": True,
                "default_for_department": None,
                "parent_role_id": None,
                "inherits_permissions": False,
                "settings": {
                    "max_concurrent_chats": 0,
                    "can_transfer_chats": False,
                    "can_close_chats": False,
                    "can_view_all_chats": True,
                    "can_export_data": False,
                    "session_timeout_minutes": 120  # 2 hours
                },
                "user_count": 0
            }
        ]
    
    def set_permission_seeder(self, permission_seeder):
        """Set the permission seeder reference for getting permission IDs."""
        self.permission_seeder = permission_seeder
    
    async def update_permission_ids(self, database):
        """Update role permission IDs after permissions are seeded."""
        if not self.permission_seeder:
            logger.warning("Permission seeder not set, skipping permission ID update")
            return
        
        collection = database[self.collection_name]
        
        # Update each role with appropriate permissions
        role_updates = {
            "super_admin": self._get_super_admin_permissions(),
            "admin": self._get_admin_permissions(),
            "supervisor": self._get_supervisor_permissions(),
            "agent": self._get_agent_permissions(),
            "readonly": self._get_readonly_permissions()
        }
        
        for role_name, permission_ids in role_updates.items():
            await collection.update_one(
                {"name": role_name},
                {"$set": {"permission_ids": permission_ids}}
            )
            logger.info(f"Updated {role_name} role with {len(permission_ids)} permissions")
    
    def _get_super_admin_permissions(self) -> List[str]:
        """Get all permissions for super admin role."""
        if not self.permission_seeder:
            return []
        
        # Super admin gets all permissions
        return list(self.permission_seeder.permission_map.values())
    
    def _get_admin_permissions(self) -> List[str]:
        """Get permissions for admin role."""
        if not self.permission_seeder:
            return []
        
        # Admin gets most permissions except system administration
        excluded_permissions = [
            "system.admin"  # Full system admin access
        ]
        
        permission_ids = []
        for key, permission_id in self.permission_seeder.permission_map.items():
            if key not in excluded_permissions:
                permission_ids.append(permission_id)
        
        return permission_ids
    
    def _get_supervisor_permissions(self) -> List[str]:
        """Get permissions for supervisor role."""
        if not self.permission_seeder:
            return []
        
        # Supervisor gets management and oversight permissions
        included_categories = [
            PermissionCategory.CONVERSATION_MANAGEMENT,
            PermissionCategory.MESSAGE_MANAGEMENT,
            PermissionCategory.MEDIA_MANAGEMENT,
            PermissionCategory.ANALYTICS_REPORTS
        ]
        
        permission_ids = []
        for category in included_categories:
            permission_ids.extend(self.permission_seeder.get_permission_ids_by_category(category))
        
        # Add specific read permissions
        read_permissions = [
            "users.read",
            "roles.read",
            "departments.read",
            "company.read"
        ]
        
        for permission_key in read_permissions:
            permission_id = self.permission_seeder.get_permission_id(permission_key)
            if permission_id and permission_id not in permission_ids:
                permission_ids.append(permission_id)
        
        return permission_ids
    
    def _get_agent_permissions(self) -> List[str]:
        """Get permissions for agent role."""
        if not self.permission_seeder:
            return []
        
        # Agent gets conversation and message management permissions
        included_permissions = [
            "conversations.read",
            "conversations.update",
            "conversations.transfer",
            "conversations.close",
            "messages.create",
            "messages.read",
            "media.upload",
            "media.download"
        ]
        
        permission_ids = []
        for permission_key in included_permissions:
            permission_id = self.permission_seeder.get_permission_id(permission_key)
            if permission_id:
                permission_ids.append(permission_id)
        
        return permission_ids
    
    def _get_readonly_permissions(self) -> List[str]:
        """Get permissions for readonly role."""
        if not self.permission_seeder:
            return []
        
        # Readonly gets only read permissions
        read_permissions = [
            "users.read",
            "roles.read",
            "conversations.read",
            "messages.read",
            "media.download",
            "departments.read",
            "company.read",
            "analytics.read"
        ]
        
        permission_ids = []
        for permission_key in read_permissions:
            permission_id = self.permission_seeder.get_permission_id(permission_key)
            if permission_id:
                permission_ids.append(permission_id)
        
        return permission_ids
    
    async def post_seed(self, database) -> None:
        """Create role name to ID mapping after seeding."""
        collection = database[self.collection_name]
        
        # Get all roles and create name -> ID mapping
        async for role in collection.find({}):
            self.role_map[role["name"]] = str(role["_id"])
        
        logger.info(f"Created role mapping with {len(self.role_map)} roles")
    
    def get_role_id(self, name: str) -> str:
        """
        Get role ID by name.
        
        Args:
            name: Role name
            
        Returns:
            Role ID as string
        """
        return self.role_map.get(name, "")
