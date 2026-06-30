import sys
import logging
from mcp.server.fastmcp import FastMCP

# Setup logging
logging.basicConfig(level=logging.INFO, stream=sys.stderr)
logger = logging.getLogger("careermate.mcp.placement_mcp")

# Initialize FastMCP server
mcp = FastMCP("placement-insights-mcp")

@mcp.tool()
def get_company_profiles(company: str) -> str:
    """Returns detailed hiring processes, rounds, FAQs, salary packages, and tips for a company.
    
    Args:
        company: One of the 12 supported companies: TCS, Infosys, Wipro, Accenture, Deloitte, Capgemini, Cognizant, IBM, Oracle, Amazon, Microsoft, Google.
    """
    logger.info(f"Retrieving profile for company: {company}")
    comp_lower = company.strip().lower()
    
    profiles = {
        "tcs": (
            "### TCS (Tata Consultancy Services) Placement Profile\n"
            "- **Expected Salary Package:**\n"
            "  * GenC: INR 3.36 LPA\n"
            "  * GenC Elevate: INR 4.0 LPA\n"
            "  * Digital: INR 7.0 LPA\n"
            "  * Prime: INR 9.0 LPA\n"
            "- **Selection Process / Rounds:**\n"
            "  * Round 1: TCS NQT (Aptitude, Verbal, Logical, Programming MCQs, and 2 Coding Questions) [180 mins].\n"
            "  * Round 2: Technical Interview (Core languages, DBMS/SQL, OOPs, project explanation).\n"
            "  * Round 3: MR (Managerial Round) & HR Round (Cultural fit, relocation, documentation check).\n"
            "- **Frequently Asked Questions:**\n"
            "  * 'What is static keyword in C++/Java?'\n"
            "  * 'Write a query to find the second highest salary.'\n"
            "  * 'Explain your final year engineering project.'\n"
            "- **Preparation Tips:** Focus heavily on NQT speed. Practice basic arrays/strings in Python/Java. Learn SQL joins."
        ),
        "infosys": (
            "### Infosys Placement Profile\n"
            "- **Expected Salary Package:**\n"
            "  * System Engineer (SE): INR 3.6 LPA\n"
            "  * Specialist Programmer (SP): INR 8.0 - 9.5 LPA\n"
            "  * Power Programmer (PP): INR 9.5 - 12.0 LPA\n"
            "- **Selection Process / Rounds:**\n"
            "  * Round 1: Online Assessment (Mathematical ability, verbal, logical, pseudo-code reading, and 2 coding tasks).\n"
            "  * Round 2: Technical & HR Composite Interview (Resume projects, DBMS normalizations, basic DSA recursion, Java/Python OOPs).\n"
            "- **Frequently Asked Questions:**\n"
            "  * 'Write pseudo-code to check if a number is prime.'\n"
            "  * 'Explain the difference between abstract class and interface in OOPs.'\n"
            "  * 'Why do you want to join Infosys?'\n"
            "- **Preparation Tips:** Practice parsing complex pseudo-code structures. Brush up on database normalization levels."
        ),
        "wipro": (
            "### Wipro Placement Profile\n"
            "- **Expected Salary Package:**\n"
            "  * Elite NLTH: INR 3.5 LPA\n"
            "  * Turbo: INR 6.5 LPA\n"
            "- **Selection Process / Rounds:**\n"
            "  * Round 1: Online Assessment (Aptitude, Logical, Verbal, 2 Coding questions, and 1 automated Essay Writing check).\n"
            "  * Round 2: Technical Interview (Object-oriented programming, SQL filters, final year projects).\n"
            "  * Round 3: HR Round (Shift agreements, communication checks).\n"
            "- **Frequently Asked Questions:**\n"
            "  * 'Write a program to reverse a string in-place.'\n"
            "  * 'What is ACID property in database transactions?'\n"
            "  * 'Describe a challenge you solved in college.'\n"
            "- **Preparation Tips:** Improve typing speed and grammar for the automated essay test. Practice standard string manipulations."
        ),
        "accenture": (
            "### Accenture Placement Profile\n"
            "- **Expected Salary Package:**\n"
            "  * Associate Software Engineer (ASE): INR 4.5 LPA\n"
            "  * Advanced Associate Software Engineer (AASE): INR 6.5 LPA\n"
            "- **Selection Process / Rounds:**\n"
            "  * Round 1: Integrated Cognitive & Technical Assessment (90 MCQs: MS Office, Networking, MS Security, Pseudocodes) [90 mins].\n"
            "  * Round 2: Coding Round (2 coding questions, mandatory to pass at least 1 with all test cases) [45 mins].\n"
            "  * Round 3: Automated Communication Assessment (Speaking and listening repeat exercises).\n"
            "  * Round 4: Technical & HR interview (STAR questions on team conflict, final year projects).\n"
            "- **Frequently Asked Questions:**\n"
            "  * 'Predict the output of this bitwise shift pseudocode.'\n"
            "  * 'How did you resolve conflict with a non-performing teammate?'\n"
            "- **Preparation Tips:** Focus on bitwise operators for pseudocodes. Practice speaking clearly in a quiet room for the communication round."
        ),
        "deloitte": (
            "### Deloitte Placement Profile\n"
            "- **Expected Salary Package:**\n"
            "  * Analyst: INR 6.2 LPA\n"
            "  * Consultant: INR 7.6 - 10.0 LPA\n"
            "- **Selection Process / Rounds:**\n"
            "  * Round 1: Cognitive Assessment (Maths, verbal, logical, SQL database case queries).\n"
            "  * Round 2: Technical Interview (Business cases, guesstimates, SQL joins, advanced Excel formulas).\n"
            "  * Round 3: Partner Round (Hiring Manager / Leadership interview, behavioral check).\n"
            "- **Frequently Asked Questions:**\n"
            "  * 'How many tennis balls fit in a standard school bus?' (Guesstimate)\n"
            "  * 'Write a query to calculate cumulative sales over months.'\n"
            "  * 'How would you explain a complex data trend to a client?'\n"
            "- **Preparation Tips:** Practice guesstimate frameworks (divide and conquer). Be strong in writing SQL query joins and group bys."
        ),
        "capgemini": (
            "### Capgemini Placement Profile\n"
            "- **Expected Salary Package:**\n"
            "  * Analyst (A3): INR 4.0 LPA\n"
            "  * Analyst (A4): INR 5.75 - 7.0 LPA\n"
            "- **Selection Process / Rounds:**\n"
            "  * Round 1: Pseudo-code round, English assessment, and Game-based cognitive drills (grids, memory tests).\n"
            "  * Round 2: Technical Interview (Core OOPs, Java collections, basic testing/QA concepts, SQL).\n"
            "  * Round 3: HR Round (15 mins).\n"
            "- **Frequently Asked Questions:**\n"
            "  * 'Explain method overloading vs overriding.'\n"
            "  * 'What is the purpose of the super keyword in Java?'\n"
            "  * 'What are your hobbies and are you willing to relocate?'\n"
            "- **Preparation Tips:** Practice online cognitive games beforehand. Know the basic four pillars of OOPs thoroughly."
        ),
        "cognizant": (
            "### Cognizant Placement Profile\n"
            "- **Expected Salary Package:**\n"
            "  * GenC: INR 4.0 LPA\n"
            "  * GenC Elevate: INR 4.5 LPA\n"
            "  * GenC Pro: INR 5.4 LPA\n"
            "- **Selection Process / Rounds:**\n"
            "  * Round 1: Online Assessment (Aptitude, Core CS MCQs on OS/DBMS, and 2 Coding questions).\n"
            "  * Round 2: Technical Interview (Database indexing, language syntax collections, projects).\n"
            "  * Round 3: HR Round (Verification check).\n"
            "- **Frequently Asked Questions:**\n"
            "  * 'What is a primary key vs unique key constraint?'\n"
            "  * 'What are the main interface implementations of Collections in Java?'\n"
            "- **Preparation Tips:** Review operating system paging and DBMS ACID properties. Practice simple recursion algorithms."
        ),
        "ibm": (
            "### IBM Placement Profile\n"
            "- **Expected Salary Package:**\n"
            "  * Associate System Engineer: INR 4.5 - 6.0 LPA\n"
            "  * Developer/Consultant: INR 7.5 - 12.0 LPA\n"
            "- **Selection Process / Rounds:**\n"
            "  * Round 1: IPAT (Cognitive ability and mathematical/coding logic puzzles).\n"
            "  * Round 2: Technical Interview (Linux CLI, Cloud basics, OOPs, project design patterns).\n"
            "  * Round 3: HR Round.\n"
            "- **Frequently Asked Questions:**\n"
            "  * 'Explain virtual memory in operating systems.'\n"
            "  * 'How do REST API methods (GET, POST, PUT, DELETE) differ?'\n"
            "- **Preparation Tips:** Study basic cloud computing concepts (IaaS, PaaS, SaaS) and Unix shell scripting commands."
        ),
        "oracle": (
            "### Oracle Placement Profile\n"
            "- **Expected Salary Package:**\n"
            "  * Associate Software Engineer: INR 11.0 - 16.0 LPA\n"
            "  * Member Technical Staff (MTS): INR 18.0 - 24.0 LPA\n"
            "- **Selection Process / Rounds:**\n"
            "  * Round 1: Online Assessment (CS Core MCQs: OS, Networking, DBMS; 2 complex coding questions).\n"
            "  * Round 2: Technical Interview Round 1 (Data structures: Trees, Graphs, sorting optimizations).\n"
            "  * Round 3: Technical Interview Round 2 (System design basics, database index structures like B+ Trees).\n"
            "  * Round 4: HR / Behavioral Round.\n"
            "- **Frequently Asked Questions:**\n"
            "  * 'Given a binary tree, print its boundary nodes in anti-clockwise order.'\n"
            "  * 'Explain index structures in Oracle Database.'\n"
            "- **Preparation Tips:** Practice intermediate to hard coding questions. Study tree traversals and graph algorithms."
        ),
        "amazon": (
            "### Amazon Placement Profile\n"
            "- **Expected Salary Package:**\n"
            "  * SDE Intern: INR 50k - 80k / month\n"
            "  * SDE 1 (FTE): INR 28.0 - 45.0 LPA\n"
            "- **Selection Process / Rounds:**\n"
            "  * Round 1: Online Coding Assessment (2 coding questions, Debugging section, and Work Style Simulation).\n"
            "  * Round 2: Technical Interview 1 (Hard DSA, Arrays, Trees, HashMaps optimization).\n"
            "  * Round 3: Technical Interview 2 (System design, concurrency, OOPs class architectures).\n"
            "  * Round 4: Bar Raiser Round (In-depth evaluation on Amazon's Leadership Principles using STAR method).\n"
            "- **Frequently Asked Questions:**\n"
            "  * 'Design a parking lot system implementing object-oriented concepts.'\n"
            "  * 'Find the lowest common ancestor of two nodes in a binary tree.'\n"
            "  * 'Describe a situation where you had to disagree with a teammate but committed to the goal.'\n"
            "- **Preparation Tips:** Memorize the 16 Leadership Principles. Focus on time and space complexity analysis during interviews."
        ),
        "microsoft": (
            "### Microsoft Placement Profile\n"
            "- **Expected Salary Package:**\n"
            "  * FTE SDE 1: INR 32.0 - 48.0 LPA\n"
            "- **Selection Process / Rounds:**\n"
            "  * Round 1: Online Assessment (3 coding challenges on Codility, focusing on correctness and performance).\n"
            "  * Round 2: Technical Round 1 (Dynamic programming, string parsing, sorting complexity).\n"
            "  * Round 3: Technical Round 2 (Design patterns, interface separation, system mock scenarios).\n"
            "  * Round 4: AA Round (As-Appropriate/Director round: problem-solving approaches, culture fit).\n"
            "- **Frequently Asked Questions:**\n"
            "  * 'Write an efficient algorithm to merge K sorted linked lists.'\n"
            "  * 'Design a URL shortener like bit.ly.'\n"
            "- **Preparation Tips:** Write clean, compiling code with edge-case checks. Practice explaining your thought process out loud."
        ),
        "google": (
            "### Google Placement Profile\n"
            "- **Expected Salary Package:**\n"
            "  * Software Engineer (L3): INR 35.0 - 55.0 LPA\n"
            "- **Selection Process / Rounds:**\n"
            "  * Round 1: Coding Screen (1-2 intermediate DSA algorithms, recursive backtracks) [45 mins].\n"
            "  * Round 2: Technical Interview 1 (Graphs BFS/DFS, complex DP, trees optimization).\n"
            "  * Round 3: Technical Interview 2 (Advanced DS: Tries, Segment trees, interval heaps).\n"
            "  * Round 4: Technical Interview 3 (Live system scaling, concurrency locks).\n"
            "  * Round 5: Googleyness & Leadership Round (Behavioral fit, ambiguity management, diversity concepts).\n"
            "- **Frequently Asked Questions:**\n"
            "  * 'Find the longest path in a directed acyclic graph matching a specific sequence constraint.'\n"
            "  * 'How do you handle a scenario with conflicting goals and ambiguous requirements?'\n"
            "- **Preparation Tips:** Practice LeetCode Medium/Hard graphs, backtracking, and heap challenges. Keep code modular."
        )
    }

    # Match target company
    matched_key = "tcs"
    for k in profiles.keys():
        if k in comp_lower or comp_lower in k:
            matched_key = k
            break
            
    return profiles[matched_key]

