# Database Seeding Scripts

This directory contains database seeding scripts for the WhatsApp Business API. The seeding system follows Laravel-like best practices with modular seeders and comprehensive database management.

## 🏗️ Architecture

```
scripts/
├── README.md              # This documentation
├── db_seeder.py           # Main seeder runner
└── seeders/               # Individual seeder modules
    ├── __init__.py        # Seeder exports
    ├── base_seeder.py     # Base seeder class
    ├── permission_seeder.py     # Permissions collection seeder
    ├── role_seeder.py     # Roles collection seeder
    ├── user_seeder.py     # Users collection seeder
    └── tag_seeder.py      # Conversation tags collection seeder
```

## 🚀 Quick Start

### Prerequisites

1. **Virtual Environment**: Activate your virtual environment
   ```bash
   source env
   ```

2. **Dependencies**: Ensure required packages are installed
   ```bash
   uv add faker  # For random data generation
   ```

3. **MongoDB**: Ensure MongoDB is running and accessible
4. **Environment Variables**: Verify your `.env` file contains:
   ```env
   MONGODB_URI=mongodb://admin:dev123@localhost:47017/slothland?authSource=admin
   DATABASE_NAME=slothland
   ```

### Basic Usage

```bash
# Seed all collections (default)
python scripts/db_seeder.py

# Reset and seed specific collections
python scripts/db_seeder.py --reset permissions roles users tags

# Reset all collections
python scripts/db_seeder.py --reset-all

# Seed with custom number of users
python scripts/db_seeder.py --num-users 10
```

## 📋 Available Commands

### Main Seeder Commands

| Command | Description | Example |
|---------|-------------|---------|
| `--reset` | Reset specific collections | `--reset permissions roles users tags` |
| `--reset-all` | Reset all collections | `--reset-all` |
| `--collections` | Specify collections to reset | `--collections permissions roles` |
| `--num-users` | Number of additional users to generate | `--num-users 10` |

### Command Examples

```bash
# Seed all collections without resetting (adds to existing data)
python scripts/db_seeder.py

# Reset permissions and roles collections and seed fresh data
python scripts/db_seeder.py --reset permissions roles

# Reset all collections
python scripts/db_seeder.py --reset-all

# Specify custom collections to reset
python scripts/db_seeder.py --collections permissions roles users tags

# Generate additional users
python scripts/db_seeder.py --num-users 5

# Combine reset with custom user count
python scripts/db_seeder.py --reset permissions roles users --num-users 10
```

## 🔧 Seeder System

### Permission Seeder

The `PermissionSeeder` creates all system permissions with the following features:

- **System Permissions**: All predefined permissions from the permission model
- **Granular Access Control**: CRUD operations for all resources
- **Categorized Permissions**: Organized by category (user_management, conversation_management, etc.)
- **Role Assignment Ready**: Permissions are ready to be assigned to roles

#### Permission Categories Include:
- **User Management**: Create, read, update, delete users
- **Role Management**: Manage roles and assign them to users
- **Conversation Management**: Handle conversations, transfers, closures
- **Message Management**: Send, read, delete messages
- **Media Management**: Upload, download, delete media
- **Department Management**: Manage departments
- **Company Settings**: View and update company settings
- **Analytics Reports**: View and export analytics
- **System Administration**: Full system access and audit logs

### Role Seeder

The `RoleSeeder` creates predefined roles with appropriate permissions:

- **Super Admin**: Full system access with all permissions
- **Admin**: Administrative access with most permissions
- **Supervisor**: Management access with team oversight
- **Agent**: Standard agent access for customer service
- **Readonly**: Read-only access for monitoring

#### Role Features:
- **Permission Assignment**: Each role has appropriate permissions assigned
- **Hierarchical Structure**: Roles inherit from parent roles when applicable
- **System Roles**: Marked as system roles for protection
- **Settings Configuration**: Role-specific settings and limits

### User Seeder

The `UserSeeder` creates initial users for the system:

- **Super Admin User**: Full system administrator
- **Employee User**: Regular employee with agent role
- **Additional Users**: Configurable number of additional users (optional)

#### User Features:
- **Secure Passwords**: All passwords are properly hashed using bcrypt
- **Role Assignment**: Users are assigned appropriate roles
- **Realistic Data**: Uses Faker for realistic user information
- **System Integration**: Users are ready for immediate use

