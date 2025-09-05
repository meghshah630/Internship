import requests
import json
import os
from datetime import datetime, timedelta

# Cache for external internships to reduce API calls
_internship_cache = {
    'data': [],
    'last_updated': None
}

def fetch_external_internships():
    """
    Fetch internships from external API (RapidAPI).
    
    Returns:
        List of internship dictionaries from external source
    """
    global _internship_cache
    
    # Check if cache is valid (less than 1 hour old)
    if (_internship_cache['last_updated'] and 
        datetime.now() - _internship_cache['last_updated'] < timedelta(hours=1) and
        _internship_cache['data']):
        return _internship_cache['data']
    
    # In a real application, you would use your actual RapidAPI key
    # For this prototype, we'll simulate the API response
    try:
        # Simulated API call - in a real app, you would make an actual API request
        # url = "https://internships-api.p.rapidapi.com/v1/internships"
        # headers = {
        #     "X-RapidAPI-Key": os.environ.get("RAPIDAPI_KEY", "your_api_key"),
        #     "X-RapidAPI-Host": "internships-api.p.rapidapi.com"
        # }
        # response = requests.get(url, headers=headers)
        # data = response.json()
        
        # Simulated response data
        data = simulate_external_internships()
        
        # Process and format the data
        internships = []
        for item in data:
            internship = {
                'id': f"ext_{item['id']}",
                'title': item['title'],
                'company': item['company'],
                'location': item['location'],
                'description': item['description'],
                'requirements': item.get('requirements', ''),
                'stipend': item.get('compensation', 'Not specified'),
                'duration': item.get('duration', 'Not specified'),
                'deadline': item.get('deadline', 'Not specified'),
                'sector': item.get('category', 'Other'),
                'skills_required': ', '.join(item.get('skills', [])),
                'education_required': item.get('education', 'Not specified'),
                'is_external': 1,
                'external_id': item['id'],
                'external_url': item.get('url', ''),
                'created_at': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            }
            internships.append(internship)
        
        # Update cache
        _internship_cache['data'] = internships
        _internship_cache['last_updated'] = datetime.now()
        
        return internships
    
    except Exception as e:
        print(f"Error fetching external internships: {e}")
        # Return empty list or cached data if available
        return _internship_cache['data'] if _internship_cache['data'] else []