@mcp.tool()
def get_hiring_trends(role: str) -> str:
    """Returns hiring demand indexes, hiring volumes, and active windows for a placement role.
    
    Args:
        role: The target career role (e.g. Data Analyst, Full Stack Developer...).
    """
    logger.info(f"Retrieving hiring trends for role: {role}")
    role_lower = role.strip().lower()
    
    # Defaults
    demand_index = "8.2 / 10"
    volume = "High"
    window = "July to November"
    forecast = "Increased entry-level hiring across tech service and consulting firms."
    
    if "data analyst" in role_lower:
        demand_index = "8.8 / 10"
        volume = "High"
        window = "September to December"
        forecast = "Strong demand in fintech, consulting, and analytics teams; SQL + BI dashboard tools are mandatory."
    elif "java" in role_lower:
        demand_index = "8.5 / 10"
        volume = "High"
        window = "August to November"
        forecast = "Steady enterprise hiring; Spring Boot microservice architectures are highly weighted."
    elif "python" in role_lower:
        demand_index = "8.3 / 10"
        volume = "Medium-High"
        window = "August to November"
        forecast = "Growth driven by AI integration scripting and backend API services."
    elif "stack" in role_lower:
        demand_index = "9.2 / 10"
        volume = "Very High"
        window = "July to October"
        forecast = "Highest entry-level volume; companies prefer candidates with React/Node/SQL full-stack portfolios."
    elif "qa" in role_lower or "test" in role_lower:
        demand_index = "7.5 / 10"
        volume = "Medium"
        window = "September to January"
        forecast = "Shift towards automation testing skills (Selenium/Playwright); pure manual testing roles are declining."
    elif "support" in role_lower or "it support" in role_lower:
        demand_index = "7.2 / 10"
        volume = "Medium-High"
        window = "October to February"
        forecast = "Constant entry-level volume in cloud support and IT infrastructure maintenance."

    return (
        f"### Hiring Trends for {role}\n"
        f"- **Hiring Demand Index:** {demand_index}\n"
        f"- **Active Hiring Volume:** {volume}\n"
        f"- **Peak Recruitment Window:** {window}\n"
        f"- **Market Forecast:** {forecast}"
    )