### Tag Seeder

The `TagSeeder` creates conversation tags for categorization:

- **Priority Tags**: High, Medium, Low priority tags
- **Issue Type Tags**: Technical Support, Billing, Feature Request, Bug Report
- **Customer Type Tags**: New Customer, Returning Customer, VIP Customer
- **Status Tags**: In Progress, Resolved, Escalated, Pending Customer
- **Product Tags**: Mobile App, Web Platform, API Integration
- **General Tags**: Urgent, Follow Up, Documentation, Training

#### Tag Features:
- **Color Coding**: Each tag has a distinct color for visual identification
- **Categories**: Tags are organized by category for easy management
- **Auto-assignment**: Tags can be auto-assigned based on conversation content
- **Usage Tracking**: Tags track usage count for analytics

### Base Seeder Class

All seeders inherit from `BaseSeeder` which provides:

- **Automatic Timestamps**: Adds `created_at` and `updated_at` fields
- **Error Handling**: Graceful handling of insertion failures
- **Logging**: Comprehensive logging of operations
- **Statistics**: Returns count of successfully inserted items

### Creating New Seeders

1. **Create a new seeder file** in `scripts/seeders/`:
   ```python
   # scripts/seeders/department_seeder.py
   from .base_seeder import BaseSeeder
   
   class DepartmentSeeder(BaseSeeder):
       def __init__(self):
           super().__init__()
           self.collection_name = "departments"
           self.data = [
               {
                   "name": "Customer Support",
                   "description": "Main customer support department",
                   "is_active": True
               }
               # ... more data
           ]
   ```

2. **Register the seeder** in `scripts/seeders/__init__.py`:
   ```python
   from .department_seeder import DepartmentSeeder
   
   __all__ = ["BaseSeeder", "PermissionSeeder", "RoleSeeder", "UserSeeder", "TagSeeder", "DepartmentSeeder"]
   ```

3. **Add to main seeder** in `scripts/db_seeder.py`:
   ```python
   from scripts.seeders import PermissionSeeder, RoleSeeder, UserSeeder, TagSeeder, DepartmentSeeder
   
   seeders = [
       PermissionSeeder(),
       RoleSeeder(),
       UserSeeder(num_users=2),  # Configurable
       TagSeeder(),
       DepartmentSeeder(),
   ]
   ```

### Seeder Best Practices

- **Single Responsibility**: Each seeder handles one collection
- **Data Validation**: Ensure data matches your models
- **Idempotent**: Seeders should be safe to run multiple times
- **Logging**: Use descriptive log messages
- **Error Handling**: Handle failures gracefully

## 📊 Database Operations

### What Happens During Seeding

1. **Connection**: Establishes MongoDB connection
2. **Reset** (if specified): Drops and recreates collections
3. **Indexes**: Sets up database indexes for performance
4. **Seeding**: Inserts data from all registered seeders
5. **Cleanup**: Closes database connections

### Indexes Created

The seeder automatically creates optimized indexes:

- **Text Indexes**: For search functionality
- **Single Field Indexes**: For filtering and sorting
- **Compound Indexes**: For complex queries
- **Performance Indexes**: For common query patterns

## 🛠️ Development Workflow

### Adding New Data

1. **Update existing seeder**:
   ```python
   # In user_seeder.py
   self.data.append({
       "name": "New User",
       "email": "newuser@example.com",
       "password_hash": hash_password("password123"),
       "is_active": True
   })
   ```

2. **Run seeder**:
   ```bash
   python scripts/db_seeder.py --reset users
   ```

### Testing Seeders

```bash
# Test without resetting
python scripts/db_seeder.py

# Test with specific collections
python scripts/db_seeder.py --reset permissions roles users tags

# Test with custom user count
python scripts/db_seeder.py --num-users 5

# Verify data in MongoDB
mongo slothland --eval "db.users.find().pretty()"
mongo slothland --eval "db.roles.find().pretty()"
mongo slothland --eval "db.permissions.find().pretty()"
mongo slothland --eval "db.tags.find().pretty()"
```

## 🔍 Troubleshooting

### Common Issues

