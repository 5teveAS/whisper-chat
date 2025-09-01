"""
Base seeder class for all database seeders.
Provides common functionality for seeding MongoDB collections.
"""

from typing import List, Dict, Any, Optional
from datetime import datetime, timezone
from bson import ObjectId
from app.core.logger import get_logger

logger = get_logger(__name__)

class BaseSeeder:
    """Base class for all database seeders."""
    
    def __init__(self):
        self.collection_name: str = ""
        self.data: List[Dict[str, Any]] = []
        self.inserted_ids: List[ObjectId] = []
    
    async def post_seed(self, database) -> None:
        """
        Post-seeding operations. Override in subclasses if needed.
        
        Args:
            database: MongoDB database instance
        """
        pass
    
    async def run(self, database) -> int:
        """
        Run the seeder to insert data into the database.
        
        Args:
            database: MongoDB database instance
            
        Returns:
            Number of successfully inserted items
        """
        if not self.collection_name:
            raise ValueError("Collection name must be set")
        
        if not self.data:
            logger.warning(f"No data to seed for collection: {self.collection_name}")
            return 0
        
        collection = database[self.collection_name]
        inserted_count = 0
        
        try:
            # Add timestamps to all data
            for item in self.data:
                if "created_at" not in item:
                    item["created_at"] = datetime.now(timezone.utc)
                if "updated_at" not in item:
                    item["updated_at"] = datetime.now(timezone.utc)
            
            # Insert data
            result = await collection.insert_many(self.data)
            inserted_count = len(result.inserted_ids)
            self.inserted_ids = result.inserted_ids
            
            logger.info(f"✅ Seeded {inserted_count} items into {self.collection_name}")
            
        except Exception as e:
            logger.error(f"❌ Failed to seed {self.collection_name}: {str(e)}")
            raise
        
        return inserted_count
    
    def add_timestamps(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Add timestamps to data if not present.
        
        Args:
            data: Data dictionary
            
        Returns:
            Data with timestamps added
        """
        if "created_at" not in data:
            data["created_at"] = datetime.now(timezone.utc)
        if "updated_at" not in data:
            data["updated_at"] = datetime.now(timezone.utc)
        return data
    
    def generate_object_id(self) -> ObjectId:
        """
        Generate a new ObjectId for references.
        
        Returns:
            New ObjectId
        """
        return ObjectId()
