#!/usr/bin/env python3
"""
Database Seeder System for MongoDB with FastAPI.
Follows Laravel-like best practices with migrations and seeders.
"""

import asyncio
import sys
from pathlib import Path
from typing import List, Optional

# Add the app directory to the Python path
sys.path.insert(0, str(Path(__file__).parent.parent))

from app.db.client import database
from app.db.client import database as mongodb_client
from app.core.logger import get_logger
from scripts.seeders.permission_seeder import PermissionSeeder
from scripts.seeders.role_seeder import RoleSeeder
from scripts.seeders.user_seeder import UserSeeder
from scripts.seeders.tag_seeder import TagSeeder

logger = get_logger(__name__)

class DatabaseSeeder:
    """Main database seeder class that manages migrations and seeders."""
    
    def __init__(self):
        self.database = None
        self.collections_to_reset: List[str] = []
    
    async def connect(self):
        """Connect to MongoDB."""
        await mongodb_client.connect()
        self.database = await mongodb_client.get_database()
        logger.info("Connected to MongoDB")
    
    async def disconnect(self):
        """Disconnect from MongoDB."""
        await mongodb_client.disconnect()
        logger.info("Disconnected from MongoDB")
    
    async def reset_collections(self, collections: List[str]):
        """Reset specified collections by dropping and recreating them."""
        self.collections_to_reset = collections
        
        for collection_name in collections:
            try:
                collection = self.database[collection_name]
                await collection.drop()
                logger.info(f"Dropped collection: {collection_name}")
            except Exception as e:
                logger.warning(f"Could not drop collection {collection_name}: {str(e)}")
    
    async def setup_indexes(self):
        """Setup all database indexes."""
        try:
            # The database client automatically creates indexes during connection
            # The _initialize_database method is called during connect()
            logger.info("Database indexes setup completed")
        except Exception as e:
            logger.error(f"Failed to setup indexes: {str(e)}")
            raise
    
    async def run_seeders(self, num_users: int = 0):
        """Run all seeders."""
        # Create seeders
        permission_seeder = PermissionSeeder()
        role_seeder = RoleSeeder()
        user_seeder = UserSeeder(num_users=num_users)
        tag_seeder = TagSeeder()
        
        # Connect seeders for cross-references
        role_seeder.set_permission_seeder(permission_seeder)
        user_seeder.set_role_seeder(role_seeder)
        
        seeders = [
            permission_seeder,
            role_seeder,
            user_seeder,
            tag_seeder,
            # Add more seeders here as needed
            # DepartmentSeeder(),
        ]
        
        total_inserted = 0
        for seeder in seeders:
            try:
                inserted_count = await seeder.run(self.database)
                total_inserted += inserted_count
                logger.info(f"Seeder completed: {seeder.__class__.__name__}")
                
                # Run post-seed operations after data insertion
                await seeder.post_seed(self.database)
                
                # Special handling for RoleSeeder to update permission IDs
                if isinstance(seeder, RoleSeeder):
                    logger.info("Updating permission IDs in roles collection...")
                    await seeder.update_permission_ids(self.database)
                
                # Special handling for UserSeeder to update role IDs
                if isinstance(seeder, UserSeeder):
                    logger.info("Updating role IDs in users collection...")
                    await seeder.update_role_ids(self.database)
                    
            except Exception as e:
                logger.error(f"Seeder failed {seeder.__class__.__name__}: {str(e)}")
                raise
        
        logger.info(f"Total items inserted across all seeders: {total_inserted}")
    
    async def run(self, reset_collections: Optional[List[str]] = None, num_users: int = 0):
        """Main method to run the complete seeding process."""
        try:
            await self.connect()
            
            if reset_collections:
                await self.reset_collections(reset_collections)
            
            await self.setup_indexes()
            await self.run_seeders(num_users=num_users)
            
            logger.info("Database seeding completed successfully!")
            
        except Exception as e:
            logger.error(f"Database seeding failed: {str(e)}")
            raise
        finally:
            await self.disconnect()

async def main():
    """Main function to run the database seeder."""
    import argparse
    
    parser = argparse.ArgumentParser(description="Database Seeder for MongoDB")
    parser.add_argument(
        "--reset", 
        nargs="+",
        help="Reset specific collections (e.g., --reset permissions roles users tags)"
    )
    parser.add_argument(
        "--reset-all", 
        action="store_true",
        help="Reset all collections"
    )
    parser.add_argument(
        "--collections",
        nargs="+",
        default=["permissions", "roles", "users", "tags"],
        help="Collections to reset (default: permissions roles users tags)"
    )
    parser.add_argument(
        "--num-users",
        type=int,
        default=0,
        help="Number of additional users to generate (default: 0)"
    )
    
    args = parser.parse_args()
    
    try:
        seeder = DatabaseSeeder()
        
        if args.reset_all:
            # Reset all collections
            collections_to_reset = ["permissions", "roles", "users", "tags"]
        elif args.reset:
            collections_to_reset = args.reset
        else:
            collections_to_reset = None  # Don't reset by default
        
        await seeder.run(reset_collections=collections_to_reset, num_users=args.num_users)
        
        logger.info("Database seeder completed successfully!")
        
    except KeyboardInterrupt:
        logger.info("Database seeder interrupted by user")
        sys.exit(1)
    except Exception as e:
        logger.error(f"Database seeder failed: {str(e)}", exc_info=True)
        sys.exit(1)

if __name__ == "__main__":
    asyncio.run(main())