@mcp.tool()
def get_placement_statistics(role: str) -> str:
    """Returns average and highest salary packages and typical selection ratios.
    
    Args:
        role: The target career role (e.g. Data Analyst, Software Developer...).
    """
    logger.info(f"Retrieving stats for role: {role}")
    role_lower = role.strip().lower()
    
    # Defaults
    avg_pkg = "INR 8.5 LPA"
    high_pkg = "INR 28.0 LPA"
    ratio = "~8-10% of applicants clear online tests"
    companies = "TCS, Wipro, Capgemini, Infosys"
    
    if "data analyst" in role_lower:
        avg_pkg = "INR 8.0 LPA"
        high_pkg = "INR 24.0 LPA"
        ratio = "~12% selection rate in SQL assessment rounds"
        companies = "Deloitte, Accenture, Fractal Analytics, Mu Sigma"
    elif "java" in role_lower:
        avg_pkg = "INR 9.0 LPA"
        high_pkg = "INR 35.0 LPA"
        ratio = "~10% selection rate in technical coding"
        companies = "Barclays, Capgemini, Cognizant, Oracle"
    elif "python" in role_lower:
        avg_pkg = "INR 8.8 LPA"
        high_pkg = "INR 32.0 LPA"
        ratio = "~10% selection rate in coding tasks"
        companies = "Cisco, Nvidia, Intel, Accenture"
    elif "stack" in role_lower:
        avg_pkg = "INR 11.5 LPA"
        high_pkg = "INR 40.0 LPA"
        ratio = "~8% selection rate in live systems reviews"
        companies = "Amazon, PhonePe, PayU, Walmart, TCS Digital"
    elif "qa" in role_lower or "test" in role_lower:
        avg_pkg = "INR 6.5 LPA"
        high_pkg = "INR 16.0 LPA"
        ratio = "~15% selection rate in automation screens"
        companies = "Wipro, Cognizant, Capgemini, Infosys"
    elif "support" in role_lower or "it support" in role_lower:
        avg_pkg = "INR 5.5 LPA"
        high_pkg = "INR 12.0 LPA"
        ratio = "~18% selection rate in systems diagnositics"
        companies = "HCL, Wipro, DXC Technology, Infosys"
    elif "software developer" in role_lower:
        avg_pkg = "INR 12.0 LPA"
        high_pkg = "INR 52.0 LPA"
        ratio = "~6% selection rate in coding challenges"
        companies = "Amazon, Microsoft, Adobe, TCS Digital, Goldman Sachs"

    return (
        f"### Placement Statistics for {role}\n"
        f"- **Average Entry Salary Package:** {avg_pkg}\n"
        f"- **Highest Placement Package:** {high_pkg}\n"
        f"- **Typical Selection Ratio:** {ratio}\n"
        f"- **Top Recruiters:** {companies}"
    )

