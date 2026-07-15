# ==========================================================
# AI Career Pilot v1.0
# Developed by Vikas Ravichandran
# Project Type: AI Career Guidance Platform
# Language: Python
# ==========================================================

from pypdf import PdfReader    #to read resume pdf file

#global variables
candidate_name = ""
target_role = ""
ats_score = 0
mock_score = 0


print("=" * 60)
print("              AI CAREER PILOT v1.0")
print("        Your Personal AI Career Assistant")
print("=" * 60)
print("Developed by: Vikas Ravichandran")
print()
print("Welcome to AI Career Pilot!")
print()
print("Helping you become job-ready through:")
print("• ATS Resume Analysis")
print("• AI Mock Interviews")
print("• Career Roadmaps")
print("• Learning Resources")
print("=" * 60)

candidate_name = input("Enter your name: ")
target_role = input("Enter your target role: ").lower()
experience = input("How many years of programming experience do you have? ")

name = candidate_name
role = target_role

print(f"\nGreat! You have {experience} years of programming experience.")

print("\n----------- Candidate Details -----------")
print(f"Name: {name}")
print(f"Target Role: {role}")
print(f"Programming Experience: {experience} years")

# Experience Level
exp = int(experience)

if exp == 0:
    print("You are a fresher. Let's focus on basic programming concepts.")
elif exp <= 2:
    print("You are a beginner. Let's dive into topics.")
elif exp <= 5:
    print("You are an intermediate programmer. Let's focus on advanced topics.")
else:
    print("You are an experienced programmer. Let's focus on system design and architecture.")


# Role Preparation
role = role.lower()
if role == "software engineer":
    print("You will receive DSA and Python questions.")
elif role == "data scientist":
    print("You will receive SQL and Python questions.")
else:
    print("Custom interview will be generated.")

# Welcome Function
def welcome():

    print("\n" + "=" * 60)
    print("              AI CAREER PILOT v1.0")
    print("=" * 60)

# Interview Coach Function
def interview():

    print("\nWelcome to AI Career Pilot!")
    print("Let's begin your interview.")

    questions = [
        "What is Python?",
        "What is a variable in Python?",
        "What is a function in Python?",
        "What is a class in Python?",
        "What is inheritance in Python?",
        "What is polymorphism in Python?"
    ]
    answers = []
    score = 0

    for question in questions:
        answer = input(f"\n{question}\nYour answer: ")
        answers.append(answer)

        if answer.strip() != "":
            score += 1
    print("\n========== Interview Summary Report ==========")

    for i in range(len(questions)):

        print(f"Q{i+1}: {questions[i]}")
        print(f"A{i+1}: {answers[i]}")
    print("\n===================================")
    print(f"Interview Score: {score}/{len(questions)}")

# AI Interview Coach Function
def interview_coach():

    global mock_score

    print("\n==============================")
    print("      AI INTERVIEW COACH")
    print("==============================")

    print(f"\nYour Last Interview Score: {mock_score}/50\n")

    if mock_score >= 40:
        print("★★★★★ Excellent")
        print("You are interview ready!")
        print("Keep practicing and start applying for jobs.")

    elif mock_score >= 30:
        print("★★★★ Very Good")
        print("You have good knowledge.")
        print("Improve your communication and technical explanations.")

    elif mock_score >= 20:
        print("★★★ Good")
        print("Revise core concepts.")
        print("Practice more mock interviews.")

    else:
        print("★★ Needs Improvement")
        print("Learn the fundamentals.")
        print("Practice daily before attending interviews.")
    
# Thank You Function

def thank_you():

    print("\n" + "=" * 60)
    print("      Thank you for using AI Career Pilot v1.0")
    print()
    print("Navigate.")
    print("Learn.")
    print("Succeed.")
    print()
    print(" Your future starts today - make it extraordinary!")
    print()
    print("Developed by")
    print("Vikas Ravichandran")
    print("=" * 60)

# ATS Resume Analyzer Function

def ats_resume_analyzer():
    
    global candidate_name
    global target_role
    global ats_score
    
    print("\n===== ATS Resume Analyzer =====")
    
    candidate_name = input(" Enter your Name:")
    target_role = input(" Enter your target Role:").lower()
    
# Resume Input
    resume_name = input("Enter your resume file name: ")
    try:

        reader = PdfReader(resume_name)
        resume_text = ""
        for page in reader.pages:
            text = page.extract_text()

        if text:
            resume_text += text
        print("\nResume Content:")
        print(resume_text)
    except Exception as e:
        print("Error reading resume:", e)
        return