1. **Connection Failed**
   ```bash
   # Check MongoDB status
   sudo systemctl status mongod
   
   # Verify connection string
   echo $MONGODB_URI
   ```

2. **Permission Denied**
   ```bash
   # Check MongoDB permissions
   mongo --eval "db.runCommand({connectionStatus: 1})"
   ```

3. **Collection Already Exists**
   ```bash
   # Force reset
   python scripts/db_seeder.py --reset permissions roles users tags
   ```

### Debug Mode

Enable verbose logging by setting environment variable:
```bash
export LOG_LEVEL=DEBUG
python scripts/db_seeder.py
```

## 📈 Performance Considerations

### Large Datasets

For large datasets, consider:

- **Batch Insertions**: Use `insert_many()` instead of individual inserts
- **Index Optimization**: Create indexes after data insertion
- **Memory Management**: Process data in chunks

### Production Usage

- **Backup First**: Always backup before seeding
- **Test Environment**: Test seeders in development first
- **Monitoring**: Monitor database performance during seeding
- **Rollback Plan**: Have a plan to revert changes if needed

## 🔄 Migration Strategy

### Version Control

- **Seeder Versions**: Include version information in seeders
- **Data Migration**: Handle schema changes gracefully
- **Backward Compatibility**: Maintain compatibility with existing data

### Deployment

```bash
# Development
python scripts/db_seeder.py --reset permissions roles users tags

# Staging
python scripts/db_seeder.py --reset-all --num-users 10

# Production (with backup)
mongodump --db slothland
python scripts/db_seeder.py --reset permissions roles users tags --num-users 5
```

## 📚 API Integration

### Testing with API

After seeding, test your API endpoints:

```bash
# Start the API server
python main.py

# Test authentication with seeded users
curl -X POST http://localhost:8000/api/v1/auth/login \
  -H "Content-Type: application/json" \
  -d '{"email":"admin@example.com","password":"admin123"}'

# Test user management endpoints
curl http://localhost:8000/api/v1/auth/users \
  -H "Authorization: Bearer YOUR_TOKEN"

# Test role management
curl http://localhost:8000/api/v1/auth/roles \
  -H "Authorization: Bearer YOUR_TOKEN"

# Test tag management
curl http://localhost:8000/api/v1/whatsapp/tags \
  -H "Authorization: Bearer YOUR_TOKEN"
```

## 📮 Postman Collection

### 1. Login as Super Admin

**Method:** `POST`  
**URL:** `http://localhost:8000/api/v1/auth/login`  
**Headers:** `Content-Type: application/json`

**Body (Raw JSON):**
```json
{
  "email": "admin@example.com",
  "password": "admin123"
}
```

### 2. Login as Employee

**Method:** `POST`  
**URL:** `http://localhost:8000/api/v1/auth/login`  
**Headers:** `Content-Type: application/json`

**Body (Raw JSON):**
```json
{
  "email": "employee@example.com",
  "password": "employee123"
}
```

### 3. Get All Users

**Method:** `GET`  
**URL:** `http://localhost:8000/api/v1/auth/users`  
**Headers:** `Authorization: Bearer YOUR_TOKEN`

### 4. Get All Roles

**Method:** `GET`  
**URL:** `http://localhost:8000/api/v1/auth/roles`  
**Headers:** `Authorization: Bearer YOUR_TOKEN`

### 5. Get All Tags

**Method:** `GET`  
**URL:** `http://localhost:8000/api/v1/whatsapp/tags`  
**Headers:** `Authorization: Bearer YOUR_TOKEN`

## 🤝 Contributing

### Adding New Seeders

1. Follow the naming convention: `{collection_name}_seeder.py`
2. Inherit from `BaseSeeder`
3. Include comprehensive documentation
4. Add tests for your seeder
5. Update this README with new commands

### Code Standards

- **Type Hints**: Use proper type annotations
- **Docstrings**: Include comprehensive documentation
- **Error Handling**: Implement proper error handling
- **Logging**: Use structured logging
- **Testing**: Write tests for your seeders

## 📞 Support

For issues or questions:

1. Check the troubleshooting section
2. Review the logs for error messages
3. Verify your environment configuration
4. Test with a minimal dataset first

---

**Note**: Always backup your database before running seeders in production environments.
