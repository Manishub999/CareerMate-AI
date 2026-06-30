import logging
from typing import List, Dict, Any

# Setup module-level logging
logger = logging.getLogger("careermate.tools.roadmap_generator")
logging.basicConfig(level=logging.INFO)

def generate_roadmap(
    crucial_gaps: List[str], 
    nice_to_have_gaps: List[str], 
    target_role: str,
    duration_weeks: int = 12
) -> Dict[str, Any]:
    """Generates a personalized, structured learning roadmap of 8, 12, or 16 weeks.
    
    Args:
        crucial_gaps: List of critical technical categories missing.
        nice_to_have_gaps: List of nice-to-have technical categories missing.
        target_role: Target career role name.
        duration_weeks: Total duration of the plan (must be 8, 12, or 16).
        
    Returns:
        A dictionary containing:
            - target_role (str)
            - duration_weeks (int)
            - daily_study_hours (str): Recommended daily study commitment.
            - general_resources (List[str]): Key recommended platforms.
            - weekly_schedule (List[Dict[str, Any]]): A list of dictionaries for each week.
    """
    logger.info(f"Generating study roadmap. Duration: {duration_weeks} weeks. Role: {target_role}")
    
    # Restrict duration to supported levels
    if duration_weeks not in [8, 12, 16]:
        logger.warning(f"Invalid duration {duration_weeks} requested. Standardizing to 12 weeks.")
        duration_weeks = 12
        
    role_lower = target_role.strip().lower()
    
    # Establish recommended daily commitment
    daily_hours = "3-4 Hours/Day" if "support" in role_lower or "qa" in role_lower else "4-5 Hours/Day"
    
    # Platform definitions
    platforms = {
        "data analyst": "LeetCode (SQL), Kaggle Learn, Power BI / Tableau Desktop",
        "software developer": "LeetCode (Algorithms), GeeksforGeeks, HackerRank",
        "java developer": "LeetCode, GeeksforGeeks (Java Collections), Baeldung",
        "python developer": "LeetCode (Python track), Real Python, HackerRank",
        "full stack developer": "freeCodeCamp, Frontend Mentor, MongoDB University, GitHub",
        "qa/test engineer": "Guru99, Selenium.dev, Postman Learning Center",
        "it support engineer": "Linux Journey, Cisco Packet Tracer, Microsoft Learn"
    }
    
    # Resolve target role matches
    resolved_role = "software developer"
    for role_name in platforms.keys():
        if role_name in role_lower or role_lower in role_name:
            resolved_role = role_name
            break
            
    active_platform = platforms[resolved_role]
    
    # Define detailed learning topics mapped to gaps
    learning_database = {
        # Data Analyst Gaps
        "SQL (Joins, Window Functions)": {
            "title": "SQL Databases & Complex Queries",
            "goals": "Master joins, subqueries, Common Table Expressions (CTEs), and key Window Functions (DENSE_RANK, LAG, LEAD).",
            "project": "Build an ETL script to load clean CSV files into PostgreSQL and run analytical queries.",
            "aptitude": "Percentages, Profit & Loss formulas.",
            "hr": "Practice introducing yourself clearly and outlining your analytical mindset."
        },
        "Python/R Data Manipulation": {
            "title": "Python Programming & Pandas Core",
            "goals": "Learn Pandas DataFrame slicing, group-by aggregations, missing values handling, and NumPy arrays.",
            "project": "Write a Pandas script to clean a raw e-commerce dataset and export a clean Excel summary.",
            "aptitude": "Ratio and Proportion drills.",
            "hr": "Formulate stories for explaining your technical project work using the STAR structure."
        },
        "Advanced Excel": {
            "title": "Advanced Spreadsheet Techniques",
            "goals": "Master formulas (XLOOKUP, INDEX-MATCH, nested IFs), Pivot Tables, and automated Power Query flows.",
            "project": "Create an interactive financial spreadsheet with charts and dynamic KPI metrics.",
            "aptitude": "Time & Work calculations.",
            "hr": "Practice describing your strengths and weaknesses."
        },
        "Visualization Tools (PowerBI/Tableau)": {
            "title": "Data Visualization & Dashboards",
            "goals": "Learn data modeling (star schema), relationship building, and basic DAX measures in Tableau/Power BI.",
            "project": "Design a 3-page interactive Sales & Churn KPI dashboard connected to a PostgreSQL database.",
            "aptitude": "Permutations, Combinations, and Probability basics.",
            "hr": "Practice answering 'Why do you want to join our organization?'"
        },
        "Statistics & Probability": {
            "title": "Inferential Statistics & A/B Testing",
            "goals": "Study mean, median, standard deviation, hypothesis tests (t-test, Z-test), p-value significance, and A/B test setup.",
            "project": "Conduct a mock A/B test analysis in Python to evaluate the conversion rate of two web layouts.",
            "aptitude": "Average speed, time & distance drills.",
            "hr": "Practice handling stress and conflict behavioral questions."
        },
        
        # Software Developer / SDE Gaps
        "Object-Oriented Programming (OOPs)": {
            "title": "OOP Design Principles",
            "goals": "Master Encapsulation, Inheritance, Polymorphism, Abstraction, and SOLID design patterns.",
            "project": "Build a CLI Library Management System implementing class hierarchies and interface separation.",
            "aptitude": "Number systems and simplification tricks.",
            "hr": "Formulate a STAR story about resolving teamwork conflicts."
        },
        "Data Structures & Algorithms (DSA)": {
            "title": "Data Structures & Algorithms (DSA)",
            "goals": "Study Arrays, Linked Lists, Stacks, Queues, Binary Trees, BSTs, sorting, and recursion dynamics.",
            "project": "Solve 30 LeetCode Easy/Medium problems across array manipulation, binary search, and recursions.",
            "aptitude": "Logical reasoning: Coding-Decoding and Blood Relations.",
            "hr": "Practice answering: 'Where do you see yourself in 5 years?'"
        },
        "Database Management Systems (DBMS)": {
            "title": "DBMS Architecture & Normalization",
            "goals": "Study relational database modeling, Normalization (1NF, 2NF, 3NF, BCNF), and ACID transactions.",
            "project": "Draw ER diagrams for an online reservation platform and write SQL statements to create tables with constraints.",
            "aptitude": "Data Interpretation (bar graphs, pie charts).",
            "hr": "Prepare stories showing your willingness to learn new technologies."
        },
        "Operating Systems (OS)": {
            "title": "Operating System Internals",
            "goals": "Study CPU scheduling, process vs thread lifecycle, deadlocks (Banker's algorithm), and virtual memory paging.",
            "project": "Write a multi-threaded Python/Java script simulating deadlocks and implement locking guards to fix it.",
            "aptitude": "Age calculations and partnerships.",
            "hr": "Understand how to explain gaps in academic scores or careers."
        },
        "Computer Networks (CN)": {
            "title": "Computer Networks & Web Protocols",
            "goals": "Master the OSI 7 layers, TCP/IP handshake, DNS lookup process, HTTP/HTTPS structure, and subnetting.",
            "project": "Write a simple client-server program in Python utilizing socket interfaces to transmit text messages.",
            "aptitude": "Logical reasoning: Syllogisms and Number Series.",
            "hr": "Prepare questions to ask the interviewer at the end of the session."
        },
        
        # Java Developer Gaps
        "Core Java (Syntax, JVM)": {
            "title": "Java Syntax & JVM Architecture",
            "goals": "Understand JVM memory allocations, garbage collection rules, Java Collections Framework (List, Map, Set).",
            "project": "Develop a student database console app using HashMap and Stream API filters.",
            "aptitude": "Time & Work drills.",
            "hr": "Prepare a 2-minute standard elevator pitch."
        },
        "Spring Framework (Boot/MVC)": {
            "title": "Spring Boot Microservices",
            "goals": "Learn Dependency Injection, Spring Bean scopes, REST controllers, and database access using Spring Data JPA.",
            "project": "Create a Spring Boot REST API for a task manager and connect it to a MySQL/PostgreSQL DB.",
            "aptitude": "Simple and Compound Interest formulas.",
            "hr": "Explain your core projects highlighting technical decisions you made."
        },
        
        # Python Developer Gaps
        "Core Python Data Types": {
            "title": "Advanced Python & File handling",
            "goals": "Master decorators, generators, list/dict comprehensions, file operations, and exception structures.",
            "project": "Write a Python script that parses log files, counts error frequencies, and outputs a summary report.",
            "aptitude": "Ratio, proportions, and mixtures.",
            "hr": "Explain why you chose Python as your primary programming track."
        },
        "Web Frameworks (Django/FastAPI)": {
            "title": "Python Web Frameworks",
            "goals": "Learn routing, templates, ORM database migrations, custom middleware, and authentication models.",
            "project": "Build an async API endpoint structure using FastAPI and Pydantic schemas.",
            "aptitude": "Alligation and Average calculations.",
            "hr": "Review technical challenges you resolved in web backends."
        },
        
        # Full Stack Developer Gaps
        "Frontend (HTML, CSS, JS)": {
            "title": "HTML5, CSS3, & Modern JS",
            "goals": "Master responsive layouts (Flexbox/Grid), ES6 syntax (destructuring, arrow functions, promises), and basic DOM handling.",
            "project": "Create a responsive landing page mockup connected to a weather API using native JavaScript fetch.",
            "aptitude": "Logical reasoning: Direction senses and clocks.",
            "hr": "Discuss how you balance design aesthetics with backend logic."
        },
        "React.js Core Hooks": {
            "title": "React.js Component Architecture",
            "goals": "Learn components, props, props drilling, useState and useEffect hooks, and basic routing.",
            "project": "Build a personal digital portfolio or dashboard app showcasing project list in React.",
            "aptitude": "Time, Speed, & Distance equations.",
            "hr": "Talk about how you collaborated with peers or handled feedback."
        },
        "Backend (Node.js & Express)": {
            "title": "Node.js Backend & API Routing",
            "goals": "Understand event loop behavior, Express routing, standard middleware, and error interceptors.",
            "project": "Write an API server using Express.js to perform CRUD operations on a mock inventory catalog.",
            "aptitude": "Profit & Loss calculations.",
            "hr": "Discuss an internship or team coding project you worked on."
        },
        
        # QA / Test Engineer Gaps
        "Software Testing Principles": {
            "title": "Testing Lifecycles & Bug Tracking",
            "goals": "Learn SDLC/STLC models, test case templates, testing levels (unit, integration), and bug lifecycles.",
            "project": "Write a comprehensive manual test plan containing 15 test cases for a login/signup interface.",
            "aptitude": "Verbal Ability: Synonyms and Antonyms.",
            "hr": "Explain why you decided to choose quality assurance/testing as a career."
        },
        "Automation Testing (Selenium)": {
            "title": "Selenium UI Automation",
            "goals": "Master element locating techniques (XPath, CSS), WebDriver interactions, wait conditions, and Page Object Model.",
            "project": "Build a Selenium WebDriver automation suite that runs login and checkout validations on a test website.",
            "aptitude": "Quantitative ability: Pipes and Cisterns.",
            "hr": "Discuss your approach to automating flaky UI test cases."
        },
        
        # IT Support Engineer Gaps
        "Hardware Diagnostics & POST": {
            "title": "System Hardware & Troubleshooting",
            "goals": "Study POST codes, motherboard connections, CPU/RAM configurations, and operating system recovery steps.",
            "project": "Configure a local VirtualBox machine with dual-boot Windows/Linux and document the installation steps.",
            "aptitude": "Logical reasoning: Syllogisms.",
            "hr": "Describe a difficult system troubleshooting scenario you resolved."
        },
        "Networking Fundamentals": {
            "title": "IP Configuration & Routing",
            "goals": "Understand IP addressing subclasses, subnet masks, routing paths, and configuration commands.",
            "project": "Set up a virtual office topology in Cisco Packet Tracer with 2 subnets and a router gateway.",
            "aptitude": "Quantitative ability: Time, Speed & Distance.",
            "hr": "Explain your troubleshooting methodology to non-technical users."
        }
    }

    # Aggregate active gaps (crucial gaps prioritized first)
    all_gaps = []
    for g in crucial_gaps:
        if g in learning_database:
            all_gaps.append((g, learning_database[g], "Crucial"))
    for g in nice_to_have_gaps:
        if g in learning_database:
            all_gaps.append((g, learning_database[g], "Nice-to-Have"))
            
    # Default fallbacks if no gaps exist (or minimal gaps)
    if not all_gaps:
        # Pick standard tracks based on role
        if resolved_role == "data analyst":
            all_gaps.append(("SQL (Joins, Window Functions)", learning_database["SQL (Joins, Window Functions)"], "Revision"))
            all_gaps.append(("Python/R Data Manipulation", learning_database["Python/R Data Manipulation"], "Revision"))
            all_gaps.append(("Visualization Tools (PowerBI/Tableau)", learning_database["Visualization Tools (PowerBI/Tableau)"], "Revision"))
        else:
            all_gaps.append(("Data Structures & Algorithms (DSA)", learning_database["Data Structures & Algorithms (DSA)"], "Revision"))
            all_gaps.append(("Object-Oriented Programming (OOPs)", learning_database["Object-Oriented Programming (OOPs)"], "Revision"))
            all_gaps.append(("Database Management Systems (DBMS)", learning_database["Database Management Systems (DBMS)"], "Revision"))

    # Map gap topics across duration_weeks (round robin/scaling)
    weekly_schedule = []
    num_gaps = len(all_gaps)
    
    # 1. We allocate the study topics week-by-week
    for week_num in range(1, duration_weeks + 1):
        # Determine active gap topic for this week
        gap_index = (week_num - 1) % num_gaps
        gap_name, db_info, gap_priority = all_gaps[gap_index]
        
        # Calculate daily slots
        weekly_schedule.append({
            "week": week_num,
            "weekly_goal": f"[{gap_priority}] {db_info['title']} - {db_info['goals']}",
            "mini_project": db_info["project"],
            "practice_platform": active_platform,
            "aptitude_prep": f"Practice topics: {db_info['aptitude']} ( IndiaBIX / R S Aggarwal )",
            "hr_prep": db_info["hr"],
            "resume_milestone": f"Update resume with '{db_info['title']}' skill and push its mini-project to GitHub.",
            "weekend_revision": f"Sat-Sun: Revise all code, push project improvements, and attempt 1 mock online assessment."
        })
        
    logger.info("Roadmap generation completed successfully.")
    return {
        "target_role": target_role,
        "duration_weeks": duration_weeks,
        "daily_study_hours": daily_hours,
        "general_resources": [
            "LeetCode & HackerRank for coding drills",
            "GeeksforGeeks for subject-wise revision notes",
            "IndiaBIX & Sanfoundry for aptitude/MCQ mock assessments"
        ],
        "weekly_schedule": weekly_schedule
    }