# Job Description

    print("\nPaste your targeted Job Description.")
    print("Type END on a new line when you are finished.\n")

    lines = []

    while True:
        line = input()

        if line.upper() == "END":
            break

        lines.append(line)

    job_description = "\n".join(lines)

    print(f"\nResume: {resume_name}")
    print(f"\nJob Description:\n{job_description}")

 # Skills Database
    skills_database = [
        "Python",
        "SQL",
        "Machine Learning",
        "Git",
        "Communication",
        "Java",
        "C++",
        "Power BI",
        "Excel",
        "Data Analysis"
    ]

# Automatic Skill Detection code

    user_skills = []
    for skill in skills_database:
       if skill.lower() in resume_text.lower():
           user_skills.append(skill)

    print("\nSkills Found in Resume:")
    print(user_skills)
    
    job_skills = []
    for skill in skills_database:
       if skill.lower() in job_description.lower():
          job_skills.append(skill)
    print("\nSkills Found in Job Description:")
    print(job_skills)
    
 #Resume vs Job Description Skills Comparison     
    matched_skills = []
    missing_skills = []

    for skill in job_skills:
        if skill in user_skills:
            matched_skills.append(skill)
        else:
            missing_skills.append(skill)

#ATS Score 

    if len(job_skills) > 0:
        ats_score = (len(matched_skills) / len(job_skills)) * 100
    else:
        ats_score = 0
        
#ATS Result Display

    print("\n========== ATS RESULT ==========")
    print(f"ATS Score: {ats_score:.2f}%")
    print(f"Skills Matched: {len(matched_skills)}/{len(job_skills)}")

    print("\nMatched Skills:")
    for skill in matched_skills:
        print("-", skill)

    print("\nMissing Skills:")
    for skill in missing_skills:
        print("-", skill)
#suggestions 

    if len(missing_skills) == 0:
        print("\nExcellent! Your resume matches all required skills.")
    else:
        print("\nSuggestions:")
        for skill in missing_skills:
         print(f"Learn {skill} and add it to your resume.")
    # Save ATS Report

    file = open("ats_report.txt", "w", encoding="utf-8")
    file.write("AI Career Pilot ATS Report\n")
    file.write("=" * 40 + "\n")
    file.write(f"Resume: {resume_name}\n")
    file.write(f"ATS Score: {ats_score}%\n\n")
    file.write("Matched Skills:\n")
    for skill in matched_skills:
        file.write(f"- {skill}\n")

    file.write("\nMissing Skills:\n")
    for skill in missing_skills:
        file.write(f"- {skill}\n")

    if len(missing_skills) == 0:
        file.write("\nAmazing! Your resume matches all the required skills for this job description.\n")
    else:
        file.write("\nSuggestions:\n")
        for skill in missing_skills:
            file.write(f"Learn {skill} and add it to your resume.\n")

    file.close()
    
