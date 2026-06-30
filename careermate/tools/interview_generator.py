import logging
from typing import List, Dict, Any

# Setup module-level logging
logger = logging.getLogger("careermate.tools.interview_generator")
logging.basicConfig(level=logging.INFO)

def generate_interview_questions(
    target_role: str, 
    skill_gaps: List[str], 
    include_aptitude: bool = False
) -> Dict[str, Any]:
    """Generates standard placement questions prioritizing technical topics, followed by HR and optional Aptitude.
    
    Args:
        target_role: The target placement career track (e.g. Data Analyst, Software Developer...).
        skill_gaps: Gaps currently identified to help filter matching questions.
        include_aptitude: If True, appends aptitude questions. If False, excludes them.
        
    Returns:
        A dictionary containing:
            - role (str)
            - questions (List[Dict[str, Any]]): List of interview question objects containing:
                - question (str)
                - expected_answer (str)
                - difficulty (str): 'Easy', 'Medium', or 'Hard'
                - tips (str): Preparation tips or STAR guidelines.
                - category (str): 'Technical', 'Behavioral', or 'Aptitude'
    """
    logger.info(f"Generating interview questions. Role: {target_role}, Gaps: {len(skill_gaps)}, Aptitude: {include_aptitude}")
    
    role_lower = target_role.strip().lower()
    questions_list = []
    
    # 1. Complete Technical Pools for All 7 Roles
    tech_pool = {
        "data analyst": [
            {
                "question": "Explain the difference between WHERE and HAVING clauses in SQL. Can they be used together?",
                "expected_answer": "WHERE filters rows before grouping/aggregations occur. HAVING filters aggregated group results after GROUP BY. Yes, they can be used together; WHERE filters rows first, then GROUP BY executes, and finally HAVING filters groups.",
                "difficulty": "Easy",
                "tips": "Provide a simple query example showing both clauses together to demonstrate practical syntax knowledge.",
                "category": "Technical (SQL)"
            },
            {
                "question": "What are SQL Window Functions? Explain ROW_NUMBER(), RANK(), and DENSE_RANK() with an example.",
                "expected_answer": "Window functions perform calculations across a set of table rows related to the current row. ROW_NUMBER() assigns consecutive unique integers. RANK() assigns rank numbers but leaves gaps if there are ties (e.g. 1, 2, 2, 4). DENSE_RANK() assigns ranks without gaps (e.g. 1, 2, 2, 3).",
                "difficulty": "Medium",
                "tips": "Mention the OVER(PARTITION BY... ORDER BY...) clause; it is the core syntax structure of window functions.",
                "category": "Technical (SQL)"
            },
            {
                "question": "How do you handle missing or null values in a Pandas DataFrame during analysis?",
                "expected_answer": "Identify nulls using df.isnull().sum(). Handle them by dropping rows/columns (df.dropna()), or imputing values (df.fillna()) with the mean, median, mode, or a placeholder constant depending on the context.",
                "difficulty": "Medium",
                "tips": "Explain the business implications of deleting data vs imputing (e.g., dropping data can introduce bias).",
                "category": "Technical (Python/Pandas)"
            },
            {
                "question": "What is A/B Testing, and how do you determine if a test results in statistical significance?",
                "expected_answer": "A/B Testing is a randomized experiment comparing two versions (A and B) of a variable. We measure statistical significance by running hypothesis tests (like t-tests) and evaluating the p-value. If the p-value is less than the significance level (typically alpha = 0.05), we reject the null hypothesis.",
                "difficulty": "Hard",
                "tips": "Mention type I and type II errors, power of the test, and sample size calculation to impress the interviewer.",
                "category": "Technical (Statistics)"
            }
        ],
        "software developer": [
            {
                "question": "How do you detect a loop in a singly linked list? What is the space and time complexity?",
                "expected_answer": "Use Floyd's Cycle-Finding Algorithm (also called the Tortoise and Hare algorithm). You maintain two pointers: a slow pointer moving 1 step and a fast pointer moving 2 steps. If they meet, a cycle exists. Time complexity is O(N), space complexity is O(1).",
                "difficulty": "Medium",
                "tips": "Trace the code verbally, demonstrating why the fast pointer will eventually catch up with the slow pointer inside the loop.",
                "category": "Technical (DSA)"
            },
            {
                "question": "Explain the OOP concept of Polymorphism. What is the difference between overloading and overriding?",
                "expected_answer": "Polymorphism allows objects to take multiple forms. Method Overloading (Compile-time) is when multiple methods have the same name but different signatures within the same class. Method Overriding (Run-time) is when a subclass overrides a method from its superclass with the exact same signature.",
                "difficulty": "Easy",
                "tips": "Give a simple code snippet or real-world analogy (e.g. a person speaking differently to a boss vs a friend).",
                "category": "Technical (OOPs)"
            },
            {
                "question": "What is normalization in DBMS? Explain 1NF, 2NF, 3NF, and BCNF.",
                "expected_answer": "Normalization organizes data to reduce redundancy and anomalies. 1NF: Atomic values. 2NF: In 1NF and no partial dependencies (every non-key attributes depends on the whole primary key). 3NF: In 2NF and no transitive dependencies. BCNF: For every dependency X->Y, X must be a super key.",
                "difficulty": "Medium",
                "tips": "Explain normalization as a tradeoff between data integrity (normalized) and query read speed (denormalized).",
                "category": "Technical (DBMS)"
            },
            {
                "question": "What is a deadlock in OS? What are the four necessary conditions for a deadlock to occur?",
                "expected_answer": "A deadlock is a state where processes are blocked because each is holding a resource and waiting for another resource held by another process. Conditions: 1. Mutual Exclusion, 2. Hold and Wait, 3. No Preemption, 4. Circular Wait.",
                "difficulty": "Hard",
                "tips": "Mention prevention strategies (e.g. resource ordering) and Banker's algorithm for avoidance.",
                "category": "Technical (Operating Systems)"
            }
        ],
        "java developer": [
            {
                "question": "What is the difference between HashMap and HashTable in Java?",
                "expected_answer": "HashMap is non-synchronized (not thread-safe), allows one null key and multiple null values, and is faster. HashTable is synchronized (thread-safe), does not allow null keys/values, and is slower.",
                "difficulty": "Easy",
                "tips": "If thread safety is needed in Java, recommend ConcurrentHashMap over HashTable for better performance.",
                "category": "Technical (Java Core)"
            },
            {
                "question": "Explain Java JVM Memory architecture. What is stored in the Heap vs Stack?",
                "expected_answer": "JVM splits memory into Stack (stores local variables, method call blocks, reference variables) and Heap (stores actual objects created with the 'new' keyword). Heap memory is shared among threads and managed by Garbage Collection, while stack memory is thread-specific.",
                "difficulty": "Medium",
                "tips": "Discuss OutOfMemoryError (Heap exhaustion) vs StackOverflowError (recursive calls).",
                "category": "Technical (JVM)"
            },
            {
                "question": "What is the Spring Boot autoconfiguration mechanism? How does `@SpringBootApplication` work?",
                "expected_answer": "@SpringBootApplication combines three annotations: @Configuration, @EnableAutoConfiguration (scans classpath libraries and sets up beans automatically based on jar files), and @ComponentScan (scans components/beans in package directories).",
                "difficulty": "Hard",
                "tips": "Mention `application.properties` can override these autoconfigured beans on startup.",
                "category": "Technical (Spring Boot)"
            }
        ],
        "python developer": [
            {
                "question": "What is the difference between lists and tuples in Python? When would you prefer a tuple?",
                "expected_answer": "Lists are mutable (can be changed after creation), defined with brackets []. Tuples are immutable (cannot be modified), defined with parentheses (). Prefer tuples for write-only data structures (saves memory) and for dictionary keys since they are hashable.",
                "difficulty": "Easy",
                "tips": "Explain that tuples protect data integrity by preventing inadvertent changes in large applications.",
                "category": "Technical (Python Core)"
            },
            {
                "question": "What are Decorators in Python? Write a simple execution timing decorator.",
                "expected_answer": "Decorators are functions that take another function as an argument, extend its behavior without modifying it, and return a wrapper function. They utilize closures to modify function inputs/outputs dynamically.",
                "difficulty": "Medium",
                "tips": "Mention wrap decorators from `functools` to preserve target function docstrings and metadata.",
                "category": "Technical (Python Advanced)"
            },
            {
                "question": "Explain the request lifecycle in a FastAPI application, and how Pydantic is used for validation.",
                "expected_answer": "FastAPI parses request JSON payload using Pydantic models. If the input doesn't match the defined types, FastAPI automatically throws a 422 Unprocessable Entity response before executing endpoint controllers, guaranteeing safe type casting.",
                "difficulty": "Hard",
                "tips": "Highlight the use of async def to allow concurrent I/O task completions in FastAPI routes.",
                "category": "Technical (FastAPI)"
            }
        ],
        "full stack developer": [
            {
                "question": "Explain state management in React. What is the difference between props and state?",
                "expected_answer": "Props (properties) are read-only variables passed from parent to child components to configure them. State is local, mutable data managed internally within a component that triggers a UI re-render when updated via set-state functions.",
                "difficulty": "Easy",
                "tips": "Contrast local state with global state solutions like Context API or Redux for large client applications.",
                "category": "Technical (React)"
            },
            {
                "question": "How does the Node.js Event Loop work? Is Node.js single-threaded or multi-threaded?",
                "expected_answer": "Node.js runs on a single main thread to execute JavaScript using an Event Loop. However, tasks like file system operations, database calls, or encryption are delegated to a pool of background threads (libuv worker pool). The event loop coordinates callbacks when those async operations complete.",
                "difficulty": "Hard",
                "tips": "Explain that single-threaded execution makes Node.js lightweight and great for I/O bound apps but poor for CPU intensive math.",
                "category": "Technical (Node.js)"
            },
            {
                "question": "What is JWT (JSON Web Token) authentication? Describe its structure and how it is secured.",
                "expected_answer": "JWT is a stateless client authentication token. It has 3 parts separated by dots: Header (algorithm), Payload (claims like user_id, expiry), and Signature (header + payload encrypted with a server secret). If the payload is modified on the client, the server signature check fails.",
                "difficulty": "Medium",
                "tips": "Emphasize that JWT payloads are only base64 encoded (not encrypted), so sensitive info like passwords must never be stored inside it.",
                "category": "Technical (API Security)"
            }
        ],
        "qa/test engineer": [
            {
                "question": "What is the difference between Black Box Testing and White Box Testing?",
                "expected_answer": "Black Box testing checks functional requirements without looking at internal source code (done by QA). White Box testing checks internal logical structures, paths, loops, and conditions of the source code (done by Developers).",
                "difficulty": "Easy",
                "tips": "Mention Grey Box testing as a mix of both (e.g. testing with database access but no code access).",
                "category": "Technical (Manual Testing)"
            },
            {
                "question": "What is the Page Object Model (POM) in Selenium? Why is it recommended?",
                "expected_answer": "Page Object Model (POM) is a design pattern in test automation where each web page has an associated Page Class containing locator references and page action methods. It isolates tests from locator changes, making tests modular, reusable, and easy to maintain.",
                "difficulty": "Medium",
                "tips": "Explain how POM reduces code duplication (DRY principle) across test suites.",
                "category": "Technical (Selenium)"
            },
            {
                "question": "Explain the difference between Implicit Wait and Explicit Wait in Selenium.",
                "expected_answer": "Implicit Wait sets a global timeout for the WebDriver to poll the DOM for all elements before throwing NoSuchElementException. Explicit Wait pauses test execution on a specific element until an Expected Condition (like visibility, clickability) is met, which is faster and cleaner.",
                "difficulty": "Medium",
                "tips": "Advise against mixing both waits as it can cause unpredictable timeout lengths.",
                "category": "Technical (Selenium)"
            }
        ],
        "it support engineer": [
            {
                "question": "A user complains that they cannot access a website, but other colleagues in the office can. How do you troubleshoot this?",
                "expected_answer": "1. Check the local network cable and IP configurations. 2. Ping the router gateway. 3. Check DNS settings: run 'nslookup website.com'. 4. Run 'ipconfig /flushdns' to clear bad DNS cache. 5. Clear browser cookies/cache or try private browsing.",
                "difficulty": "Easy",
                "tips": "List commands logically: ping gateway -> nslookup -> flushdns -> browser tools.",
                "category": "Technical (Troubleshooting)"
            },
            {
                "question": "What is the difference between DNS and DHCP? Explain their standard ports.",
                "expected_answer": "DHCP (Dynamic Host Configuration Protocol) assigns dynamic IP addresses, gateways, and subnet configurations automatically (Ports 67, 68). DNS (Domain Name System) translates domain names (e.g. google.com) to numeric IP addresses (Port 53).",
                "difficulty": "Easy",
                "tips": "Mention that DNS runs primarily on UDP for fast queries, falling back to TCP for zone transfers.",
                "category": "Technical (Networking)"
            },
            {
                "question": "What is an Active Directory Domain Controller? Explain the role of Group Policy Objects (GPOs).",
                "expected_answer": "A Domain Controller is a server that manages security authentication and directory listings in a Windows network. Group Policy Objects (GPOs) allow administrators to configure central rules (password complexity, desktop settings, blocking USB drives) across all active machines.",
                "difficulty": "Medium",
                "tips": "Mention that GPOs are updated periodically and can be forced manually using 'gpupdate /force'.",
                "category": "Technical (Active Directory)"
            }
        ]
    }
    
    # 2. Behavioral HR questions (Positioned at the end)
    behavioral_pool = [
        {
            "question": "Tell me about yourself. What are your strengths, and how do they align with this role?",
            "expected_answer": "Introduce your current education, highlight 1 key project or internship, list 2 strengths relevant to the role, and explain why this company fits your target career goals. Keep it under 2 minutes.",
            "difficulty": "Easy",
            "tips": "Avoid repeating your resume verbatim. Focus on your passion, achievements, and willingness to learn.",
            "category": "Behavioral (HR)"
        },
        {
            "question": "Describe a scenario where you faced conflict in a college group project. How did you resolve it?",
            "expected_answer": "Use the STAR method: Describe the conflict (disagreement over tech stack or timeline), state the action you took (set up a meeting, reviewed pros/cons objectively, compromises reached), and present the positive result.",
            "difficulty": "Medium",
            "tips": "Do not criticize your peers. Focus on your communication, empathy, and problem-solving actions.",
            "category": "Behavioral (HR)"
        }
    ]

    # 3. Aptitude Questions Pool (Quant, Logical, Verbal)
    aptitude_pool = [
        {
            "question": "A train passes a station platform in 36 seconds and a man standing on the platform in 20 seconds. If the speed of the train is 54 km/hr, what is the length of the platform?",
            "expected_answer": "Train speed = 54 * (5/18) = 15 m/s. Train length = speed * time to pass man = 15 * 20 = 300m. Total distance passing platform (train length + platform length) = speed * time = 15 * 36 = 540m. Platform length = 540 - 300 = 240 meters.",
            "difficulty": "Medium",
            "tips": "Ensure you convert the speed from km/hr to m/s first using the 5/18 multiplier.",
            "category": "Aptitude (Quantitative)"
        },
        {
            "question": "Find the missing term in the sequence: 4, 9, 25, 49, 121, ___",
            "expected_answer": "The sequence terms are the squares of consecutive prime numbers: 2^2=4, 3^2=9, 5^2=25, 7^2=49, 11^2=121. The next prime number is 13. So, 13^2 = 169. (Answer: 169)",
            "difficulty": "Medium",
            "tips": "Check differences first; if they aren't linear, test squares, cubes, or sequences of prime numbers.",
            "category": "Aptitude (Logical)"
        }
    ]

    # Resolve target technical pool
    resolved_key = "software developer"
    for k in tech_pool.keys():
        if k in role_lower or role_lower in k:
            resolved_key = k
            break
            
    active_tech_questions = tech_pool[resolved_key]
    
    # Prioritize technical questions matching gaps first, then regular tech questions
    added_questions = []
    
    for q in active_tech_questions:
        matches_gap = False
        for gap in skill_gaps:
            gap_words = gap.lower().split()
            if any(word in q["question"].lower() or word in q["category"].lower() for word in gap_words if len(word) > 2):
                matches_gap = True
                break
        if matches_gap:
            questions_list.append(q)
            added_questions.append(q["question"])
            
    # Top off with remaining technical questions
    for q in active_tech_questions:
        if q["question"] not in added_questions:
            questions_list.append(q)
            added_questions.append(q["question"])
            
    # Limit technical questions to maximum of 4
    questions_list = questions_list[:4]
    
    # Append behavioral HR questions at the end
    questions_list.extend(behavioral_pool)
    
    # Append aptitude practice only if include_aptitude is explicitly set
    if include_aptitude:
        questions_list.extend(aptitude_pool)
        
    logger.info(f"Generated {len(questions_list)} interview questions.")
    return {
        "role": target_role,
        "questions": questions_list
    }
