from typing import List, Dict, Any, Optional
from pydantic import BaseModel
from datetime import datetime
from enum import Enum

class SkillLevel(str, Enum):
    BEGINNER = "beginner"
    INTERMEDIATE = "intermediate"
    ADVANCED = "advanced"
    EXPERT = "expert"

class ExperienceLevel(str, Enum):
    JUNIOR = "junior"  # 0-2 years
    MID = "mid"        # 2-5 years
    SENIOR = "senior"  # 5-8 years
    LEAD = "lead"      # 8+ years

class Industry(str, Enum):
    SOFTWARE_DEV = "software_development"
    DATA_SCIENCE = "data_science"
    DEVOPS = "devops"
    CYBERSECURITY = "cybersecurity"
    MOBILE_DEV = "mobile_development"
    WEB_DEV = "web_development"
    AI_ML = "ai_ml"
    CLOUD = "cloud_computing"

class CVData(BaseModel):
    """Schema for CV data"""
    id: str
    full_name: str
    email: str
    phone: str
    location: str
    summary: str
    skills: List[Dict[str, Any]]  # {name: str, level: SkillLevel, years: int}
    experience: List[Dict[str, Any]]  # {company: str, position: str, duration: str, description: str}
    education: List[Dict[str, Any]]  # {institution: str, degree: str, year: int}
    projects: List[Dict[str, Any]]  # {name: str, description: str, technologies: List[str]}
    certifications: List[str]
    languages: List[Dict[str, Any]]  # {language: str, proficiency: str}
    industry: Industry
    experience_level: ExperienceLevel
    salary_expectation: Optional[int]
    availability: str
    created_at: datetime

class JobDescription(BaseModel):
    """Schema for job description data"""
    id: str
    company: str
    position: str
    location: str
    industry: Industry
    required_experience: ExperienceLevel
    salary_range: Dict[str, int]  # {min: int, max: int}
    required_skills: List[Dict[str, Any]]  # {name: str, level: SkillLevel, required: bool}
    preferred_skills: List[Dict[str, Any]]  # {name: str, level: SkillLevel}
    responsibilities: List[str]
    qualifications: List[str]
    benefits: List[str]
    company_description: str
    application_deadline: Optional[datetime]
    remote_policy: str  # "full_remote", "hybrid", "onsite"
    created_at: datetime

class CareerGuide(BaseModel):
    """Schema for career guidance content"""
    id: str
    title: str
    category: str  # "interview", "cv_writing", "skill_development", "career_path"
    content: str
    target_audience: List[ExperienceLevel]
    industry_focus: List[Industry]
    key_points: List[str]
    created_at: datetime

class CompanyProfile(BaseModel):
    """Schema for company information"""
    id: str
    name: str
    industry: Industry
    size: str  # "startup", "small", "medium", "large", "enterprise"
    location: str
    description: str
    culture: List[str]
    tech_stack: List[str]
    hiring_process: List[str]
    benefits: List[str]
    interview_questions: List[str]
    employee_reviews: List[Dict[str, Any]]  # {rating: int, comment: str, pros: List[str], cons: List[str]}
    created_at: datetime

class MarketTrend(BaseModel):
    """Schema for job market trends"""
    id: str
    title: str
    category: str  # "salary", "skills", "hiring", "industry"
    data: Dict[str, Any]
    insights: List[str]
    source: str
    date: datetime
    industry: Industry
    experience_level: ExperienceLevel