#AI Career Roadmap Function
career_database = {

    "data engineer": {
        "skills": ["Python", "SQL", "PySpark", "Databricks", "Azure", "ETL", "Data Warehouse"],
        "projects": ["ETL Pipeline", "Data Warehouse", "Streaming Pipeline"],
        "certifications": ["Databricks Associate", "Azure Data Engineer"],
        "salary": "₹6 LPA - ₹18 LPA"
    },

    "data scientist": {
        "skills": ["Python", "Machine Learning", "Statistics", "Pandas", "NumPy", "SQL"],
        "projects": ["Prediction Model", "Recommendation System", "Classification Project"],
        "certifications": ["Google Data Analytics", "IBM Data Science"],
        "salary": "₹7 LPA - ₹20 LPA"
    },

    "ai engineer": {
        "skills": ["Python", "Deep Learning", "TensorFlow", "PyTorch", "LLMs"],
        "projects": ["Chatbot", "AI Assistant", "Image Classifier"],
        "certifications": ["Microsoft AI Engineer"],
        "salary": "₹8 LPA - ₹25 LPA"
    },

    "machine learning engineer": {
        "skills": ["Python", "Machine Learning", "Scikit-Learn", "TensorFlow"],
        "projects": ["Fraud Detection", "Prediction Model"],
        "certifications": ["TensorFlow Developer"],
        "salary": "₹8 LPA - ₹22 LPA"
    },

    "software engineer": {
        "skills": ["Python", "Java", "DSA", "OOP", "Git"],
        "projects": ["Library Management System", "Student Management System"],
        "certifications": ["Oracle Java"],
        "salary": "₹5 LPA - ₹15 LPA"
    },

    "python developer": {
        "skills": ["Python", "Flask", "Django", "SQL"],
        "projects": ["REST API", "Web Application"],
        "certifications": ["Python Institute"],
        "salary": "₹4 LPA - ₹12 LPA"
    },

    "java developer": {
        "skills": ["Java", "Spring Boot", "SQL"],
        "projects": ["Banking Application", "Inventory System"],
        "certifications": ["Oracle Java"],
        "salary": "₹5 LPA - ₹14 LPA"
    },

    "full stack developer": {
        "skills": ["HTML", "CSS", "JavaScript", "React", "Node.js", "MongoDB"],
        "projects": ["Portfolio Website", "E-Commerce Website"],
        "certifications": ["Meta Front-End"],
        "salary": "₹5 LPA - ₹15 LPA"
    },

    "frontend developer": {
        "skills": ["HTML", "CSS", "JavaScript", "React"],
        "projects": ["Responsive Website", "Portfolio"],
        "certifications": ["Meta Front-End"],
        "salary": "₹4 LPA - ₹10 LPA"
    },

    "backend developer": {
        "skills": ["Python", "Django", "Flask", "SQL", "APIs"],
        "projects": ["REST API", "Backend Server"],
        "certifications": ["Python Institute"],
        "salary": "₹5 LPA - ₹14 LPA"
    },

    "cloud engineer": {
        "skills": ["AWS", "Azure", "Linux", "Docker"],
        "projects": ["Cloud Deployment", "Cloud Migration"],
        "certifications": ["AWS Cloud Practitioner"],
        "salary": "₹7 LPA - ₹18 LPA"
    },

    "devops engineer": {
        "skills": ["Docker", "Kubernetes", "Jenkins", "Linux", "Git"],
        "projects": ["CI/CD Pipeline", "Docker Deployment"],
        "certifications": ["Docker Associate"],
        "salary": "₹7 LPA - ₹18 LPA"
    },

    "cybersecurity analyst": {
        "skills": ["Networking", "Linux", "Ethical Hacking"],
        "projects": ["Vulnerability Scanner", "Security Audit"],
        "certifications": ["CEH"],
        "salary": "₹6 LPA - ₹18 LPA"
    },

    "data analyst": {
        "skills": ["Excel", "SQL", "Power BI", "Python"],
        "projects": ["Sales Dashboard", "Business Analytics"],
        "certifications": ["Google Data Analytics"],
        "salary": "₹5 LPA - ₹12 LPA"
    },

    "business analyst": {
        "skills": ["SQL", "Excel", "Power BI", "Communication"],
        "projects": ["Business Dashboard", "Requirement Analysis"],
        "certifications": ["CBAP"],
        "salary": "₹6 LPA - ₹15 LPA"
    },

    "android developer": {
        "skills": ["Java", "Kotlin", "Android Studio"],
        "projects": ["Android App", "To-do Application"],
        "certifications": ["Google Android"],
        "salary": "₹5 LPA - ₹14 LPA"
    },

    "ui/ux designer": {
        "skills": ["Figma", "Adobe XD", "Wireframing"],
        "projects": ["Mobile UI", "Website Design"],
        "certifications": ["Google UX Design"],
        "salary": "₹4 LPA - ₹12 LPA"
    },

    "qa engineer": {
        "skills": ["Manual Testing", "Selenium", "Python"],
        "projects": ["Automation Testing", "Test Cases"],
        "certifications": ["ISTQB"],
        "salary": "₹4 LPA - ₹12 LPA"
    }
}
    