def simulate_external_internships():
    """
    Simulate external API response for internships.
    
    In a real application, this would be replaced with actual API calls.
    """
    return [
        {
            "id": "ext001",
            "title": "Data Science Intern",
            "company": "DataMinds",
            "location": "Remote, India",
            "description": "Join our data science team to work on real-world machine learning projects. You'll gain experience in data preprocessing, model development, and deployment.",
            "requirements": "Python, pandas, scikit-learn, basic statistics knowledge",
            "compensation": "₹20,000 - ₹25,000 per month",
            "duration": "6 months",
            "deadline": "2025-10-30",
            "category": "Data Science",
            "skills": ["Python", "Machine Learning", "Data Analysis", "Statistics"],
            "education": "B.Tech/B.E./M.Tech in Computer Science, Statistics, or Mathematics",
            "url": "https://example.com/internships/data-science"
        },
        {
            "id": "ext002",
            "title": "Frontend Development Intern",
            "company": "WebCraft Solutions",
            "location": "Bangalore, Karnataka",
            "description": "Develop responsive and user-friendly web interfaces using modern frontend technologies. Work closely with designers and backend developers.",
            "requirements": "HTML, CSS, JavaScript, React knowledge preferred",
            "compensation": "₹15,000 - ₹20,000 per month",
            "duration": "3 months",
            "deadline": "2025-10-15",
            "category": "Web Development",
            "skills": ["HTML", "CSS", "JavaScript", "React"],
            "education": "B.Tech/B.E. in Computer Science or related field",
            "url": "https://example.com/internships/frontend-dev"
        },
        {
            "id": "ext003",
            "title": "Digital Marketing Intern",
            "company": "GrowthHackers",
            "location": "Mumbai, Maharashtra",
            "description": "Learn and implement digital marketing strategies including SEO, SEM, social media marketing, and content marketing.",
            "requirements": "Basic marketing knowledge, social media familiarity, analytical mindset",
            "compensation": "₹12,000 - ₹18,000 per month",
            "duration": "4 months",
            "deadline": "2025-09-30",
            "category": "Digital Marketing",
            "skills": ["SEO", "Social Media Marketing", "Content Creation", "Analytics"],
            "education": "Bachelor's degree in Marketing or related field",
            "url": "https://example.com/internships/digital-marketing"
        },
        {
            "id": "ext004",
            "title": "Machine Learning Research Intern",
            "company": "AI Innovations",
            "location": "Hyderabad, Telangana",
            "description": "Contribute to cutting-edge research in machine learning and artificial intelligence. Work on research papers and prototype development.",
            "requirements": "Strong mathematics background, Python programming, ML frameworks experience",
            "compensation": "₹25,000 - ₹30,000 per month",
            "duration": "6 months",
            "deadline": "2025-10-20",
            "category": "Artificial Intelligence",
            "skills": ["Python", "TensorFlow", "PyTorch", "Research Methodology"],
            "education": "M.Tech/MS/PhD in Computer Science, AI, or related field",
            "url": "https://example.com/internships/ml-research"
        },
        {
            "id": "ext005",
            "title": "Product Management Intern",
            "company": "ProductLabs",
            "location": "Pune, Maharashtra",
            "description": "Learn product management methodologies and assist in product development lifecycle from ideation to launch.",
            "requirements": "Analytical thinking, basic understanding of software development, good communication skills",
            "compensation": "₹18,000 - ₹22,000 per month",
            "duration": "4 months",
            "deadline": "2025-10-10",
            "category": "Product Management",
            "skills": ["Product Strategy", "User Research", "Agile Methodologies", "Data Analysis"],
            "education": "Bachelor's or Master's degree in Business, Engineering, or related field",
            "url": "https://example.com/internships/product-management"
        },
        {
            "id": "ext006",
            "title": "Blockchain Development Intern",
            "company": "ChainTech",
            "location": "Gurgaon, Haryana",
            "description": "Work on blockchain-based applications and smart contracts. Learn about decentralized technologies and their applications.",
            "requirements": "JavaScript, basic understanding of blockchain concepts, interest in cryptocurrency",
            "compensation": "₹20,000 - ₹25,000 per month",
            "duration": "5 months",
            "deadline": "2025-10-25",
            "category": "Blockchain",
            "skills": ["JavaScript", "Solidity", "Web3.js", "Ethereum"],
            "education": "B.Tech/B.E. in Computer Science or related field",
            "url": "https://example.com/internships/blockchain-dev"
        },
        {
            "id": "ext007",
            "title": "Content Writing Intern",
            "company": "ContentFirst",
            "location": "Remote, India",
            "description": "Create engaging content for blogs, social media, and websites. Develop your writing skills and learn about SEO content creation.",
            "requirements": "Excellent writing skills, creativity, basic SEO knowledge",
            "compensation": "₹10,000 - ₹15,000 per month",
            "duration": "3 months",
            "deadline": "2025-09-25",
            "category": "Content Creation",
            "skills": ["Content Writing", "SEO", "Copywriting", "Research"],
            "education": "Bachelor's degree in English, Journalism, or related field",
            "url": "https://example.com/internships/content-writing"
        },
        {
            "id": "ext008",
            "title": "UX/UI Design Intern",
            "company": "DesignHub",
            "location": "Chennai, Tamil Nadu",
            "description": "Design user interfaces for web and mobile applications. Learn about user research, wireframing, prototyping, and usability testing.",
            "requirements": "Basic design skills, familiarity with design tools, understanding of user-centered design",
            "compensation": "₹15,000 - ₹20,000 per month",
            "duration": "4 months",
            "deadline": "2025-10-05",
            "category": "Design",
            "skills": ["Figma", "Adobe XD", "User Research", "Prototyping"],
            "education": "Bachelor's degree in Design, HCI, or related field",
            "url": "https://example.com/internships/ux-ui-design"
        },
        {
            "id": "ext009",
            "title": "IoT Development Intern",
            "company": "ConnectedTech",
            "location": "Ahmedabad, Gujarat",
            "description": "Work on Internet of Things (IoT) projects involving sensors, microcontrollers, and cloud connectivity. Develop solutions for smart homes and industrial applications.",
            "requirements": "Basic electronics knowledge, programming skills, interest in IoT",
            "compensation": "₹15,000 - ₹20,000 per month",
            "duration": "6 months",
            "deadline": "2025-10-15",
            "category": "IoT",
            "skills": ["Arduino", "Raspberry Pi", "Python", "Embedded Systems"],
            "education": "B.Tech/B.E. in Electronics, Computer Science, or related field",
            "url": "https://example.com/internships/iot-development"
        },
        {
            "id": "ext010",
            "title": "Business Analytics Intern",
            "company": "InsightAnalytics",
            "location": "Kolkata, West Bengal",
            "description": "Analyze business data to provide actionable insights. Work with data visualization tools and learn about business intelligence.",
            "requirements": "Excel proficiency, basic SQL knowledge, analytical mindset",
            "compensation": "₹15,000 - ₹18,000 per month",
            "duration": "4 months",
            "deadline": "2025-09-30",
            "category": "Business Analytics",
            "skills": ["Excel", "SQL", "Power BI", "Data Visualization"],
            "education": "Bachelor's degree in Business, Statistics, Economics, or related field",
            "url": "https://example.com/internships/business-analytics"
        }
    ]