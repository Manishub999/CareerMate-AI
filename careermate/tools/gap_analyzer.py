import logging
from typing import List, Dict, Any

# Setup module-level logging
logger = logging.getLogger("careermate.tools.gap_analyzer")
logging.basicConfig(level=logging.INFO)

def analyze_skill_gaps(current_skills: List[str], target_role: str) -> Dict[str, Any]:
    """Compares candidate skills against industry requirements, categorizing gaps by tier and priority.
    
    Args:
        current_skills: List of current skills specified by the candidate.
        target_role: Target career track.
        
    Returns:
        A dictionary containing:
            - completion_percentage (int): Score based on matched skill categories.
            - gaps (Dict[str, Dict[str, Any]]): Map of gap name to properties:
                - tier: 'Beginner', 'Intermediate', or 'Advanced'.
                - priority: 'High', 'Medium', or 'Low' based on placement weighting.
                - resource: Specific URL/portal for self-study.
    """
    logger.info(f"Analyzing skill gaps against role: {target_role}")
    
    normalized_role = target_role.strip().lower()
    current_skills_lower = [s.strip().lower() for s in current_skills]
    
    # Syllabi containing keywords, tiers, priorities, and resources
    syllabi = {
        "data analyst": {
            "Advanced Excel": {
                "keywords": ["excel", "vlookup", "pivot tables", "formulas", "power query"],
                "tier": "Beginner",
                "priority": "High",
                "resource": "freeCodeCamp Advanced Excel Course (https://www.freecodecamp.org/)"
            },
            "SQL (Joins, Window Functions)": {
                "keywords": ["sql", "mysql", "postgresql", "queries", "joins", "cte", "window functions"],
                "tier": "Intermediate",
                "priority": "High",
                "resource": "LeetCode SQL Study Plan (https://leetcode.com/)"
            },
            "Python/R Data Manipulation": {
                "keywords": ["python", "pandas", "numpy", "r", "scripting"],
                "tier": "Intermediate",
                "priority": "High",
                "resource": "Kaggle Pandas Tutorials (https://www.kaggle.com/learn/pandas)"
            },
            "Visualization Tools (PowerBI/Tableau)": {
                "keywords": ["tableau", "power bi", "powerbi", "visualizations", "dashboards"],
                "tier": "Advanced",
                "priority": "Medium",
                "resource": "Microsoft Learn Power BI Associate (https://learn.microsoft.com/)"
            },
            "Statistics & Probability": {
                "keywords": ["statistics", "probability", "hypothesis testing", "a/b testing", "distributions"],
                "tier": "Advanced",
                "priority": "Medium",
                "resource": "Khan Academy College Statistics (https://www.khanacademy.org/)"
            }
        },
        "software developer": {
            "Object-Oriented Programming (OOPs)": {
                "keywords": ["oops", "oop", "classes", "inheritance", "polymorphism", "encapsulation", "abstraction"],
                "tier": "Beginner",
                "priority": "High",
                "resource": "GeeksforGeeks OOPs Guide (https://www.geeksforgeeks.org/object-oriented-programming-oops-concept-in-java/)"
            },
            "Data Structures & Algorithms (DSA)": {
                "keywords": ["dsa", "algorithms", "data structures", "linked list", "trees", "graphs", "sorting", "recursion"],
                "tier": "Intermediate",
                "priority": "High",
                "resource": "LeetCode Top Interview 150 (https://leetcode.com/studyplan/top-interview-150/)"
            },
            "Database Management Systems (DBMS)": {
                "keywords": ["dbms", "database", "normalization", "acid", "sql", "indexing"],
                "tier": "Intermediate",
                "priority": "High",
                "resource": "Gate Smasher DBMS Lectures (https://www.youtube.com/c/GateSmasher/)"
            },
            "Operating Systems (OS)": {
                "keywords": ["os", "operating systems", "deadlocks", "paging", "scheduling", "multithreading"],
                "tier": "Advanced",
                "priority": "Medium",
                "resource": "Neso Academy OS tutorials (https://www.nesoacademy.org/)"
            },
            "Computer Networks (CN)": {
                "keywords": ["networks", "networking", "tcp", "udp", "http", "dns", "osi model"],
                "tier": "Advanced",
                "priority": "Medium",
                "resource": "Kurose & Ross Network Lessons (https://jimurose.github.io/)"
            }
        },
        "java developer": {
            "Core Java (Syntax, JVM)": {
                "keywords": ["java", "jvm", "collections framework", "garbage collection"],
                "tier": "Beginner",
                "priority": "High",
                "resource": "Oracle Java Official Tutorials (https://docs.oracle.com/javase/tutorial/)"
            },
            "Object-Oriented Programming (OOPs)": {
                "keywords": ["oops", "oop", "classes", "inheritance", "polymorphism", "encapsulation", "abstraction"],
                "tier": "Beginner",
                "priority": "High",
                "resource": "Java OOP Tutorials (https://www.w3schools.com/java/java_oop.asp)"
            },
            "SQL & Relational Databases": {
                "keywords": ["sql", "mysql", "postgresql", "dbms", "database", "queries"],
                "tier": "Intermediate",
                "priority": "High",
                "resource": "Mode SQL Tutorial (https://mode.com/sql-tutorial/)"
            },
            "Data Structures & Algorithms (DSA)": {
                "keywords": ["dsa", "algorithms", "data structures", "linked list", "trees", "graphs", "sorting"],
                "tier": "Intermediate",
                "priority": "High",
                "resource": "LeetCode DSA Challenges (https://leetcode.com/)"
            },
            "Spring Framework (Boot/MVC)": {
                "keywords": ["spring", "spring boot", "springboot", "spring mvc", "hibernate", "jpa"],
                "tier": "Advanced",
                "priority": "High",
                "resource": "Spring.io REST API Guides (https://spring.io/guides)"
            },
            "Java Concurrency & Threads": {
                "keywords": ["multithreading", "concurrency", "executor service", "synchronization"],
                "tier": "Advanced",
                "priority": "Medium",
                "resource": "Baeldung Java Concurrency (https://www.baeldung.com/java-concurrency/)"
            }
        },
        "python developer": {
            "Core Python Data Types": {
                "keywords": ["python", "scripting", "data types", "lists", "dicts", "sets"],
                "tier": "Beginner",
                "priority": "High",
                "resource": "Python.org Tutorial Guide (https://docs.python.org/3/tutorial/)"
            },
            "Object-Oriented Programming (OOPs)": {
                "keywords": ["oops", "oop", "classes", "inheritance", "polymorphism", "encapsulation", "abstraction"],
                "tier": "Beginner",
                "priority": "High",
                "resource": "Real Python OOP guides (https://realpython.com/python3-object-oriented-programming/)"
            },
            "SQL & Relational Databases": {
                "keywords": ["sql", "mysql", "postgresql", "dbms", "database", "queries"],
                "tier": "Intermediate",
                "priority": "High",
                "resource": "PostgreSQL Tutorial Portal (https://www.postgresqltutorial.com/)"
            },
            "Data Structures & Algorithms (DSA)": {
                "keywords": ["dsa", "algorithms", "data structures", "linked list", "trees", "graphs", "sorting"],
                "tier": "Intermediate",
                "priority": "High",
                "resource": "HackerRank Problem Solving (https://www.hackerrank.com/domains/algorithms)"
            },
            "Web Frameworks (Django/FastAPI)": {
                "keywords": ["django", "flask", "fastapi", "rest api", "web frameworks"],
                "tier": "Advanced",
                "priority": "High",
                "resource": "FastAPI Official Documentation (https://fastapi.tiangolo.com/)"
            },
            "Asyncio & Advanced Coding": {
                "keywords": ["asyncio", "generators", "decorators", "multiprocessing"],
                "tier": "Advanced",
                "priority": "Medium",
                "resource": "Real Python Asyncio (https://realpython.com/async-io-python/)"
            }
        },
        "full stack developer": {
            "Frontend (HTML, CSS, JS)": {
                "keywords": ["html", "css", "javascript", "es6", "dom"],
                "tier": "Beginner",
                "priority": "High",
                "resource": "MDN Web Docs JS Hub (https://developer.mozilla.org/en-US/docs/Web/JavaScript)"
            },
            "React.js Core Hooks": {
                "keywords": ["react", "react.js", "components", "hooks", "usestate", "useeffect"],
                "tier": "Intermediate",
                "priority": "High",
                "resource": "React.dev Learning Portal (https://react.dev/)"
            },
            "Backend (Node.js & Express)": {
                "keywords": ["node", "node.js", "express", "backend"],
                "tier": "Intermediate",
                "priority": "High",
                "resource": "Express.js Routing Guide (https://expressjs.com/)"
            },
            "Git & Version Control": {
                "keywords": ["git", "github", "version control", "commits"],
                "tier": "Intermediate",
                "priority": "Medium",
                "resource": "Git Book Tutorials (https://git-scm.com/doc)"
            },
            "Databases (SQL & NoSQL)": {
                "keywords": ["sql", "mysql", "postgresql", "mongodb", "nosql", "database"],
                "tier": "Advanced",
                "priority": "High",
                "resource": "MongoDB Academy University (https://learn.mongodb.com/)"
            },
            "REST APIs & JWT Security": {
                "keywords": ["api", "rest", "restful", "jwt", "auth", "security", "cors"],
                "tier": "Advanced",
                "priority": "Medium",
                "resource": "Auth0 JWT Guide (https://jwt.io/introduction)"
            }
        },
        "qa/test engineer": {
            "Software Testing Principles": {
                "keywords": ["testing", "manual testing", "qa", "test cases", "sdlc", "stlc"],
                "tier": "Beginner",
                "priority": "High",
                "resource": "Software Testing Help (https://www.softwaretestinghelp.com/)"
            },
            "Basic Coding (Java/Python)": {
                "keywords": ["java", "python", "javascript", "coding", "scripting"],
                "tier": "Beginner",
                "priority": "High",
                "resource": "W3Schools Coding Guides (https://www.w3schools.com/)"
            },
            "API Testing (Postman)": {
                "keywords": ["postman", "api testing", "rest assured", "api requests"],
                "tier": "Intermediate",
                "priority": "High",
                "resource": "Postman Academy Certification (https://academy.postman.com/)"
            },
            "Automation Testing (Selenium)": {
                "keywords": ["selenium", "playwright", "automation", "webdriver"],
                "tier": "Advanced",
                "priority": "High",
                "resource": "Selenium WebDriver Docs (https://www.selenium.dev/documentation/)"
            },
            "SQL Verification Queries": {
                "keywords": ["sql", "queries", "select", "database"],
                "tier": "Advanced",
                "priority": "Medium",
                "resource": "Khan Academy SQL Intro (https://www.khanacademy.org/)"
            }
        },
        "it support engineer": {
            "Hardware Diagnostics & POST": {
                "keywords": ["troubleshooting", "hardware", "diagnostic", "support", "helpdesk", "motherboard"],
                "tier": "Beginner",
                "priority": "High",
                "resource": "CompTIA A+ Study Guide (https://www.comptia.org/certifications/a)"
            },
            "OS CLI Utilities (Cmd/Bash)": {
                "keywords": ["windows", "linux", "operating system", "command line", "bash", "powershell"],
                "tier": "Intermediate",
                "priority": "High",
                "resource": "Linux Journey command tutorials (https://linuxjourney.com/)"
            },
            "Networking Fundamentals": {
                "keywords": ["networking", "network", "tcp", "udp", "routing", "ip address", "subnetting"],
                "tier": "Intermediate",
                "priority": "High",
                "resource": "Cisco CCNA Networking Lessons (https://www.cisco.com/)"
            },
            "Network Protocols (DNS, DHCP)": {
                "keywords": ["dns", "dhcp", "http", "https", "ftp", "ssh", "smtp"],
                "tier": "Advanced",
                "priority": "High",
                "resource": "Network+ Study Guides (https://www.comptia.org/certifications/network)"
            },
            "Directory Services (AD, LDAP)": {
                "keywords": ["active directory", "ad", "ldap", "users", "domain controller"],
                "tier": "Advanced",
                "priority": "Medium",
                "resource": "Microsoft Learn Active Directory (https://learn.microsoft.com/)"
            }
        }
    }

    # Resolve target role matches
    resolved_role = "software developer"
    for role_name in syllabi.keys():
        if role_name in normalized_role or normalized_role in role_name:
            resolved_role = role_name
            break
            
    target_syllabus = syllabi[resolved_role]
    
    gaps = {}
    total_categories = len(target_syllabus)
    matched_categories = 0
    
    for category, details in target_syllabus.items():
        matched = False
        for skill in current_skills_lower:
            if any(kw in skill or skill in kw for kw in details["keywords"]):
                matched = True
                break
        
        if matched:
            matched_categories += 1
        else:
            gaps[category] = {
                "tier": details["tier"],
                "priority": details["priority"],
                "resource": details["resource"]
            }
            
    completion_rate = int((matched_categories / total_categories) * 100) if total_categories > 0 else 0
    
    logger.info(f"Analysis completed: completion percentage = {completion_rate}%")
    return {
        "completion_percentage": completion_rate,
        "gaps": gaps
    }
