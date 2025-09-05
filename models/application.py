from models.database import get_db
from datetime import datetime

class Application:
    """Application model for handling internship application operations."""
    
    @staticmethod
    def create(user_id, internship_id, cover_letter=None, resume_path=None):
        """Create a new application."""
        db = get_db()
        
        # Check if application already exists
        existing = db.execute(
            'SELECT id FROM applications WHERE user_id = ? AND internship_id = ?',
            (user_id, internship_id)
        ).fetchone()
        
        if existing:
            return existing['id']
        
        try:
            cursor = db.execute(
                '''INSERT INTO applications 
                   (user_id, internship_id, cover_letter, resume_path, status, applied_date) 
                   VALUES (?, ?, ?, ?, ?, ?)''',
                (user_id, internship_id, cover_letter, resume_path, 'Applied', datetime.now().strftime('%Y-%m-%d %H:%M:%S'))
            )
            db.commit()
            return cursor.lastrowid
        except Exception as e:
            db.rollback()
            raise e
    
    @staticmethod
    def get_by_id(application_id):
        """Get application by ID."""
        db = get_db()
        return db.execute('SELECT * FROM applications WHERE id = ?', (application_id,)).fetchone()
    
    @staticmethod
    def get_by_user(user_id):
        """Get all applications for a user."""
        db = get_db()
        return db.execute(
            '''SELECT a.*, i.title, i.company, i.location 
               FROM applications a
               JOIN internships i ON a.internship_id = i.id
               WHERE a.user_id = ?
               ORDER BY a.applied_date DESC''',
            (user_id,)
        ).fetchall()
    
    @staticmethod
    def get_by_internship(internship_id):
        """Get all applications for an internship."""
        db = get_db()
        return db.execute(
            '''SELECT a.*, u.username, u.email 
               FROM applications a
               JOIN users u ON a.user_id = u.id
               WHERE a.internship_id = ?
               ORDER BY a.applied_date DESC''',
            (internship_id,)
        ).fetchall()
    
    @staticmethod
    def update_status(application_id, status):
        """Update application status."""
        db = get_db()
        
        try:
            db.execute(
                '''UPDATE applications SET 
                   status = ?, 
                   last_updated = ? 
                   WHERE id = ?''',
                (status, datetime.now().strftime('%Y-%m-%d %H:%M:%S'), application_id)
            )
            db.commit()
            return True
        except Exception as e:
            db.rollback()
            raise e
    
    @staticmethod
    def delete(application_id):
        """Delete an application."""
        db = get_db()
        
        try:
            db.execute('DELETE FROM applications WHERE id = ?', (application_id,))
            db.commit()
            return True
        except Exception as e:
            db.rollback()
            raise e
    
    @staticmethod
    def get_status_counts(user_id):
        """Get counts of applications by status for a user."""
        db = get_db()
        return db.execute(
            '''SELECT status, COUNT(*) as count 
               FROM applications 
               WHERE user_id = ? 
               GROUP BY status''',
            (user_id,)
        ).fetchall()
    
    @staticmethod
    def has_applied(user_id, internship_id):
        """Check if a user has already applied for an internship."""
        db = get_db()
        result = db.execute(
            'SELECT id FROM applications WHERE user_id = ? AND internship_id = ?',
            (user_id, internship_id)
        ).fetchone()
        
        return result is not None