from models.database import get_db
import json

class Internship:
    """Internship model for handling internship-related operations."""
    
    @staticmethod
    def get_all():
        """Get all internships."""
        db = get_db()
        return db.execute('SELECT * FROM internships ORDER BY created_at DESC').fetchall()
    
    @staticmethod
    def get_by_id(internship_id):
        """Get internship by ID."""
        db = get_db()
        return db.execute('SELECT * FROM internships WHERE id = ?', (internship_id,)).fetchone()
    
    @staticmethod
    def get_by_sector(sector):
        """Get internships by sector."""
        db = get_db()
        return db.execute('SELECT * FROM internships WHERE sector = ?', (sector,)).fetchall()
    
    @staticmethod
    def get_by_location(location):
        """Get internships by location."""
        db = get_db()
        # Use LIKE for partial matching
        location_pattern = f'%{location}%'
        return db.execute('SELECT * FROM internships WHERE location LIKE ?', (location_pattern,)).fetchall()
    
    @staticmethod
    def search(query):
        """Search internships by title, company, or description."""
        db = get_db()
        query_pattern = f'%{query}%'
        return db.execute(
            '''SELECT * FROM internships 
               WHERE title LIKE ? 
               OR company LIKE ? 
               OR description LIKE ?
               OR location LIKE ?
               OR sector LIKE ?''',
            (query_pattern, query_pattern, query_pattern, query_pattern, query_pattern)
        ).fetchall()
    
    @staticmethod
    def create(title, company, location, description, requirements, stipend, duration, deadline, sector, skills_required, education_required, is_external=0, external_id=None, external_url=None):
        """Create a new internship."""
        db = get_db()
        
        try:
            cursor = db.execute(
                '''INSERT INTO internships 
                   (title, company, location, description, requirements, stipend, duration, deadline, sector, skills_required, education_required, is_external, external_id, external_url) 
                   VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)''',
                (title, company, location, description, requirements, stipend, duration, deadline, sector, skills_required, education_required, is_external, external_id, external_url)
            )
            db.commit()
            return cursor.lastrowid
        except Exception as e:
            db.rollback()
            raise e
    
    @staticmethod
    def update(internship_id, title, company, location, description, requirements, stipend, duration, deadline, sector, skills_required, education_required):
        """Update an existing internship."""
        db = get_db()
        
        try:
            db.execute(
                '''UPDATE internships SET 
                   title = ?, 
                   company = ?, 
                   location = ?, 
                   description = ?, 
                   requirements = ?, 
                   stipend = ?, 
                   duration = ?, 
                   deadline = ?, 
                   sector = ?, 
                   skills_required = ?, 
                   education_required = ? 
                   WHERE id = ?''',
                (title, company, location, description, requirements, stipend, duration, deadline, sector, skills_required, education_required, internship_id)
            )
            db.commit()
            return True
        except Exception as e:
            db.rollback()
            raise e
    
    @staticmethod
    def delete(internship_id):
        """Delete an internship."""
        db = get_db()
        
        try:
            db.execute('DELETE FROM internships WHERE id = ?', (internship_id,))
            db.commit()
            return True
        except Exception as e:
            db.rollback()
            raise e
    
    @staticmethod
    def get_sectors():
        """Get all unique sectors."""
        db = get_db()
        sectors = db.execute('SELECT DISTINCT sector FROM internships').fetchall()
        return [sector['sector'] for sector in sectors if sector['sector']]
    
    @staticmethod
    def get_locations():
        """Get all unique locations."""
        db = get_db()
        locations = db.execute('SELECT DISTINCT location FROM internships').fetchall()
        return [location['location'] for location in locations if location['location']]
    
    @staticmethod
    def save_external_internship(data):
        """Save an external internship to the database."""
        db = get_db()
        
        # Check if internship already exists by external_id
        existing = db.execute(
            'SELECT id FROM internships WHERE external_id = ? AND is_external = 1',
            (data.get('id'),)
        ).fetchone()
        
        if existing:
            return existing['id']
        
        # Extract fields from external data
        title = data.get('title', 'Unknown Title')
        company = data.get('company', 'Unknown Company')
        location = data.get('location', 'Remote')
        description = data.get('description', '')
        requirements = data.get('requirements', '')
        stipend = data.get('compensation', 'Not specified')
        duration = data.get('duration', 'Not specified')
        deadline = data.get('deadline', 'Not specified')
        sector = data.get('category', 'Other')
        skills_required = ', '.join(data.get('skills', []))
        education_required = data.get('education', 'Not specified')
        external_id = data.get('id', '')
        external_url = data.get('url', '')
        
        try:
            cursor = db.execute(
                '''INSERT INTO internships 
                   (title, company, location, description, requirements, stipend, duration, deadline, sector, skills_required, education_required, is_external, external_id, external_url) 
                   VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, 1, ?, ?)''',
                (title, company, location, description, requirements, stipend, duration, deadline, sector, skills_required, education_required, external_id, external_url)
            )
            db.commit()
            return cursor.lastrowid
        except Exception as e:
            db.rollback()
            print(f"Error saving external internship: {e}")
            return None