#Learning Resources 
learning_database = {

    "data engineer": {
        "courses": ["Microsoft Learn", "Databricks Academy", "Coursera Data Engineering"],
        "practice": ["LeetCode", "HackerRank", "Kaggle"],
        "youtube": ["Krish Naik", "TechTFQ", "Data With Danny", "freeCodeCamp"]
    },

    "data scientist": {
        "courses": ["Google Data Analytics", "IBM Data Science", "Coursera ML"],
        "practice": ["Kaggle", "LeetCode", "HackerRank"],
        "youtube": ["Krish Naik", "CampusX", "CodeBasics", "StatQuest"]
    },

    "ai engineer": {
        "courses": ["DeepLearning.AI", "Microsoft AI Engineer", "Coursera AI"],
        "practice": ["Kaggle", "LeetCode"],
        "youtube": ["Krish Naik", "DeepLearningAI", "freeCodeCamp"]
    },

    "machine learning engineer": {
        "courses": ["TensorFlow Developer", "Coursera ML", "DeepLearning.AI"],
        "practice": ["Kaggle", "LeetCode"],
        "youtube": ["Krish Naik", "CampusX", "StatQuest"]
    },

    "software engineer": {
        "courses": ["CS50", "Coursera Software Engineering", "Udemy"],
        "practice": ["LeetCode", "CodeChef", "HackerRank"],
        "youtube": ["freeCodeCamp", "CodeWithHarry", "Abdul Bari"]
    },

    "python developer": {
        "courses": ["Python for Everybody", "Udemy Python", "Coursera Python"],
        "practice": ["LeetCode", "HackerRank"],
        "youtube": ["Corey Schafer", "CodeWithHarry", "freeCodeCamp"]
    },

    "java developer": {
        "courses": ["Oracle Java", "Udemy Java", "Coursera Java"],
        "practice": ["LeetCode", "HackerRank"],
        "youtube": ["Telusko", "Durga Software", "Programming with Mosh"]
    },

    "full stack developer": {
        "courses": ["The Odin Project", "Meta Front-End", "freeCodeCamp"],
        "practice": ["Frontend Mentor", "LeetCode"],
        "youtube": ["Traversy Media", "Hitesh Choudhary", "CodeWithHarry"]
    },

    "frontend developer": {
        "courses": ["Meta Front-End", "freeCodeCamp", "Scrimba"],
        "practice": ["Frontend Mentor", "LeetCode"],
        "youtube": ["the net ninja", "Traversy Media", "CodeWithHarry"]
    },

    "backend developer": {
        "courses": ["Django Course", "Node.js Course", "Coursera Backend"],
        "practice": ["LeetCode", "HackerRank"],
        "youtube": ["CodeWithHarry", "Programming with Mosh", "freeCodeCamp"]
    },

    "cloud engineer": {
        "courses": ["AWS Skill Builder", "Microsoft Learn", "Google Cloud Skills Boost"],
        "practice": ["AWS Labs", "Azure Labs"],
        "youtube": ["TechWorld with Nana", "freeCodeCamp", "Abhishek Veeramalla"]
    },

    "devops engineer": {
        "courses": ["Docker", "Kubernetes", "Jenkins"],
        "practice": ["Katacoda", "KodeKloud"],
        "youtube": ["TechWorld with Nana", "kodekloud", "Devops Directive"]
    },

    "cybersecurity analyst": {
        "courses": ["Google Cybersecurity", "CEH", "TryHackMe"],
        "practice": ["TryHackMe", "Hack The Box"],
        "youtube": ["Networkchunk", "John Hammond", "David Bombal"]
    },

    "data analyst": {
        "courses": ["Google Data Analytics", "Power BI", "Excel"],
        "practice": ["Kaggle", "SQLBolt"],
        "youtube": ["Alex The Analyst", "CodeBasics", "Krish Naik"]
    },

    "business analyst": {
        "courses": ["Business Analysis", "CBAP", "Power BI"],
        "practice": ["Case Studies", "SQL Practice"],
        "youtube": ["The BA Guide", "CodeBasics", "Simplilearn"]
    },

    "android developer": {
        "courses": ["Android Basics", "Kotlin Bootcamp", "Jetpack Compose"],
        "practice": ["Android Projects", "LeetCode"],
        "youtube": ["Philipp Lackner", "CodingwithMitch", "freeCodeCamp"]
    },

    "ui/ux designer": {
        "courses": ["Google UX Design", "Figma Essentials", "Adobe XD"],
        "practice": ["Figma Challenges", "Daily UI"],
        "youtube": ["DesignCourse", "Flux Academy", "Mizko"]
    },

    "qa engineer": {
        "courses": ["ISTQB", "Selenium", "Automation Testing"],
        "practice": ["Test Automation Projects", "Selenium Practice"],
        "youtube": ["Automation Step by Step", "SDET-QA", "the testing academy"]
    }

}


#function career_roadmap

def AI_career_roadmap():
    print("\n===== AI Career Roadmap =====")
    role = input("Enter your dream role: ").lower()
    if role in career_database:
        role_info = career_database[role]
        print("\n" + "=" * 50)
        print(f"       {role.title()} Career Roadmap")
        print("=" * 50)

        print("\n📚 Skills to Learn")
        for skill in role_info["skills"]:
            print(f"• {skill}")

        print("\n🚀 Recommended Projects")
        for project in role_info["projects"]:
            print(f"• {project}")

        print("\n🏅 Recommended Certifications")
        for cert in role_info["certifications"]:
            print(f"• {cert}")

        print("\n💰 Expected Salary")
        print(role_info["salary"])

        print("\n🎯 Career Tip")
        print("Practice consistently, build real-world projects, and keep your GitHub profile updated.")

    else:
        print("\nSorry! This role is not available in our database yet.")
        