@mcp.tool()
def get_aptitude_practice(topic: str) -> str:
    """Returns mock aptitude questions, options, correct answers, and detailed step-by-step solutions.
    
    Args:
        topic: One of the aptitude topics: Quantitative, Logical, Verbal.
    """
    logger.info(f"Retrieving aptitude drills for topic: {topic}")
    topic_lower = topic.strip().lower()
    
    if "quant" in topic_lower or "math" in topic_lower:
        return (
            "### Quantitative Aptitude Practice Mock\n\n"
            "**Question 1: Pipe & Cistern**\n"
            "Pipe A can fill a tank in 12 hours and Pipe B can fill it in 18 hours. If both pipes are opened together, how long will it take to fill the tank?\n"
            "- A) 7 hours\n"
            "- B) 7.2 hours\n"
            "- C) 7.5 hours\n"
            "- D) 8 hours\n"
            "**Correct Answer:** B) 7.2 hours\n"
            "**Detailed Solution:**\n"
            "  * Rate of A = 1/12 of the tank per hour.\n"
            "  * Rate of B = 1/18 of the tank per hour.\n"
            "  * Together rate = 1/12 + 1/18 = (3+2)/36 = 5/36.\n"
            "  * Time taken to fill the tank = 36/5 = 7.2 hours.\n\n"
            "**Question 2: Ratio & Age**\n"
            "The ratio of the ages of a father and his son is 7:3. If the sum of their ages is 60 years, what is the difference in their ages?\n"
            "- A) 20 years\n"
            "- B) 24 years\n"
            "- C) 30 years\n"
            "- D) 32 years\n"
            "**Correct Answer:** C) 30 years\n"
            "**Detailed Solution:**\n"
            "  * Let the father's age be 7x and the son's age be 3x.\n"
            "  * 7x + 3x = 60 => 10x = 60 => x = 6.\n"
            "  * Father's age = 42, Son's age = 18.\n"
            "  * Difference = 42 - 18 = 24 years."
        )
    elif "logic" in topic_lower or "reason" in topic_lower:
        return (
            "### Logical Reasoning Practice Mock\n\n"
            "**Question 1: Coding-Decoding**\n"
            "In a certain code, 'DEVELOPER' is written as 'EFWFMPQFS'. How is 'STUDENT' written in that code?\n"
            "- A) TVVEFOU\n"
            "- B) TUVEFOU\n"
            "- C) TVUFOFU\n"
            "- D) TVUEFOU\n"
            "**Correct Answer:** D) TVUEFOU\n"
            "**Detailed Solution:**\n"
            "  * The pattern is shifting each letter to the next alphabetical character (+1).\n"
            "  * S+1=T, T+1=V, U+1=V, D+1=E, E+1=F, N+1=O, T+1=U. Result = TVVEFOU."
        )
    elif "verbal" in topic_lower or "english" in topic_lower:
        return (
            "### Verbal Ability Practice Mock\n\n"
            "**Question 1: Subject-Verb Agreement**\n"
            "Identify the error in the sentence: 'Every one of the applicants have submitted their files.'\n"
            "- A) Every one of\n"
            "- B) the applicants\n"
            "- C) have submitted\n"
            "- D) their files\n"
            "**Correct Answer:** C) have submitted\n"
            "**Detailed Solution:**\n"
            "  * 'Every one' is a singular indefinite pronoun and requires a singular verb. 'have' must be changed to 'has'."
        )
    else:
        return f"Unknown aptitude topic '{topic}'. Please choose Quantitative, Logical, or Verbal."

