from enum import Enum

class Collections(str, Enum):
    USERS = "users"
    POSTS = "posts"
    CAMPAIGNS = "campaigns"
    TRANSACTIONS = "transactions"
    NOTIFICATIONS = "notifications"

class UserRole(str, Enum):
    ADMIN = "admin"
    USER = "user"
    MODERATOR = "moderator"

class Status(str, Enum):
    ACTIVE = "active"
    INACTIVE = "inactive"
    BLOCKED = "blocked"