#function learning resource
    
def learning_resources():

    print("\n===== Learning Resources =====")
    role = input("Enter your dream role: ").lower()
    if role in learning_database:
        resource = learning_database[role]

        print("\n📚 Courses")
        for course in resource["courses"]:
            print("-", course)

        print("\n💻 Practice Platforms")
        for site in resource["practice"]:
            print("-", site)

        print("\n🎥 YouTube Channels")
        for channel in resource["youtube"]:
            print("-", channel)

    else:
        print("\nSorry! Learning resources are not available for this role.") 
        
        
#function mock interview

def AI_mock_interview():
    
    global mock_score
    global target_role
    
    print("\n===== AI Mock Interview =====")
    if  target_role == "":
        target_role = input(" Enter target role:").lower()
    role = target_role.strip().lower()
        
    questions_database = {

    "data engineer": [
        "What is ETL?",
        "Explain Data Warehouse.",
        "Difference between SQL and NoSQL.",
        "What is Apache Spark?",
        "Why do you want to become a Data Engineer?"
    ],

    "data scientist": [
        "What is Machine Learning?",
        "Difference between Supervised and Unsupervised Learning.",
        "Explain Overfitting.",
        "What is Pandas?",
        "Tell me about one ML project."
    ],

    "ai engineer": [
        "What is Artificial Intelligence?",
        "Difference between AI and Machine Learning.",
        "What is Deep Learning?",
        "Explain Neural Networks.",
        "What is Generative AI?"
    ],

    "machine learning engineer": [
        "What is Machine Learning?",
        "Explain Feature Engineering.",
        "What is Model Training?",
        "What is Cross Validation?",
        "Explain Random Forest."
    ],

    "software engineer": [
        "What is SDLC?",
        "Explain OOP.",
        "Difference between Stack and Queue.",
        "What is Git?",
        "Tell me about your project."
    ],

    "python developer": [
        "What is Python?",
        "Difference between List and Tuple.",
        "Explain Functions.",
        "What is OOP?",
        "What is Exception Handling?"
    ],

    "java developer": [
        "What is Java?",
        "Explain JVM.",
        "Difference between JDK and JRE.",
        "Explain Inheritance.",
        "What is Exception Handling?"
    ],

    "full stack developer": [
        "What is Full Stack Development?",
        "Difference between Frontend and Backend.",
        "What is React?",
        "What is Node.js?",
        "Explain REST API."
    ],

    "backend developer": [
        "What is Backend Development?",
        "Explain REST API.",
        "Difference between SQL and NoSQL.",
        "What is Authentication?",
        "Explain Database Indexing."
    ],

    "frontend developer": [
        "What is HTML?",
        "What is CSS?",
        "What is JavaScript?",
        "Explain React.",
        "What is Responsive Design?"
    ],

    "cloud engineer": [
        "What is Cloud Computing?",
        "Difference between AWS and Azure.",
        "What is Virtual Machine?",
        "Explain Storage Services.",
        "What is IAM?"
    ],

    "devops engineer": [
        "What is DevOps?",
        "Explain CI/CD.",
        "What is Docker?",
        "What is Kubernetes?",
        "What is Jenkins?"
    ],

    "cybersecurity analyst": [
        "What is Cyber Security?",
        "Explain Firewall.",
        "What is Encryption?",
        "What is Phishing?",
        "What is Malware?"
    ],

    "data analyst": [
        "What is Data Analysis?",
        "Explain SQL Joins.",
        "What is Power BI?",
        "What is Data Cleaning?",
        "What is Excel Pivot Table?"
    ],

    "business analyst": [
        "What is Business Analysis?",
        "Explain Requirement Gathering.",
        "What is SWOT Analysis?",
        "What is KPI?",
        "What is BRD?"
    ],

    "android developer": [
        "What is Android?",
        "What is Android Studio?",
        "Explain Activity Lifecycle.",
        "What is APK?",
        "What is Intent?"
    ],

    "ui/ux designer": [
        "What is UI Design?",
        "What is UX Design?",
        "Explain Wireframe.",
        "What is Figma?",
        "What is User Research?"
    ],

    "qa engineer": [
        "What is Software Testing?",
        "Difference between Manual and Automation Testing.",
        "What is Regression Testing?",
        "What is Selenium?",
        "What is Test Case?"
    ]

}
    
    keyword_database = {

    "data engineer": {
        "What is ETL?": ["extract", "transform", "load", "pipeline", "data"],
        "Explain Data Warehouse.": ["data", "warehouse", "storage", "centralized", "analytics"],
        "Difference between SQL and NoSQL.": ["sql", "nosql", "database", "structured", "unstructured"],
        "What is Apache Spark?": ["spark", "big", "data", "distributed", "processing"],
        "Why do you want to become a Data Engineer?": ["data", "engineer", "etl", "pipeline", "analytics"]
    },

    "data scientist": {
        "What is Machine Learning?": ["machine", "learning", "algorithm", "model", "prediction"],
        "Difference between Supervised and Unsupervised Learning.": ["supervised", "unsupervised", "labels", "clustering", "classification"],
        "Explain Overfitting.": ["overfitting", "model", "training", "accuracy", "generalization"],
        "What is Pandas?": ["pandas", "python", "dataframe", "analysis", "library"],
        "Tell me about one ML project.": ["project", "dataset", "model", "prediction", "algorithm"]
    },

    "machine learning engineer": {
        "What is Machine Learning?": ["machine", "learning", "algorithm", "prediction", "model"],
        "Explain Feature Engineering.": ["feature", "engineering", "selection", "dataset", "preprocessing"],
        "What is Model Training?": ["model", "training", "dataset", "algorithm", "learning"],
        "What is Cross Validation?": ["cross", "validation", "testing", "accuracy", "model"],
        "Explain Random Forest.": ["random", "forest", "decision", "tree", "ensemble"]
    },

    "ai engineer": {
        "What is Artificial Intelligence?": ["artificial", "intelligence", "ai", "machines", "automation"],
        "Difference between AI and Machine Learning.": ["ai", "machine", "learning", "algorithm", "intelligence"],
        "What is Deep Learning?": ["deep", "learning", "neural", "network", "layers"],
        "Explain Neural Networks.": ["neural", "network", "neurons", "weights", "layers"],
        "What is Generative AI?": ["generative", "ai", "llm", "content", "generation"]
    },
    
    "software engineer": {
    "What is SDLC?": ["software", "development", "life", "cycle", "testing"],
    "Explain OOP.": ["object", "class", "inheritance", "polymorphism", "encapsulation"],
    "Difference between Stack and Queue.": ["stack", "queue", "lifo", "fifo", "data"],
    "What is Git?": ["git", "version", "control", "repository", "commit"],
    "Tell me about your project.": ["project", "technology", "solution", "result", "experience"]
},

"python developer": {
    "What is Python?": ["python", "programming", "language", "interpreted", "easy"],
    "Difference between List and Tuple.": ["list", "tuple", "mutable", "immutable", "sequence"],
    "Explain Functions.": ["function", "code", "reuse", "parameters", "return"],
    "What is OOP?": ["object", "class", "inheritance", "polymorphism", "encapsulation"],
    "What is Exception Handling?": ["try", "except", "finally", "error", "exception"]
},

"java developer": {
    "What is Java?": ["java", "object", "oriented", "language", "platform"],
    "Explain JVM.": ["jvm", "bytecode", "virtual", "machine", "execution"],
    "Difference between JDK and JRE.": ["jdk", "jre", "compiler", "runtime", "development"],
    "Explain Inheritance.": ["inheritance", "extends", "parent", "child", "class"],
    "What is Exception Handling?": ["try", "catch", "finally", "exception", "error"]
},

"full stack developer": {
    "What is Full Stack Development?": ["frontend", "backend", "database", "web", "application"],
    "Difference between Frontend and Backend.": ["frontend", "backend", "client", "server", "database"],
    "What is React?": ["react", "javascript", "component", "ui", "virtual"],
    "What is Node.js?": ["node", "javascript", "server", "runtime", "backend"],
    "Explain REST API.": ["rest", "api", "http", "json", "request"]
},

"backend developer": {
    "What is Backend Development?": ["server", "database", "api", "backend", "logic"],
    "Explain REST API.": ["rest", "api", "http", "json", "endpoint"],
    "Difference between SQL and NoSQL.": ["sql", "nosql", "database", "structured", "unstructured"],
    "What is Authentication?": ["authentication", "login", "token", "jwt", "security"],
    "Explain Database Indexing.": ["index", "database", "search", "performance", "query"]
},

"frontend developer": {
    "What is HTML?": ["html", "markup", "web", "structure", "elements"],
    "What is CSS?": ["css", "style", "layout", "design", "responsive"],
    "What is JavaScript?": ["javascript", "programming", "browser", "dynamic", "script"],
    "Explain React.": ["react", "component", "javascript", "ui", "virtual"],
    "What is Responsive Design?": ["responsive", "mobile", "css", "media", "screen"]
},

"cloud engineer": {
    "What is Cloud Computing?": ["cloud", "internet", "services", "scalable", "virtual"],
    "Difference between AWS and Azure.": ["aws", "azure", "cloud", "services", "platform"],
    "What is Virtual Machine?": ["virtual", "machine", "vm", "operating", "system"],
    "Explain Storage Services.": ["storage", "object", "block", "cloud", "data"],
    "What is IAM?": ["iam", "identity", "access", "management", "security"]
},

"devops engineer": {
    "What is DevOps?": ["devops", "development", "operations", "automation", "collaboration"],
    "Explain CI/CD.": ["ci", "cd", "continuous", "integration", "deployment"],
    "What is Docker?": ["docker", "container", "image", "virtualization", "deployment"],
    "What is Kubernetes?": ["kubernetes", "container", "orchestration", "cluster", "pods"],
    "What is Jenkins?": ["jenkins", "automation", "pipeline", "ci", "build"]
},

"cybersecurity analyst": {
    "What is Cyber Security?": ["cyber", "security", "protection", "network", "threat"],
    "Explain Firewall.": ["firewall", "network", "security", "traffic", "filter"],
    "What is Encryption?": ["encryption", "data", "security", "key", "cipher"],
    "What is Phishing?": ["phishing", "email", "fraud", "attack", "scam"],
    "What is Malware?": ["malware", "virus", "trojan", "worm", "software"]
},

"data analyst": {
    "What is Data Analysis?": ["data", "analysis", "insights", "information", "business"],
    "Explain SQL Joins.": ["join", "sql", "inner", "left", "right"],
    "What is Power BI?": ["power", "bi", "dashboard", "visualization", "report"],
    "What is Data Cleaning?": ["cleaning", "missing", "duplicates", "quality", "data"],
    "What is Excel Pivot Table?": ["pivot", "table", "excel", "summary", "analysis"]
},

"business analyst": {
    "What is Business Analysis?": ["business", "analysis", "requirements", "stakeholders", "solution"],
    "Explain Requirement Gathering.": ["requirements", "gathering", "stakeholders", "meeting", "analysis"],
    "What is SWOT Analysis?": ["strength", "weakness", "opportunity", "threat", "analysis"],
    "What is KPI?": ["kpi", "performance", "indicator", "metrics", "business"],
    "What is BRD?": ["brd", "business", "requirement", "document", "project"]
},

"android developer": {
    "What is Android?": ["android", "mobile", "operating", "system", "google"],
    "What is Android Studio?": ["android", "studio", "ide", "development", "app"],
    "Explain Activity Lifecycle.": ["activity", "lifecycle", "create", "resume", "destroy"],
    "What is APK?": ["apk", "android", "package", "application", "install"],
    "What is Intent?": ["intent", "activity", "communication", "android", "navigation"]
},

"ui/ux designer": {
    "What is UI Design?": ["ui", "interface", "design", "visual", "layout"],
    "What is UX Design?": ["ux", "experience", "user", "research", "design"],
    "Explain Wireframe.": ["wireframe", "layout", "prototype", "structure", "design"],
    "What is Figma?": ["figma", "design", "prototype", "collaboration", "ui"],
    "What is User Research?": ["user", "research", "feedback", "testing", "experience"]
},

"qa engineer": {
    "What is Software Testing?": ["testing", "software", "quality", "bugs", "verification"],
    "Difference between Manual and Automation Testing.": ["manual", "automation", "testing", "tools", "scripts"],
    "What is Regression Testing?": ["regression", "testing", "bugs", "changes", "software"],
    "What is Selenium?": ["selenium", "automation", "testing", "webdriver", "browser"],
    "What is Test Case?": ["test", "case", "steps", "expected", "result"]
}

}

    # Convert role to lowercase and remove extra spaces
    role = role.strip().lower()

    # Check whether the role exists
    if role not in questions_database:
        print("\n❌ Sorry! This role is not available.")

        print("\nAvailable Roles:")

        for available_role in questions_database:
            print("-", available_role.title())

        return

    # If the role exists, continue the interview
    questions = questions_database[role]
    score = 0

    for question in questions:

        print("\n" + question)

        answer = input("Your Answer: ").lower()

        matched = 0

        for keyword in keyword_database[role][question]:
            if keyword in answer:
                matched += 1

        if matched == 5:
            print("★★★★★ Excellent")
            score += 10

        elif matched == 4:
            print("★★★★ Very Good")
            score += 8

        elif matched == 3:
            print("★★★ Good")
            score += 6

        elif matched == 2:
            print("★★ Fair")
            score += 4

        else:
            print("★ Needs Improvement")
            score += 2
   
