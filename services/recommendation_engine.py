import re
from collections import Counter

class RecommendationEngine:
    """
    Recommendation engine for suggesting internships based on user profile.
    
    This engine uses a heuristic approach to match internships with user profiles
    based on skills, interests, education, and location preferences.
    """
    
    def __init__(self):
        # Weights for different matching criteria
        self.weights = {
            'skills': 0.4,
            'interests': 0.3,
            'location': 0.2,
            'education': 0.1
        }
    
    def get_recommendations(self, user, internships, limit=5):
        """
        Get personalized internship recommendations for a user.
        
        Args:
            user: User dictionary containing profile information
            internships: List of internship dictionaries
            limit: Maximum number of recommendations to return
            
        Returns:
            List of (internship, score) tuples, sorted by score in descending order
        """
        if not user or not internships:
            return []
        
        # Extract user profile information
        user_skills = self._tokenize(user.get('skills', ''))
        user_interests = self._tokenize(user.get('interests', ''))
        user_location = user.get('location', '').lower()
        user_education = user.get('education', '').lower()
        
        # Calculate scores for each internship
        scored_internships = []
        
        for internship in internships:
            # Calculate match scores for each criterion
            skills_score = self._calculate_skills_match(user_skills, internship)
            interests_score = self._calculate_interests_match(user_interests, internship)
            location_score = self._calculate_location_match(user_location, internship)
            education_score = self._calculate_education_match(user_education, internship)
            
            # Calculate weighted total score
            total_score = (
                skills_score * self.weights['skills'] +
                interests_score * self.weights['interests'] +
                location_score * self.weights['location'] +
                education_score * self.weights['education']
            )
            
            # Add match reason to internship
            match_reasons = []
            if skills_score > 0.6:
                match_reasons.append("Skills match")
            if interests_score > 0.6:
                match_reasons.append("Sector interest match")
            if location_score > 0.8:
                match_reasons.append("Location preference match")
            if education_score > 0.7:
                match_reasons.append("Education requirements match")
            
            if not match_reasons:
                match_reasons.append("General match based on your profile")
            
            # Create a copy of the internship with the match reason
            internship_copy = dict(internship)
            internship_copy['match_reason'] = ", ".join(match_reasons)
            internship_copy['match_score'] = round(total_score * 100)
            
            scored_internships.append((internship_copy, total_score))
        
        # Sort by score in descending order
        scored_internships.sort(key=lambda x: x[1], reverse=True)
        
        # Return top recommendations
        return scored_internships[:limit]
    
    def _tokenize(self, text):
        """Convert text to lowercase tokens and remove punctuation."""
        if not text:
            return []
        
        # Convert to lowercase and split by common separators
        tokens = re.split(r'[,;.\s]+', text.lower())
        
        # Remove empty tokens
        return [token for token in tokens if token]
    
    def _calculate_skills_match(self, user_skills, internship):
        """Calculate match score between user skills and internship required skills."""
        if not user_skills:
            return 0.0
        
        internship_skills = self._tokenize(internship.get('skills_required', ''))
        if not internship_skills:
            internship_skills = self._tokenize(internship.get('requirements', ''))
        
        if not internship_skills:
            return 0.5  # Neutral score if no skills specified
        
        # Count matching skills
        matching_skills = sum(1 for skill in user_skills if any(
            self._fuzzy_match(skill, req_skill) for req_skill in internship_skills
        ))
        
        # Calculate score based on proportion of matching skills
        if matching_skills > 0:
            return min(1.0, matching_skills / max(3, len(internship_skills) * 0.7))
        else:
            return 0.0
    
    def _calculate_interests_match(self, user_interests, internship):
        """Calculate match score between user interests and internship sector."""
        if not user_interests:
            return 0.5  # Neutral score if no interests specified
        
        internship_sector = internship.get('sector', '').lower()
        if not internship_sector:
            return 0.5  # Neutral score if no sector specified
        
        # Check if any user interest matches the internship sector
        sector_match = any(
            self._fuzzy_match(interest, internship_sector) 
            for interest in user_interests
        )
        
        # Also check description for interest matches
        description_matches = sum(1 for interest in user_interests if 
            interest in internship.get('description', '').lower())
        
        # Calculate score
        if sector_match:
            return 1.0
        elif description_matches > 0:
            return min(0.8, 0.4 + (description_matches * 0.1))
        else:
            return 0.2
    
    def _calculate_location_match(self, user_location, internship):
        """Calculate match score based on location preference."""
        if not user_location:
            return 0.5  # Neutral score if no location preference
        
        internship_location = internship.get('location', '').lower()
        if not internship_location:
            return 0.5  # Neutral score if no location specified
        
        # Extract city and state from locations
        user_city, user_state = self._extract_location_parts(user_location)
        internship_city, internship_state = self._extract_location_parts(internship_location)
        
        # Calculate score based on location match
        if user_city and internship_city and self._fuzzy_match(user_city, internship_city):
            return 1.0  # Exact city match
        elif user_state and internship_state and self._fuzzy_match(user_state, internship_state):
            return 0.8  # State match
        elif "remote" in internship_location:
            return 0.7  # Remote internships are generally good matches
        else:
            return 0.3  # No location match
    
    def _calculate_education_match(self, user_education, internship):
        """Calculate match score based on education requirements."""
        if not user_education:
            return 0.5  # Neutral score if no education specified
        
        education_required = internship.get('education_required', '').lower()
        if not education_required:
            return 0.7  # Slightly positive if no specific education required
        
        # Extract degree level and field
        user_degree, user_field = self._extract_education_parts(user_education)
        required_degree, required_field = self._extract_education_parts(education_required)
        
        # Calculate score based on education match
        if user_degree and required_degree and self._fuzzy_match(user_degree, required_degree):
            if user_field and required_field and self._fuzzy_match(user_field, required_field):
                return 1.0  # Perfect match (degree and field)
            elif not required_field or "related" in education_required:
                return 0.9  # Degree matches, field is flexible
            else:
                return 0.7  # Degree matches but field doesn't
        elif not required_degree or "any" in education_required:
            return 0.8  # No specific degree required
        else:
            return 0.4  # No match
    
    def _extract_location_parts(self, location):
        """Extract city and state from location string."""
        if not location:
            return None, None
        
        # Handle common formats like "City, State" or "City"
        parts = location.split(',')
        city = parts[0].strip() if parts else None
        state = parts[1].strip() if len(parts) > 1 else None
        
        return city, state
    
    def _extract_education_parts(self, education):
        """Extract degree level and field from education string."""
        if not education:
            return None, None
        
        # Common degree patterns
        degree_patterns = [
            r'b\.?tech', r'b\.?e', r'm\.?tech', r'm\.?e', 
            r'bba', r'mba', r'b\.?sc', r'm\.?sc', r'b\.?com', r'm\.?com',
            r'bachelor', r'master', r'phd', r'doctorate'
        ]
        
        # Common field patterns
        field_patterns = [
            r'computer', r'it', r'information technology',
            r'electrical', r'electronic', r'mechanical', r'civil',
            r'finance', r'marketing', r'hr', r'human resource',
            r'design', r'engineering', r'science', r'commerce',
            r'management', r'business', r'data', r'analytics'
        ]
        
        # Find degree match
        degree = None
        for pattern in degree_patterns:
            if re.search(pattern, education):
                degree = pattern
                break
        
        # Find field match
        field = None
        for pattern in field_patterns:
            if re.search(pattern, education):
                field = pattern
                break
        
        return degree, field
    
    def _fuzzy_match(self, str1, str2):
        """Simple fuzzy matching between two strings."""
        if not str1 or not str2:
            return False
        
        # Direct substring match
        if str1 in str2 or str2 in str1:
            return True
        
        # Check for common abbreviations
        if len(str1) <= 3 and str1.upper() == str1:
            # It's likely an abbreviation, check if it matches initials
            words = str2.split()
            if len(words) >= len(str1):
                initials = ''.join(word[0].upper() for word in words[:len(str1)])
                if str1.upper() == initials:
                    return True
        
        # Check for common variations
        variations = {
            'javascript': ['js'],
            'python': ['py'],
            'react': ['reactjs', 'react.js'],
            'node': ['nodejs', 'node.js'],
            'machine learning': ['ml'],
            'artificial intelligence': ['ai'],
            'user interface': ['ui'],
            'user experience': ['ux'],
            'computer science': ['cs', 'cse'],
            'information technology': ['it'],
            'bachelor': ['b.', 'b.tech', 'b.e', 'b.sc', 'btech', 'be'],
            'master': ['m.', 'm.tech', 'm.e', 'm.sc', 'mtech', 'me'],
            'management': ['mgmt'],
            'business administration': ['bba', 'mba'],
            'human resources': ['hr'],
            'marketing': ['mktg'],
            'finance': ['fin'],
            'operations': ['ops'],
            'bangalore': ['bengaluru'],
            'mumbai': ['bombay'],
            'chennai': ['madras'],
            'kolkata': ['calcutta'],
            'delhi': ['new delhi', 'ncr'],
            'remote': ['work from home', 'wfh'],
            'software development': ['sde', 'software engineering', 'coding'],
            'data science': ['data analytics', 'analytics', 'data engineering'],
            'full stack': ['fullstack', 'full-stack'],
            'front end': ['frontend', 'front-end'],
            'back end': ['backend', 'back-end']
        }
        
        # Check if str1 is a variation of str2 or vice versa
        for key, values in variations.items():
            if str1.lower() == key and any(val in str2.lower() for val in values):
                return True
            if str2.lower() == key and any(val in str1.lower() for val in values):
                return True
            if str1.lower() in values and str2.lower() == key:
                return True
            if str2.lower() in values and str1.lower() == key:
                return True
        
        return False

    def advanced_recommendation(self, user, internships, limit=5):
        """
        Advanced recommendation using NLP techniques (placeholder for future implementation).
        
        This method is a placeholder for implementing more sophisticated recommendation
        algorithms using NLP techniques like BERT embeddings for semantic matching.
        
        Currently falls back to the basic heuristic approach.
        """
        # Placeholder for future implementation of advanced NLP-based recommendations
        # For now, fall back to the basic heuristic approach
        return self.get_recommendations(user, internships, limit)