@mcp.tool()
def get_interview_patterns(role: str) -> str:
    """Returns the breakdown of selection stages, coding assessments, and round distributions.
    
    Args:
        role: The target career role (e.g. Data Analyst, Software Developer...).
    """
    logger.info(f"Retrieving interview patterns for role: {role}")
    role_lower = role.strip().lower()
    
    # Defaults
    rounds = "Aptitude Assessment (30%), Technical Code Screen (40%), HR Interview (30%)"
    focus = "Basic programming, project presentation, communications."
    
    if "data analyst" in role_lower:
        rounds = "SQL Online Test (30%), Technical Interview (joins, data parsing case) (50%), Partner HR (20%)"
        focus = "SQL, business KPI interpretation, reporting tools."
    elif "java" in role_lower or "python" in role_lower:
        rounds = "CS Fundamentals MCQ (20%), Live Coding (30%), Framework Architecture Interview (Spring/Django) (35%), HR (15%)"
        focus = "Core syntax, OOP structures, framework components, database mapping."
    elif "stack" in role_lower:
        rounds = "Front-end Assessment (20%), Live coding CRUD integration (40%), System Architecture (20%), HR (20%)"
        focus = "React hooks, API integration, database schema mapping."
    elif "qa" in role_lower or "test" in role_lower:
        rounds = "Manual Test Case Writing (30%), Automated Locators Test (Selenium/Playwright) (40%), Technical QA (15%), HR (15%)"
        focus = "Boundary value analysis, locators correctness, testing lifecycles."
    elif "support" in role_lower or "it support" in role_lower:
        rounds = "Technical MCQs (Networking/Hardware) (40%), Live Troubleshooting Drill (40%), HR (20%)"
        focus = "IP subnet diagnostics, command lines, support scenarios."
    elif "software developer" in role_lower:
        rounds = "Online Coding Test (DSA) (40%), Technical Interview 1 (Trees/Recursion) (25%), Technical Interview 2 (System design/DBMS) (20%), HR (15%)"
        focus = "Time/Space complexity, sorting, graph traversal, normalization."

    return (
        f"### Selection & Interview Pattern for {role}\n"
        f"- **Assessment Rounds Distribution:** {rounds}\n"
        f"- **Core Focus Area:** {focus}"
    )

