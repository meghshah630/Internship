import os
import re
import uuid
from werkzeug.utils import secure_filename

def allowed_file(filename):
    """
    Check if the file extension is allowed.
    
    Args:
        filename: Name of the file to check
        
    Returns:
        Boolean indicating if the file extension is allowed
    """
    ALLOWED_EXTENSIONS = {'pdf', 'doc', 'docx', 'txt', 'jpg', 'jpeg', 'png'}
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def save_file(file, upload_folder):
    """
    Save an uploaded file with a secure filename.
    
    Args:
        file: File object from request.files
        upload_folder: Folder path to save the file
        
    Returns:
        Path to the saved file relative to the upload folder
    """
    if not os.path.exists(upload_folder):
        os.makedirs(upload_folder)
    
    # Generate a secure filename with a UUID to avoid collisions
    filename = secure_filename(file.filename)
    unique_filename = f"{uuid.uuid4().hex}_{filename}"
    
    file_path = os.path.join(upload_folder, unique_filename)
    file.save(file_path)
    
    # Return the path relative to the upload folder
    return os.path.join(os.path.basename(upload_folder), unique_filename)

def extract_skills_from_text(text):
    """
    Extract potential skills from text using common skill keywords.
    
    Args:
        text: Text to extract skills from
        
    Returns:
        List of extracted skills
    """
    if not text:
        return []
    
    # Common technical skills
    tech_skills = [
        'python', 'java', 'javascript', 'html', 'css', 'react', 'angular', 'vue',
        'node', 'express', 'django', 'flask', 'spring', 'hibernate', 'sql', 'mysql',
        'postgresql', 'mongodb', 'firebase', 'aws', 'azure', 'gcp', 'docker', 'kubernetes',
        'git', 'jenkins', 'ci/cd', 'rest', 'graphql', 'php', 'ruby', 'rails', 'c++', 'c#',
        'swift', 'kotlin', 'android', 'ios', 'flutter', 'react native', 'tensorflow',
        'pytorch', 'scikit-learn', 'pandas', 'numpy', 'data science', 'machine learning',
        'deep learning', 'nlp', 'computer vision', 'ai', 'blockchain', 'solidity', 'web3',
        'unity', 'unreal engine', 'game development', 'ar', 'vr', 'devops', 'linux', 'unix',
        'bash', 'shell', 'powershell', 'networking', 'security', 'penetration testing',
        'ethical hacking', 'cryptography', 'agile', 'scrum', 'kanban', 'jira'
    ]
    
    # Common non-technical skills
    non_tech_skills = [
        'communication', 'teamwork', 'leadership', 'problem solving', 'critical thinking',
        'time management', 'project management', 'analytical', 'creativity', 'attention to detail',
        'organization', 'adaptability', 'flexibility', 'interpersonal', 'presentation',
        'public speaking', 'writing', 'research', 'customer service', 'negotiation',
        'conflict resolution', 'decision making', 'planning', 'strategic thinking',
        'mentoring', 'coaching', 'training', 'multitasking', 'prioritization'
    ]
    
    # Combine all skills
    all_skills = tech_skills + non_tech_skills
    
    # Convert text to lowercase for case-insensitive matching
    text_lower = text.lower()
    
    # Extract skills that appear in the text
    extracted_skills = []
    for skill in all_skills:
        # Use word boundary to match whole words only
        pattern = r'\b' + re.escape(skill) + r'\b'
        if re.search(pattern, text_lower):
            extracted_skills.append(skill)
    
    return extracted_skills

def calculate_profile_strength(user):
    """
    Calculate the profile strength percentage based on completeness.
    
    Args:
        user: User dictionary containing profile information
        
    Returns:
        Integer percentage of profile strength (0-100)
    """
    if not user:
        return 0
    
    # Define profile fields and their weights
    fields = {
        'username': 10,
        'email': 10,
        'education': 20,
        'skills': 25,
        'interests': 20,
        'location': 15
    }
    
    # Calculate score based on field completion
    score = 0
    for field, weight in fields.items():
        if field in user and user[field]:
            score += weight
    
    return score

def format_date(date_str):
    """
    Format a date string for display.
    
    Args:
        date_str: Date string in format 'YYYY-MM-DD'
        
    Returns:
        Formatted date string (e.g., 'September 15, 2025')
    """
    if not date_str or len(date_str) < 10:
        return date_str
    
    try:
        year = date_str[:4]
        month = int(date_str[5:7])
        day = int(date_str[8:10])
        
        months = [
            'January', 'February', 'March', 'April', 'May', 'June',
            'July', 'August', 'September', 'October', 'November', 'December'
        ]
        
        return f"{months[month-1]} {day}, {year}"
    except:
        return date_str

def get_time_remaining(deadline):
    """
    Calculate time remaining until deadline.
    
    Args:
        deadline: Deadline date string in format 'YYYY-MM-DD'
        
    Returns:
        String describing time remaining (e.g., '5 days left')
    """
    from datetime import datetime
    
    if not deadline or len(deadline) < 10:
        return "Deadline not specified"
    
    try:
        deadline_date = datetime.strptime(deadline[:10], '%Y-%m-%d')
        today = datetime.now()
        
        # Calculate days remaining
        days_remaining = (deadline_date - today).days
        
        if days_remaining < 0:
            return "Expired"
        elif days_remaining == 0:
            return "Last day to apply"
        elif days_remaining == 1:
            return "1 day left"
        elif days_remaining <= 7:
            return f"{days_remaining} days left"
        elif days_remaining <= 30:
            weeks = days_remaining // 7
            return f"{weeks} {'week' if weeks == 1 else 'weeks'} left"
        else:
            months = days_remaining // 30
            return f"{months} {'month' if months == 1 else 'months'} left"
    except:
        return "Check deadline"