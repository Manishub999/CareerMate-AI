import re
import logging
from typing import Dict, Any, List

# Setup module-level logging
logger = logging.getLogger("careermate.tools.resume_analyzer")
logging.basicConfig(level=logging.INFO)

def analyze_resume(resume_text: str, target_role: str) -> Dict[str, Any]:
    """Analyzes a resume's text against a target placement role, calculating an ATS score and feedback.
    
    Args:
        resume_text: The raw text of the candidate's resume.
        target_role: The target placement career track.
        
    Returns:
        A dictionary containing:
            - ats_score (int): Score from 0 to 100.
            - scoring_breakdown (Dict[str, int]): Points assigned for each check category.
            - missing_keywords (List[str]): Essential keywords missing for the target role.
            - weak_sections (List[str]): Sections that need expansion or layout corrections.
            - general_suggestions (List[str]): Specific formatting and readability improvements.
            - recommended_projects (List[str]): Role-aligned projects to build.
            - recommended_certifications (List[str]): Recognized certifications to acquire.
    """
    logger.info(f"Initiating resume analysis for target role: {target_role}")
    
    # Defaults for empty or invalid resume input
    if not resume_text or len(resume_text.strip()) < 30:
        logger.warning("Empty or extremely brief resume text provided.")
        return {
            "ats_score": 0,
            "scoring_breakdown": {
                "section_headers": 0,
                "contact_info": 0,
                "keyword_match": 0,
                "formatting_rules": 0
            },
            "missing_keywords": [],
            "weak_sections": ["All sections"],
            "general_suggestions": ["Please provide a valid resume text (at least 30 characters) to analyze."],
            "recommended_projects": [],
            "recommended_certifications": []
        }

    text_lower = resume_text.lower()
    
    # 1. Section Header Evaluation (Max 40 points: 8 points per section)
    headers = {
        "Summary / Objective": r"\b(summary|objective|profile|about me)\b",
        "Technical Skills": r"\b(skills|technical skills|expertise|technologies|key skills)\b",
        "Work Experience": r"\b(experience|work experience|employment|history|internships|work)\b",
        "Projects": r"\b(projects|academic projects|key projects|personal projects)\b",
        "Education": r"\b(education|academics|academic background|qualification)\b"
    }
    
    section_points = 0
    weak_sections = []
    scoring_breakdown_sections = {}
    
    for section_name, pattern in headers.items():
        found = bool(re.search(pattern, text_lower))
        scoring_breakdown_sections[section_name] = found
        if found:
            section_points += 8
        else:
            weak_sections.append(section_name)
            
    # 2. Contact Information Evaluation (Max 20 points)
    has_email = bool(re.search(r"[\w\.-]+@[\w\.-]+\.\w+", text_lower))
    has_phone = bool(re.search(r"\b\d{10}\b|\b\d{3}[-\.\s]??\d{3}[-\.\s]??\d{4}\b|\+\d{1,3}", text_lower))
    has_links = bool(re.search(r"linkedin\.com|github\.com|portfolio", text_lower))
    
    contact_points = 0
    if has_email:
        contact_points += 8
    if has_phone:
        contact_points += 8
    if has_links:
        contact_points += 4

    # 3. Role-Specific Keyword Match (Max 30 points)
    role_keywords = {
        "data analyst": ["sql", "excel", "tableau", "powerbi", "pandas", "numpy", "statistics", "python", "analytics"],
        "software developer": ["dsa", "algorithms", "c++", "java", "python", "dbms", "os", "oop", "sql", "git"],
        "java developer": ["java", "spring boot", "springboot", "hibernate", "dsa", "oop", "sql", "maven", "mvc"],
        "python developer": ["python", "django", "flask", "fastapi", "dsa", "oop", "sql", "numpy", "pandas"],
        "full stack developer": ["react", "node", "javascript", "html", "css", "express", "mongodb", "sql", "git", "api"],
        "qa/test engineer": ["selenium", "testing", "manual testing", "automation", "postman", "qa", "test cases", "jira", "sql"],
        "it support engineer": ["troubleshooting", "networking", "linux", "os", "windows", "active directory", "dns", "dhcp", "helpdesk"]
    }
    
    # Resolve target role matches
    resolved_role = "software developer"
    role_normalized = target_role.strip().lower()
    for role_name in role_keywords.keys():
        if role_name in role_normalized or role_normalized in role_name:
            resolved_role = role_name
            break
            
    keywords_list = role_keywords[resolved_role]
    found_keywords = []
    missing_keywords = []
    
    for kw in keywords_list:
        pattern = r"\b" + re.escape(kw) + r"\b"
        if re.search(pattern, text_lower):
            found_keywords.append(kw.upper())
        else:
            missing_keywords.append(kw.upper())
            
    # Calculate points based on matched keywords ratio
    max_score_keywords = 30
    matched_ratio = len(found_keywords) / len(keywords_list)
    keyword_points = int(matched_ratio * max_score_keywords)

    # 4. Formatting & Length Rules (Max 10 points)
    formatting_points = 10
    general_suggestions = []
    
    # Length check: ideally 600 - 3000 characters for a standard page text
    if len(resume_text) < 500:
        formatting_points -= 5
        general_suggestions.append("Your resume content is extremely brief. Add details on projects and technical achievements.")
    elif len(resume_text) > 4000:
        formatting_points -= 3
        general_suggestions.append("Your resume text is very long. Keep descriptions concise and limit it to 1-2 pages.")
        
    # Non-standard characters check (graphs or excessive symbols like stars/bars that confuse parsing engines)
    if len(re.findall(r"[★●■◆|/]", resume_text)) > 15:
        formatting_points -= 2
        general_suggestions.append("Reduce the usage of visual icons or layout separators (like stars, tables, vertical bars) which hinder ATS parsers.")
        
    # Ensure formatting points do not drop below zero
    formatting_points = max(0, formatting_points)

    # 5. Final ATS Score
    ats_score = section_points + contact_points + keyword_points + formatting_points
    
    # 6. Assemble suggestions
    if weak_sections:
        general_suggestions.append(f"Create or expand the following missing/weak sections: {', '.join(weak_sections)}.")
    if not has_email:
        general_suggestions.append("Add a professional email address to the contact details section.")
    if not has_phone:
        general_suggestions.append("Add a telephone number for recruitment outreach.")
    if not has_links:
        general_suggestions.append("Incorporate professional portfolio URLs (e.g. GitHub or LinkedIn profiles).")
    if missing_keywords:
        general_suggestions.append(f"Integrate key terms matching the '{target_role}' profile, such as: {', '.join(missing_keywords[:4])}.")

    # 7. Map Role-Specific Certifications and Projects
    projects_db = {
        "data analyst": [
            "Sales Analysis Dashboard: Connect SQL database to Power BI / Tableau to map transactional KPIs.",
            "Customer Churn Model: Use Python, Pandas, and Scikit-Learn to clean customer profiles and predict retention rates."
        ],
        "software developer": [
            "Data Structure Visualizer: React app animating BFS/DFS traversals, sorting swaps, and tree balance rotations.",
            "Multi-Threaded Server: Custom HTTP server in C++ or Java utilizing sockets, epoll/select, and thread pools."
        ],
        "java developer": [
            "Spring Boot Microservices API: E-Commerce checkout utilizing Spring Cloud, Service Discovery, and Hibernate.",
            "Reactive Chat Application: Real-time messaging service built with Spring WebFlux and PostgreSQL."
        ],
        "python developer": [
            "Distributed Scraper & Scheduler: Async scraper built with FastAPI, Redis task queues (RQ), and BeautifulSoup.",
            "Custom REST API Dashboard: CRUD portal utilizing Django ORM, authentication middleware, and Docker deployment."
        ],
        "full stack developer": [
            "Real-time Collaborative Editor: MERN stack whiteboard application utilizing Socket.io and React canvas.",
            "Serverless SaaS Platform: Next.js frontend with AWS Lambda/Gateway endpoints and Stripe API integrations."
        ],
        "qa/test engineer": [
            "BDD Automation Framework: Cucumber / Selenium test suite utilizing Page Object Model (POM) and Maven/JUnit.",
            "REST API Automation Harness: End-to-end endpoint verification scripts written using Postman/Newman and RestAssured."
        ],
        "it support engineer": [
            "Active Directory Lab: Setting up a local domain controller, user groups, and password policies on Windows Server.",
            "Network Topology Mock: Configuring routing tables, NAT, and firewalls on Cisco Packet Tracer simulations."
        ]
    }
    
    certs_db = {
        "data analyst": [
            "Google Data Analytics Professional Certificate",
            "Microsoft Certified: Power BI Data Analyst Associate"
        ],
        "software developer": [
            "AWS Certified Solutions Architect - Associate",
            "Oracle Certified Associate: Java SE Programmer"
        ],
        "java developer": [
            "Oracle Certified Professional: Java SE Developer",
            "Spring Certified Professional (Pivotal)"
        ],
        "python developer": [
            "PCEP / PCAP (Python Institute Certified Programmer)",
            "Python for Data Science Professional Certificate (IBM)"
        ],
        "full stack developer": [
            "AWS Certified Developer - Associate",
            "Meta Front-End / Back-End Developer Professional Certificate"
        ],
        "qa/test engineer": [
            "ISTQB Certified Tester Foundation Level (CTFL)",
            "Selenium WebDriver Specialist Certification"
        ],
        "it support engineer": [
            "CompTIA A+ (Hardware & OS Fundamentals)",
            "Cisco Certified Network Associate (CCNA)"
        ]
    }
    
    recommended_projects = projects_db.get(resolved_role, projects_db["software developer"])
    recommended_certifications = certs_db.get(resolved_role, certs_db["software developer"])
    
    # If no warnings/suggestions exist
    if not general_suggestions:
        general_suggestions.append("Excellent! Your resume layout satisfies all standard ATS guidelines.")

    return {
        "ats_score": ats_score,
        "scoring_breakdown": {
            "section_headers": section_points,
            "contact_info": contact_points,
            "keyword_match": keyword_points,
            "formatting_rules": formatting_points
        },
        "missing_keywords": missing_keywords,
        "weak_sections": weak_sections,
        "general_suggestions": general_suggestions,
        "recommended_projects": recommended_projects,
        "recommended_certifications": recommended_certifications
    }