@mcp.tool()
def get_salary_insights(role: str, location: str = "India") -> str:
    """Returns salary packages for entry-level, mid-level, and senior-level roles in a region.
    
    Args:
        role: The target career role (e.g. Data Analyst, Software Developer...).
        location: The geographic region (defaults to India).
    """
    logger.info(f"Retrieving salary insights for role: {role} in location: {location}")
    role_lower = role.strip().lower()
    
    # Defaults
    entry = "INR 3.5 - 5.0 LPA"
    mid = "INR 8.0 - 15.0 LPA"
    sr = "INR 18.0 - 30.0 LPA"
    
    if "data analyst" in role_lower:
        entry = "INR 4.5 - 7.0 LPA"
        mid = "INR 8.5 - 16.0 LPA"
        sr = "INR 18.0 - 32.0 LPA"
    elif "java" in role_lower:
        entry = "INR 4.5 - 8.0 LPA"
        mid = "INR 9.0 - 18.0 LPA"
        sr = "INR 20.0 - 36.0 LPA"
    elif "python" in role_lower:
        entry = "INR 4.5 - 7.5 LPA"
        mid = "INR 9.0 - 17.5 LPA"
        sr = "INR 20.0 - 35.0 LPA"
    elif "stack" in role_lower:
        entry = "INR 6.0 - 10.0 LPA"
        mid = "INR 12.0 - 22.0 LPA"
        sr = "INR 24.0 - 45.0 LPA"
    elif "qa" in role_lower or "test" in role_lower:
        entry = "INR 3.5 - 5.5 LPA"
        mid = "INR 7.0 - 12.0 LPA"
        sr = "INR 14.0 - 24.0 LPA"
    elif "support" in role_lower or "it support" in role_lower:
        entry = "INR 3.0 - 4.5 LPA"
        mid = "INR 6.0 - 10.0 LPA"
        sr = "INR 12.0 - 20.0 LPA"
    elif "software developer" in role_lower:
        entry = "INR 6.5 - 12.0 LPA"
        mid = "INR 14.0 - 28.0 LPA"
        sr = "INR 30.0 - 60.0 LPA"

    return (
        f"### Salary Insights for {role} in {location}\n"
        f"- **Entry-Level (0-2 yrs):** {entry}\n"
        f"- **Mid-Level (3-6 yrs):** {mid}\n"
        f"- **Senior-Level (7+ yrs):** {sr}"
    )

if __name__ == "__main__":
    mcp.run(transport="stdio")
