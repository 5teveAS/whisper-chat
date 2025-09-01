"""
Tag seeder for creating conversation tags.
"""

from typing import Dict, Any, List
from .base_seeder import BaseSeeder, logger

class TagSeeder(BaseSeeder):
    """Seeder for conversation tags."""
    
    def __init__(self):
        super().__init__()
        self.collection_name = "tags"
        self._prepare_data()
    
    def _prepare_data(self):
        """Prepare tag data with predefined conversation tags."""
        self.data = [
            # Priority Tags
            {
                "name": "High Priority",
                "slug": "high-priority",
                "display_name": "High Priority",
                "description": "Urgent issues requiring immediate attention",
                "category": "priority",
                "color": "#dc2626",  # red-600
                "parent_tag_id": None,
                "child_tags": [],
                "status": "active",
                "is_system_tag": True,
                "is_auto_assignable": True,
                "usage_count": 0,
                "department_ids": [],
                "user_ids": []
            },
            {
                "name": "Medium Priority",
                "slug": "medium-priority",
                "display_name": "Medium Priority",
                "description": "Important issues that need attention soon",
                "category": "priority",
                "color": "#d97706",  # amber-600
                "parent_tag_id": None,
                "child_tags": [],
                "status": "active",
                "is_system_tag": True,
                "is_auto_assignable": True,
                "usage_count": 0,
                "department_ids": [],
                "user_ids": []
            },
            {
                "name": "Low Priority",
                "slug": "low-priority",
                "display_name": "Low Priority",
                "description": "Non-urgent issues that can be addressed later",
                "category": "priority",
                "color": "#059669",  # emerald-600
                "parent_tag_id": None,
                "child_tags": [],
                "status": "active",
                "is_system_tag": True,
                "is_auto_assignable": True,
                "usage_count": 0,
                "department_ids": [],
                "user_ids": []
            },
            
            # Issue Type Tags
            {
                "name": "Technical Support",
                "slug": "technical-support",
                "display_name": "Technical Support",
                "description": "Technical issues and troubleshooting",
                "category": "issue_type",
                "color": "#2563eb",  # blue-600
                "parent_tag_id": None,
                "child_tags": [],
                "status": "active",
                "is_system_tag": True,
                "is_auto_assignable": True,
                "usage_count": 0,
                "department_ids": [],
                "user_ids": []
            },
            {
                "name": "Billing Question",
                "slug": "billing-question",
                "display_name": "Billing Question",
                "description": "Questions about billing and payments",
                "category": "issue_type",
                "color": "#7c3aed",  # violet-600
                "parent_tag_id": None,
                "child_tags": [],
                "status": "active",
                "is_system_tag": True,
                "is_auto_assignable": True,
                "usage_count": 0,
                "department_ids": [],
                "user_ids": []
            },
            {
                "name": "Feature Request",
                "slug": "feature-request",
                "display_name": "Feature Request",
                "description": "Requests for new features or improvements",
                "category": "issue_type",
                "color": "#0d9488",  # teal-600
                "parent_tag_id": None,
                "child_tags": [],
                "status": "active",
                "is_system_tag": True,
                "is_auto_assignable": True,
                "usage_count": 0,
                "department_ids": [],
                "user_ids": []
            },
            {
                "name": "Bug Report",
                "slug": "bug-report",
                "display_name": "Bug Report",
                "description": "Reports of software bugs or issues",
                "category": "issue_type",
                "color": "#dc2626",  # red-600
                "parent_tag_id": None,
                "child_tags": [],
                "status": "active",
                "is_system_tag": True,
                "is_auto_assignable": True,
                "usage_count": 0,
                "department_ids": [],
                "user_ids": []
            },
            
            # Customer Type Tags
            {
                "name": "New Customer",
                "slug": "new-customer",
                "display_name": "New Customer",
                "description": "First-time customers",
                "category": "customer_type",
                "color": "#16a34a",  # green-600
                "parent_tag_id": None,
                "child_tags": [],
                "status": "active",
                "is_system_tag": True,
                "is_auto_assignable": True,
                "usage_count": 0,
                "department_ids": [],
                "user_ids": []
            },
            {
                "name": "Returning Customer",
                "slug": "returning-customer",
                "display_name": "Returning Customer",
                "description": "Existing customers with previous interactions",
                "category": "customer_type",
                "color": "#059669",  # emerald-600
                "parent_tag_id": None,
                "child_tags": [],
                "status": "active",
                "is_system_tag": True,
                "is_auto_assignable": True,
                "usage_count": 0,
                "department_ids": [],
                "user_ids": []
            },
            {
                "name": "VIP Customer",
                "slug": "vip-customer",
                "display_name": "VIP Customer",
                "description": "High-value customers requiring special attention",
                "category": "customer_type",
                "color": "#9333ea",  # purple-600
                "parent_tag_id": None,
                "child_tags": [],
                "status": "active",
                "is_system_tag": True,
                "is_auto_assignable": True,
                "usage_count": 0,
                "department_ids": [],
                "user_ids": []
            },
            
            # Status Tags
            {
                "name": "In Progress",
                "slug": "in-progress",
                "display_name": "In Progress",
                "description": "Issue is being worked on",
                "category": "status",
                "color": "#d97706",  # amber-600
                "parent_tag_id": None,
                "child_tags": [],
                "status": "active",
                "is_system_tag": True,
                "is_auto_assignable": True,
                "usage_count": 0,
                "department_ids": [],
                "user_ids": []
            },
            {
                "name": "Resolved",
                "slug": "resolved",
                "display_name": "Resolved",
                "description": "Issue has been resolved",
                "category": "status",
                "color": "#059669",  # emerald-600
                "parent_tag_id": None,
                "child_tags": [],
                "status": "active",
                "is_system_tag": True,
                "is_auto_assignable": True,
                "usage_count": 0,
                "department_ids": [],
                "user_ids": []
            },
            {
                "name": "Escalated",
                "slug": "escalated",
                "display_name": "Escalated",
                "description": "Issue has been escalated to higher level",
                "category": "status",
                "color": "#dc2626",  # red-600
                "parent_tag_id": None,
                "child_tags": [],
                "status": "active",
                "is_system_tag": True,
                "is_auto_assignable": True,
                "usage_count": 0,
                "department_ids": [],
                "user_ids": []
            },
            {
                "name": "Pending Customer",
                "slug": "pending-customer",
                "display_name": "Pending Customer",
                "description": "Waiting for customer response",
                "category": "status",
                "color": "#6b7280",  # gray-500
                "parent_tag_id": None,
                "child_tags": [],
                "status": "active",
                "is_system_tag": True,
                "is_auto_assignable": True,
                "usage_count": 0,
                "department_ids": [],
                "user_ids": []
            },
            
            # Product Tags
            {
                "name": "Mobile App",
                "slug": "mobile-app",
                "display_name": "Mobile App",
                "description": "Issues related to mobile application",
                "category": "product",
                "color": "#2563eb",  # blue-600
                "parent_tag_id": None,
                "child_tags": [],
                "status": "active",
                "is_system_tag": True,
                "is_auto_assignable": True,
                "usage_count": 0,
                "department_ids": [],
                "user_ids": []
            },
            {
                "name": "Web Platform",
                "slug": "web-platform",
                "display_name": "Web Platform",
                "description": "Issues related to web platform",
                "category": "product",
                "color": "#4f46e5",  # indigo-600
                "parent_tag_id": None,
                "child_tags": [],
                "status": "active",
                "is_system_tag": True,
                "is_auto_assignable": True,
                "usage_count": 0,
                "department_ids": [],
                "user_ids": []
            },
            {
                "name": "API Integration",
                "slug": "api-integration",
                "display_name": "API Integration",
                "description": "Issues related to API integrations",
                "category": "product",
                "color": "#0d9488",  # teal-600
                "parent_tag_id": None,
                "child_tags": [],
                "status": "active",
                "is_system_tag": True,
                "is_auto_assignable": True,
                "usage_count": 0,
                "department_ids": [],
                "user_ids": []
            },
            
            # General Tags
            {
                "name": "Urgent",
                "slug": "urgent",
                "display_name": "Urgent",
                "description": "Requires immediate attention",
                "category": "general",
                "color": "#dc2626",  # red-600
                "parent_tag_id": None,
                "child_tags": [],
                "status": "active",
                "is_system_tag": True,
                "is_auto_assignable": True,
                "usage_count": 0,
                "department_ids": [],
                "user_ids": []
            },
            {
                "name": "Follow Up",
                "slug": "follow-up",
                "display_name": "Follow Up",
                "description": "Needs follow up action",
                "category": "general",
                "color": "#d97706",  # amber-600
                "parent_tag_id": None,
                "child_tags": [],
                "status": "active",
                "is_system_tag": True,
                "is_auto_assignable": True,
                "usage_count": 0,
                "department_ids": [],
                "user_ids": []
            },
            {
                "name": "Documentation",
                "slug": "documentation",
                "display_name": "Documentation",
                "description": "Related to documentation or guides",
                "category": "general",
                "color": "#6b7280",  # gray-500
                "parent_tag_id": None,
                "child_tags": [],
                "status": "active",
                "is_system_tag": True,
                "is_auto_assignable": True,
                "usage_count": 0,
                "department_ids": [],
                "user_ids": []
            },
            {
                "name": "Training",
                "slug": "training",
                "display_name": "Training",
                "description": "Training or onboarding related",
                "category": "general",
                "color": "#0d9488",  # teal-600
                "parent_tag_id": None,
                "child_tags": [],
                "status": "active",
                "is_system_tag": True,
                "is_auto_assignable": True,
                "usage_count": 0,
                "department_ids": [],
                "user_ids": []
            }
        ]
    
    async def post_seed(self, database) -> None:
        """Post-seeding operations for tags."""
        # Log tag creation summary by category
        categories = {}
        for tag in self.data:
            category = tag["category"]
            if category not in categories:
                categories[category] = []
            categories[category].append(tag["name"])
        
        logger.info(f"Created {len(self.data)} tags across {len(categories)} categories:")
        for category, tags in categories.items():
            logger.info(f"  - {category}: {len(tags)} tags")
            for tag in tags:
                logger.info(f"    • {tag}")
