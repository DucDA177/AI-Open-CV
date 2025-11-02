import json
import random
from datetime import datetime, timedelta
from typing import List, Dict, Any
from faker import Faker
from ..schemas import (
    CVData, JobDescription, CareerGuide, CompanyProfile, MarketTrend,
    SkillLevel, ExperienceLevel, Industry
)

fake = Faker()

class MockDataGenerator:
    """Generate realistic mock data for RAG system"""
    
    def __init__(self):
        self.fake = Faker()
        self.tech_skills = {
            "software_development": [
                "Python", "Java", "C++", "C#", "JavaScript", "TypeScript", "Go", "Rust",
                "Django", "Flask", "Spring Boot", "React", "Vue.js", "Angular", "Node.js",
                "SQL", "PostgreSQL", "MySQL", "MongoDB", "Redis", "Docker", "Kubernetes"
            ],
            "data_science": [
                "Python", "R", "SQL", "Pandas", "NumPy", "Scikit-learn", "TensorFlow", "PyTorch",
                "Apache Spark", "Hadoop", "Tableau", "Power BI", "MLflow", "Kubernetes"
            ],
            "devops": [
                "Docker", "Kubernetes", "AWS", "Azure", "GCP", "Terraform", "Ansible", "Jenkins",
                "GitLab CI", "GitHub Actions", "Prometheus", "Grafana", "Linux", "Bash"
            ],
            "cybersecurity": [
                "Network Security", "Penetration Testing", "SIEM", "Firewalls", "IDS/IPS",
                "Cryptography", "Risk Assessment", "Compliance", "Python", "Bash"
            ],
            "mobile_development": [
                "Swift", "Kotlin", "Java", "React Native", "Flutter", "iOS SDK", "Android SDK",
                "Firebase", "REST APIs", "Git"
            ],
            "web_development": [
                "HTML", "CSS", "JavaScript", "TypeScript", "React", "Vue.js", "Angular",
                "Node.js", "Express.js", "MongoDB", "PostgreSQL", "Docker", "AWS"
            ],
            "ai_ml": [
                "Python", "TensorFlow", "PyTorch", "Scikit-learn", "Keras", "OpenCV",
                "NLP", "Computer Vision", "Reinforcement Learning", "MLOps"
            ],
            "cloud_computing": [
                "AWS", "Azure", "GCP", "Docker", "Kubernetes", "Terraform", "Ansible",
                "CI/CD", "Microservices", "Serverless"
            ]
        }
        
        self.companies = [
            "TechCorp Vietnam", "FPT Software", "TMA Solutions", "KMS Technology",
            "Luxoft", "NashTech", "Rikkeisoft", "Sutrix Solutions",
            "Axon Active", "ELCA Vietnam", "KMS Healthcare", "Toshiba Software"
        ]
        
        self.positions = {
            "software_development": [
                "Backend Developer", "Frontend Developer", "Full-stack Developer",
                "Software Engineer", "DevOps Engineer", "QA Engineer"
            ],
            "data_science": [
                "Data Scientist", "Data Analyst", "Machine Learning Engineer",
                "Business Intelligence Analyst", "Data Engineer"
            ],
            "devops": ["DevOps Engineer", "Site Reliability Engineer", "Cloud Engineer"],
            "cybersecurity": ["Security Analyst", "Penetration Tester", "Security Engineer"],
            "mobile_development": ["iOS Developer", "Android Developer", "Mobile Developer"],
            "web_development": ["Frontend Developer", "Full-stack Developer", "Web Developer"],
            "ai_ml": ["AI Engineer", "ML Engineer", "Computer Vision Engineer"],
            "cloud_computing": ["Cloud Engineer", "Cloud Architect", "DevOps Engineer"]
        }
    
    def generate_cv_data(self, count: int = 500) -> List[CVData]:
        """Generate mock CV data"""
        cvs = []
        for i in range(count):
            industry = random.choice(list(Industry))
            exp_level = random.choice(list(ExperienceLevel))
            
            cv = CVData(
                id=f"cv_{i+1:04d}",
                full_name=self.fake.name(),
                email=self.fake.email(),
                phone=self.fake.phone_number(),
                location=f"{self.fake.city()}, Vietnam",
                summary=self._generate_summary(industry, exp_level),
                skills=self._generate_skills(industry),
                experience=self._generate_experience(exp_level),
                education=self._generate_education(),
                projects=self._generate_projects(industry),
                certifications=self._generate_certifications(industry),
                languages=self._generate_languages(),
                industry=industry,
                experience_level=exp_level,
                salary_expectation=random.randint(1000, 5000) * 1000,  # VND
                availability=random.choice(["immediately", "2 weeks", "1 month", "3 months"]),
                created_at=self.fake.date_time_between(start_date="-2y", end_date="now")
            )
            cvs.append(cv)
        return cvs
    
    def generate_job_descriptions(self, count: int = 1000) -> List[JobDescription]:
        """Generate mock job descriptions"""
        jds = []
        for i in range(count):
            industry = random.choice(list(Industry))
            exp_level = random.choice(list(ExperienceLevel))
            company = random.choice(self.companies)
            
            jd = JobDescription(
                id=f"jd_{i+1:04d}",
                company=company,
                position=random.choice(self.positions[industry]),
                location=f"{self.fake.city()}, Vietnam",
                industry=industry,
                required_experience=exp_level,
                salary_range={
                    "min": random.randint(1500, 3000) * 1000,
                    "max": random.randint(3000, 8000) * 1000
                },
                required_skills=self._generate_required_skills(industry),
                preferred_skills=self._generate_preferred_skills(industry),
                responsibilities=self._generate_responsibilities(industry),
                qualifications=self._generate_qualifications(exp_level),
                benefits=self._generate_benefits(),
                company_description=self._generate_company_description(company),
                application_deadline=self.fake.future_date(end_date="+60d"),
                remote_policy=random.choice(["full_remote", "hybrid", "onsite"]),
                created_at=self.fake.date_time_between(start_date="-3m", end_date="now")
            )
            jds.append(jd)
        return jds
    
    def generate_career_guides(self, count: int = 50) -> List[CareerGuide]:
        """Generate mock career guidance content"""
        guides = []
        categories = ["interview", "cv_writing", "skill_development", "career_path"]
        
        for i in range(count):
            category = random.choice(categories)
            industry = random.choice(list(Industry))
            exp_levels = random.sample(list(ExperienceLevel), random.randint(1, 3))
            
            guide = CareerGuide(
                id=f"guide_{i+1:03d}",
                title=self._generate_guide_title(category, industry),
                category=category,
                content=self._generate_guide_content(category, industry),
                target_audience=exp_levels,
                industry_focus=[industry],
                key_points=self._generate_key_points(category),
                created_at=self.fake.date_time_between(start_date="-1y", end_date="now")
            )
            guides.append(guide)
        return guides
    
    def generate_company_profiles(self, count: int = 30) -> List[CompanyProfile]:
        """Generate mock company profiles"""
        profiles = []
        for i, company in enumerate(random.sample(self.companies, min(count, len(self.companies)))):
            industry = random.choice(list(Industry))
            
            profile = CompanyProfile(
                id=f"company_{i+1:03d}",
                name=company,
                industry=industry,
                size=random.choice(["startup", "small", "medium", "large", "enterprise"]),
                location=f"{self.fake.city()}, Vietnam",
                description=self._generate_company_description(company),
                culture=self._generate_company_culture(),
                tech_stack=random.sample(self.tech_skills[industry], random.randint(5, 10)),
                hiring_process=self._generate_hiring_process(),
                benefits=self._generate_benefits(),
                interview_questions=self._generate_interview_questions(industry),
                employee_reviews=self._generate_employee_reviews(),
                created_at=self.fake.date_time_between(start_date="-2y", end_date="now")
            )
            profiles.append(profile)
        return profiles
    
    def generate_market_trends(self, count: int = 20) -> List[MarketTrend]:
        """Generate mock market trends"""
        trends = []
        categories = ["salary", "skills", "hiring", "industry"]
        
        for i in range(count):
            category = random.choice(categories)
            industry = random.choice(list(Industry))
            exp_level = random.choice(list(ExperienceLevel))
            
            trend = MarketTrend(
                id=f"trend_{i+1:03d}",
                title=self._generate_trend_title(category, industry),
                category=category,
                data=self._generate_trend_data(category, industry),
                insights=self._generate_trend_insights(category, industry),
                source=random.choice(["VietnamWorks", "TopCV", "ITviec", "LinkedIn"]),
                date=self.fake.date_time_between(start_date="-6m", end_date="now"),
                industry=industry,
                experience_level=exp_level
            )
            trends.append(trend)
        return trends
    
    # Helper methods for data generation
    def _generate_summary(self, industry: Industry, exp_level: ExperienceLevel) -> str:
        summaries = {
            "software_development": {
                "junior": "Passionate junior developer with strong foundation in programming concepts and eagerness to learn modern technologies.",
                "mid": "Experienced software developer with 3+ years in building scalable applications and collaborating in agile teams.",
                "senior": "Senior software engineer with 7+ years expertise in system architecture, team leadership, and delivering complex projects.",
                "lead": "Technical lead with 10+ years experience in driving engineering excellence, mentoring teams, and strategic technical planning."
            }
        }
        return summaries.get(industry.value, {}).get(exp_level.value, "Experienced professional seeking new challenges.")
    
    def _generate_skills(self, industry: Industry) -> List[Dict[str, Any]]:
        skills = []
        industry_skills = self.tech_skills.get(industry.value, [])
        num_skills = random.randint(8, 15)
        
        # Ensure we don't try to sample more skills than available
        available_skills = min(num_skills, len(industry_skills))
        if available_skills > 0:
            for skill in random.sample(industry_skills, available_skills):
                skills.append({
                    "name": skill,
                    "level": random.choice(list(SkillLevel)),
                    "years": random.randint(1, 8)
                })
        return skills
    
    def _generate_experience(self, exp_level: ExperienceLevel) -> List[Dict[str, Any]]:
        num_jobs = {"junior": 1, "mid": 2, "senior": 3, "lead": 4}[exp_level.value]
        experiences = []
        
        for i in range(num_jobs):
            experiences.append({
                "company": random.choice(self.companies),
                "position": f"{exp_level.value.title()} Developer",
                "duration": f"{2020 + i} - {2022 + i}",
                "description": f"Developed and maintained software applications using modern technologies. Collaborated with cross-functional teams to deliver high-quality solutions."
            })
        return experiences
    
    def _generate_education(self) -> List[Dict[str, Any]]:
        return [{
            "institution": random.choice(["Hanoi University of Science and Technology", 
                                        "University of Science - VNU HCMC", 
                                        "Posts and Telecommunications Institute of Technology"]),
            "degree": random.choice(["Bachelor of Computer Science", "Bachelor of Software Engineering"]),
            "year": random.randint(2015, 2022)
        }]
    
    def _generate_projects(self, industry: Industry) -> List[Dict[str, Any]]:
        projects = []
        for i in range(random.randint(2, 4)):
            projects.append({
                "name": f"{industry.value.title()} Project {i+1}",
                "description": f"Developed a {industry.value} solution using modern technologies and best practices.",
                "technologies": random.sample(self.tech_skills[industry.value], random.randint(3, 6))
            })
        return projects
    
    def _generate_certifications(self, industry: Industry) -> List[str]:
        certs = {
            "software_development": ["AWS Certified Developer", "Google Cloud Professional Developer"],
            "data_science": ["Google Data Analytics", "AWS Certified Data Analytics"],
            "devops": ["AWS Certified DevOps Engineer", "Kubernetes Administrator"],
            "cybersecurity": ["CompTIA Security+", "CEH"],
            "cloud_computing": ["AWS Solutions Architect", "Azure Solutions Architect"]
        }
        available_certs = certs.get(industry.value, [])
        num_certs = random.randint(0, 2)
        
        # Ensure we don't try to sample more certifications than available
        if available_certs and num_certs > 0:
            return random.sample(available_certs, min(num_certs, len(available_certs)))
        return []
    
    def _generate_languages(self) -> List[Dict[str, Any]]:
        return [
            {"language": "Vietnamese", "proficiency": "Native"},
            {"language": "English", "proficiency": random.choice(["Intermediate", "Advanced", "Fluent"])}
        ]
    
    def _generate_required_skills(self, industry: Industry) -> List[Dict[str, Any]]:
        skills = []
        industry_skills = self.tech_skills.get(industry.value, [])
        num_skills = random.randint(5, 8)
        
        # Ensure we don't try to sample more skills than available
        available_skills = min(num_skills, len(industry_skills))
        if available_skills > 0:
            for skill in random.sample(industry_skills, available_skills):
                skills.append({
                    "name": skill,
                    "level": random.choice([SkillLevel.INTERMEDIATE, SkillLevel.ADVANCED]),
                    "required": True
                })
        return skills
    
    def _generate_preferred_skills(self, industry: Industry) -> List[Dict[str, Any]]:
        skills = []
        industry_skills = self.tech_skills.get(industry.value, [])
        required_skills = self._generate_required_skills(industry)
        required_skill_names = [rs["name"] for rs in required_skills]
        all_skills = [s for s in industry_skills if s not in required_skill_names]
        
        # Ensure we don't try to sample from empty list
        if all_skills:
            num_preferred = min(3, len(all_skills))
            for skill in random.sample(all_skills, num_preferred):
                skills.append({
                    "name": skill,
                    "level": random.choice(list(SkillLevel)),
                    "required": False
                })
        return skills
    
    def _generate_responsibilities(self, industry: Industry) -> List[str]:
        responsibilities = {
            "software_development": [
                "Develop and maintain software applications",
                "Collaborate with cross-functional teams",
                "Write clean, efficient, and testable code",
                "Participate in code reviews",
                "Troubleshoot and debug applications"
            ],
            "data_science": [
                "Analyze and interpret complex data sets",
                "Develop machine learning models",
                "Create data visualizations and reports",
                "Collaborate with business stakeholders"
            ]
        }
        available_responsibilities = responsibilities.get(industry.value, ["Perform job-specific responsibilities"])
        num_responsibilities = min(3, len(available_responsibilities))
        return random.sample(available_responsibilities, num_responsibilities)
    
    def _generate_qualifications(self, exp_level: ExperienceLevel) -> List[str]:
        base_quals = ["Bachelor's degree in Computer Science or related field"]
        exp_quals = {
            "junior": ["0-2 years experience", "Strong problem-solving skills"],
            "mid": ["2-5 years experience", "Experience with agile methodologies"],
            "senior": ["5+ years experience", "Leadership experience", "System design expertise"],
            "lead": ["8+ years experience", "Team management experience", "Strategic planning skills"]
        }
        return base_quals + exp_quals.get(exp_level.value, [])
    
    def _generate_benefits(self) -> List[str]:
        return random.sample([
            "Health insurance", "Annual bonus", "Flexible working hours",
            "Remote work options", "Training budget", "Team building activities",
            "13th month salary", "Performance bonus"
        ], random.randint(4, 6))
    
    def _generate_company_description(self, company: str) -> str:
        return f"{company} is a leading technology company in Vietnam, specializing in software development and digital transformation services for clients worldwide."
    
    def _generate_guide_title(self, category: str, industry: Industry) -> str:
        titles = {
            "interview": f"{industry.value.title()} Interview Preparation Guide",
            "cv_writing": f"How to Write a Winning {industry.value.title()} CV",
            "skill_development": f"Essential Skills for {industry.value.title()} Professionals",
            "career_path": f"Career Progression in {industry.value.title()}"
        }
        return titles.get(category, "Career Guidance")
    
    def _generate_guide_content(self, category: str, industry: Industry) -> str:
        contents = {
            "interview": f"This guide covers common interview questions and best practices for {industry.value} roles in Vietnam's tech industry.",
            "cv_writing": f"Learn how to create a compelling CV that stands out for {industry.value} positions, with tips on formatting and content.",
            "skill_development": f"Discover the most in-demand skills for {industry.value} professionals and how to develop them effectively.",
            "career_path": f"Explore different career paths and progression opportunities in the {industry.value} field in Vietnam."
        }
        return contents.get(category, "Career development guidance content.")
    
    def _generate_key_points(self, category: str) -> List[str]:
        points = {
            "interview": ["Prepare for technical questions", "Research the company", "Practice behavioral questions"],
            "cv_writing": ["Use action verbs", "Quantify achievements", "Tailor to job description"],
            "skill_development": ["Continuous learning", "Practical projects", "Industry certifications"],
            "career_path": ["Set clear goals", "Network effectively", "Seek mentorship"]
        }
        return points.get(category, ["Key career development points"])
    
    def _generate_company_culture(self) -> List[str]:
        return random.sample([
            "Collaborative environment", "Innovation-focused", "Work-life balance",
            "Fast-paced", "Learning culture", "International exposure",
            "Startup mindset", "Professional development"
        ], random.randint(3, 5))
    
    def _generate_hiring_process(self) -> List[str]:
        return [
            "Initial screening call",
            "Technical assessment",
            "Technical interview",
            "Cultural fit interview",
            "Final offer"
        ]
    
    def _generate_interview_questions(self, industry: Industry) -> List[str]:
        questions = {
            "software_development": [
                "Explain the SOLID principles",
                "What is dependency injection?",
                "How do you optimize database queries?",
                "Describe your experience with microservices"
            ],
            "data_science": [
                "Explain overfitting and how to prevent it",
                "What evaluation metrics would you use for classification?",
                "Describe a time you cleaned messy data",
                "How do you handle missing values?"
            ],
            "devops": [
                "Explain CI/CD pipeline",
                "What is infrastructure as code?",
                "How do you monitor application performance?",
                "Describe your experience with containerization"
            ]
        }
        return questions.get(industry.value, [
            "Tell me about yourself",
            "Why do you want to work here?",
            "What are your strengths and weaknesses?"
        ])
    
    def _generate_employee_reviews(self) -> List[Dict[str, Any]]:
        reviews = []
        for _ in range(random.randint(2, 4)):
            reviews.append({
                "rating": random.randint(3, 5),
                "comment": random.choice([
                    "Great work environment and learning opportunities",
                    "Competitive salary and good benefits",
                    "Challenging projects and professional growth",
                    "Good work-life balance and supportive team"
                ]),
                "pros": random.sample([
                    "Learning opportunities", "Work-life balance", "Salary", "Team culture",
                    "Career growth", "Benefits", "Management support"
                ], random.randint(2, 4)),
                "cons": random.sample([
                    "Sometimes overtime", "Bureaucracy", "Slow decision making"
                ], random.randint(0, 2))
            })
        return reviews
    
    def _generate_trend_title(self, category: str, industry: Industry) -> str:
        titles = {
            "salary": f"{industry.value.title()} Salary Trends in Vietnam 2024",
            "skills": f"In-Demand Skills for {industry.value.title()} Professionals",
            "hiring": f"{industry.value.title()} Hiring Market Analysis",
            "industry": f"{industry.value.title()} Industry Outlook"
        }
        return titles.get(category, "Market Trend Analysis")
    
    def _generate_trend_data(self, category: str, industry: Industry) -> Dict[str, Any]:
        if category == "salary":
            return {
                "average_salary": random.randint(2000, 5000) * 1000,
                "growth_rate": random.uniform(5, 15),
                "regional_variation": random.uniform(10, 30)
            }
        elif category == "skills":
            return {
                "top_skills": random.sample(self.tech_skills[industry.value], 5),
                "emerging_skills": random.sample(self.tech_skills[industry.value], 3),
                "skill_gap_analysis": random.uniform(20, 50)
            }
        elif category == "hiring":
            return {
                "hiring_volume": random.randint(100, 500),
                "time_to_hire": random.randint(14, 45),
                "offer_acceptance_rate": random.uniform(60, 85)
            }
        else:  # industry
            return {
                "market_size": random.randint(100, 500) * 1000000,
                "growth_rate": random.uniform(8, 25),
                "investment_trends": random.uniform(10, 40)
            }
    
    def _generate_trend_insights(self, category: str, industry: Industry) -> List[str]:
        insights = {
            "salary": [
                f"Salaries for {industry.value} roles are growing steadily",
                "Remote work options are influencing compensation packages",
                "Specialized skills command premium salaries"
            ],
            "skills": [
                f"Demand for {industry.value} skills continues to outpace supply",
                "Cloud and AI skills show the highest growth",
                "Continuous learning is essential for career advancement"
            ],
            "hiring": [
                f"{industry.value} hiring remains strong despite market fluctuations",
                "Companies are focusing on cultural fit and soft skills",
                "Remote hiring processes are becoming more standardized"
            ],
            "industry": [
                f"The {industry.value} sector shows strong growth potential",
                "Digital transformation is driving demand",
                "Vietnam's tech ecosystem continues to mature"
            ]
        }
        return insights.get(category, ["Market trends show positive growth"])
    
    def save_mock_data(self, output_dir: str = "chatbot/rag/data/generated"):
        """Generate and save all mock data to files"""
        import os
        os.makedirs(output_dir, exist_ok=True)
        
        # Generate data
        print("Generating CV data...")
        cvs = self.generate_cv_data(500)
        with open(f"{output_dir}/cvs.json", "w", encoding="utf-8") as f:
            json.dump([cv.dict() for cv in cvs], f, indent=2, ensure_ascii=False, default=str)
        
        print("Generating job descriptions...")
        jds = self.generate_job_descriptions(1000)
        with open(f"{output_dir}/job_descriptions.json", "w", encoding="utf-8") as f:
            json.dump([jd.dict() for jd in jds], f, indent=2, ensure_ascii=False, default=str)
        
        print("Generating career guides...")
        guides = self.generate_career_guides(50)
        with open(f"{output_dir}/career_guides.json", "w", encoding="utf-8") as f:
            json.dump([guide.dict() for guide in guides], f, indent=2, ensure_ascii=False, default=str)
        
        print("Generating company profiles...")
        companies = self.generate_company_profiles(30)
        with open(f"{output_dir}/company_profiles.json", "w", encoding="utf-8") as f:
            json.dump([company.dict() for company in companies], f, indent=2, ensure_ascii=False, default=str)
        
        print("Generating market trends...")
        trends = self.generate_market_trends(20)
        with open(f"{output_dir}/market_trends.json", "w", encoding="utf-8") as f:
            json.dump([trend.dict() for trend in trends], f, indent=2, ensure_ascii=False, default=str)
        
        print(f"Mock data generation completed. Files saved to {output_dir}")

if __name__ == "__main__":
    generator = MockDataGenerator()
    generator.save_mock_data()