#function resume suggestion
def Resume_Improvement_Suggestions():

    print("\n" + "=" * 50)
    print("      Resume Improvement Suggestions")
    print("=" * 50)

    tips = [
        "Use a clean and professional resume format.",
        "Keep your resume to one page (for freshers).",
        "Add relevant technical skills.",
        "Mention strong academic and personal projects.",
        "Include GitHub and LinkedIn profile links.",
        "Use action verbs like Developed, Built, Designed and Implemented.",
        "Quantify your achievements whenever possible.",
        "Tailor your resume according to the job description.",
        "Include internships and certifications.",
        "Keep your contact details updated.",
        "Avoid grammar and spelling mistakes.",
        "Use ATS-friendly fonts like Arial or Calibri.",
        "Do not include unnecessary personal details.",
        "Highlight your strengths in the summary section.",
        "Proofread your resume before applying."
    ]

    print("\nTop Resume Tips:\n")

    for i, tip in enumerate(tips, start=1):
        print(f"{i}. {tip}")

    print("\nRecommended Resume Sections:")
    print("- Contact Information")
    print("- Professional Summary")
    print("- Technical Skills")
    print("- Projects")
    print("- Internship")
    print("- Education")
    print("- Certifications")
    print("- Achievements")

    print("\nGood luck! A strong resume increases your chances of getting shortlisted.")
    
