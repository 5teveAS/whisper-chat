"""
Permission seeder for creating system permissions.
"""

from typing import Dict, Any
from .base_seeder import BaseSeeder, logger
from app.db.models.auth.permission import SYSTEM_PERMISSIONS, PermissionCategory, PermissionAction

class PermissionSeeder(BaseSeeder):
    """Seeder for system permissions."""
    
    def __init__(self):
        super().__init__()
        self.collection_name = "permissions"
        self.permission_map: Dict[str, str] = {}  # key -> ObjectId mapping
        self._prepare_data()
    
    def _prepare_data(self):
        """Prepare permission data from system permissions."""
        self.data = []
        
        for permission_data in SYSTEM_PERMISSIONS:
            permission = {
                "key": permission_data["key"],
                "name": permission_data["name"],
                "description": permission_data["description"],
                "category": permission_data["category"],
                "action": permission_data["action"],
                "resource": permission_data["resource"],
                "is_system_permission": True,
                "is_active": True,
                "requires_approval": False,
                "scope": {
                    "department_scoped": False,
                    "self_only": False,
                    "conditions": []
                },
                "role_count": 0
            }
            
            self.data.append(permission)
    
    async def post_seed(self, database) -> None:
        """Create permission key to ID mapping after seeding."""
        collection = database[self.collection_name]
        
        # Get all permissions and create key -> ID mapping
        async for permission in collection.find({}):
            self.permission_map[permission["key"]] = str(permission["_id"])
        
        logger.info(f"Created permission mapping with {len(self.permission_map)} permissions")
    
    def get_permission_id(self, key: str) -> str:
        """
        Get permission ID by key.
        
        Args:
            key: Permission key
            
        Returns:
            Permission ID as string
        """
        return self.permission_map.get(key, "")
    
    def get_permission_ids_by_category(self, category: PermissionCategory) -> list[str]:
        """
        Get all permission IDs for a specific category.
        
        Args:
            category: Permission category
            
        Returns:
            List of permission IDs
        """
        return [
            permission_id for permission_key, permission_id in self.permission_map.items()
            if permission_key.startswith(category.value)
        ]
    
    def get_permission_ids_by_action(self, action: PermissionAction) -> list[str]:
        """
        Get all permission IDs for a specific action.
        
        Args:
            action: Permission action
            
        Returns:
            List of permission IDs
        """
        return [
            permission_id for permission_key, permission_id in self.permission_map.items()
            if permission_key.endswith(f".{action.value}")
        ]
