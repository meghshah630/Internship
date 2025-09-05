from models.database import get_db
from werkzeug.security import generate_password_hash, check_password_hash

class User:
    """User model for handling user-related operations."""
    
    @staticmethod
    def create(username, email, password):
        """Create a new user."""
        db = get_db()
        hashed_password = generate_password_hash(password)
        
        try:
            cursor = db.execute(
                'INSERT INTO users (username, email, password) VALUES (?, ?, ?)',
                (username, email, hashed_password)
            )
            db.commit()
            return cursor.lastrowid
        except Exception as e:
            db.rollback()
            raise e
    
    @staticmethod
    def get_by_id(user_id):
        """Get user by ID."""
        db = get_db()
        return db.execute('SELECT * FROM users WHERE id = ?', (user_id,)).fetchone()
    
    @staticmethod
    def get_by_email(email):
        """Get user by email."""
        db = get_db()
        return db.execute('SELECT * FROM users WHERE email = ?', (email,)).fetchone()
    
    @staticmethod
    def update_profile(user_id, education, skills, interests, location):
        """Update user profile."""
        db = get_db()
        
        try:
            db.execute(
                '''UPDATE users SET 
                   education = ?, 
                   skills = ?, 
                   interests = ?, 
                   location = ? 
                   WHERE id = ?''',
                (education, skills, interests, location, user_id)
            )
            db.commit()
            return True
        except Exception as e:
            db.rollback()
            raise e
    
    @staticmethod
    def update_password(user_id, new_password):
        """Update user password."""
        db = get_db()
        hashed_password = generate_password_hash(new_password)
        
        try:
            db.execute(
                'UPDATE users SET password = ? WHERE id = ?',
                (hashed_password, user_id)
            )
            db.commit()
            return True
        except Exception as e:
            db.rollback()
            raise e
    
    @staticmethod
    def verify_password(user, password):
        """Verify user password."""
        if not user:
            return False
        return check_password_hash(user['password'], password)
    
    @staticmethod
    def get_profile_completion(user):
        """Calculate profile completion percentage."""
        if not user:
            return 0
        
        fields = ['education', 'skills', 'interests', 'location']
        completed = sum(1 for field in fields if user[field])
        
        return (completed / len(fields)) * 100