#final career report
   
def final_career_report():

    global candidate_name
    global target_role
    global ats_score
    global mock_score

    print("\n" + "="*50)
    print("          AI CAREER PILOT")
    print("         FINAL REPORT")
    print("="*50)
    print(f"\nCandidate Name : {candidate_name}")
    print(f"Target Role    : {target_role.title()}")
    print(f"\nATS Score      : {ats_score:.2f}/100")
    print(f"Interview Score: {mock_score}/50")
    
    overall = (ats_score + (mock_score * 2)) / 2
    print(f"\nOverall Score  : {overall:.2f}/100")

    if overall >= 90:
        rating = "★★★★★ Outstanding"
    elif overall >= 80:
        rating = "★★★★ Excellent"
    elif overall >= 70:
        rating = "★★★ Very Good"
    elif overall >= 60:
        rating = "★★ Good"
    else:
        rating = "★ Needs Improvement"

    print(f"Rating         : {rating}")
    
    print("\nRecommendation")

    if overall >= 80:
        print("✅ You are job-ready.")
        print("✅ Start applying for internships and jobs.")
        print("✅ Continue solving interview questions.")

    elif overall >= 60:
        print("⚡ Improve your missing skills.")
        print("⚡ Build one more project.")
        print("⚡ Practice mock interviews.")

    else:
        print("⚠ Learn the fundamentals.")
        print("⚠ Improve your resume.")
        print("⚠ Practice coding daily.")
        
    report = open("career_report.txt", "w", encoding="utf-8")
    report.write("AI CAREER PILOT FINAL REPORT\n")
    report.write("="*40 + "\n")
    report.write(f"Candidate : {candidate_name}\n")
    report.write(f"Role      : {target_role}\n")
    report.write(f"\nATS Score : {ats_score:.2f}\n")
    report.write(f"Interview : {mock_score}/50\n")
    report.write(f"Overall   : {overall:.2f}\n")
    report.write(f"Rating    : {rating}\n")
    report.close()
    print("\n✔ Career Report Saved Successfully.")
    
    
# Main Menu Loop

while True:
    welcome()

    print("\n📝 1. ATS Resume Analyzer")
    print("🛠️  2. Resume Improvement Suggestions")
    print("🛣  3. AI Career Roadmap")
    print("🎓 4. Learning Resources")
    print("🎭 5. AI Mock Interview")
    print("🛰️  6. AI Interview Coach")
    print("🧾 7. Final Career Report")
    print("⛔ 8. Exit")

    choice = input("\nEnter your choice (1-8): ")

    if choice == "1":
        ats_resume_analyzer()

    elif choice == "2":
        Resume_Improvement_Suggestions()

    elif choice == "3":
        AI_career_roadmap()

    elif choice == "4":
        learning_resources()

    elif choice == "5":
        AI_mock_interview()

    elif choice == "6":
        interview_coach()

    elif choice == "7":
        final_career_report()

    elif choice == "8":
        thank_you()
        break

    else:
        print("\nInvalid choice! Please enter 1, 2, 3, 4, 5, 6, 7, or 8.")