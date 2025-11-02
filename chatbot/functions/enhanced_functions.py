import json
import os
from typing import List, Dict, Any, Optional
from datetime import datetime
from ..rag.chains import create_rag_chatbot
from ..rag.vector_store import RAGVectorStore


class EnhancedFunctionCalling:
    """Enhanced function calling with RAG integration"""
    
    def __init__(self):
        self.rag_chatbot = create_rag_chatbot()
        self.vector_store = self.rag_chatbot.vector_store
    
    def define_enhanced_functions(self) -> List[Dict[str, Any]]:
        """Define enhanced functions with RAG capabilities"""
        return [
            {
                "type": "function",
                "function": {
                    "name": "search_cv_templates",
                    "description": "Search for CV templates and examples based on industry, experience level, and skills",
                    "parameters": {
                        "type": "object",
                        "properties": {
                            "industry": {
                                "type": "string",
                                "enum": ["software_development", "data_science", "devops", "cybersecurity", "mobile_development", "web_development", "ai_ml", "cloud_computing"],
                                "description": "Industry to search for CV templates"
                            },
                            "experience_level": {
                                "type": "string", 
                                "enum": ["junior", "mid", "senior", "lead"],
                                "description": "Experience level to filter CVs"
                            },
                            "required_skills": {
                                "type": "array",
                                "items": {"type": "string"},
                                "description": "Skills to look for in CV templates"
                            },
                            "max_results": {
                                "type": "integer",
                                "minimum": 1,
                                "maximum": 10,
                                "description": "Maximum number of CV templates to return"
                            }
                        },
                        "required": ["industry"]
                    }
                }
            },
            {
                "type": "function",
                "function": {
                    "name": "analyze_market_trends",
                    "description": "Analyze current job market trends, salaries, and hiring patterns",
                    "parameters": {
                        "type": "object",
                        "properties": {
                            "industry": {
                                "type": "string",
                                "enum": ["software_development", "data_science", "devops", "cybersecurity", "mobile_development", "web_development", "ai_ml", "cloud_computing"],
                                "description": "Industry to analyze market trends for"
                            },
                            "trend_category": {
                                "type": "string",
                                "enum": ["salary", "skills", "hiring", "industry"],
                                "description": "Category of market trends to analyze"
                            },
                            "time_period": {
                                "type": "string",
                                "enum": ["recent", "quarterly", "yearly"],
                                "description": "Time period for trend analysis"
                            }
                        },
                        "required": ["industry"]
                    }
                }
            },
            {
                "type": "function",
                "function": {
                    "name": "compare_salary_benchmarks",
                    "description": "Compare salary benchmarks across different roles, experience levels, and locations",
                    "parameters": {
                        "type": "object",
                        "properties": {
                            "position": {
                                "type": "string",
                                "description": "Job position to compare salaries for"
                            },
                            "experience_levels": {
                                "type": "array",
                                "items": {"type": "string", "enum": ["junior", "mid", "senior", "lead"]},
                                "description": "Experience levels to compare"
                            },
                            "locations": {
                                "type": "array", 
                                "items": {"type": "string"},
                                "description": "Locations to compare (e.g., Hanoi, Ho Chi Minh City)"
                            },
                            "include_benefits": {
                                "type": "boolean",
                                "description": "Whether to include benefits and bonuses in comparison"
                            }
                        },
                        "required": ["position"]
                    }
                }
            },
            {
                "type": "function",
                "function": {
                    "name": "suggest_learning_path",
                    "description": "Suggest personalized learning path based on current skills and target role",
                    "parameters": {
                        "type": "object",
                        "properties": {
                            "current_skills": {
                                "type": "array",
                                "items": {"type": "string"},
                                "description": "Current skills of the user"
                            },
                            "target_role": {
                                "type": "string",
                                "description": "Target job role or position"
                            },
                            "timeline": {
                                "type": "string",
                                "enum": ["short_term", "medium_term", "long_term"],
                                "description": "Learning timeline"
                            },
                            "learning_style": {
                                "type": "string",
                                "enum": ["self_study", "bootcamp", "university", "mentorship"],
                                "description": "Preferred learning style"
                            }
                        },
                        "required": ["current_skills", "target_role"]
                    }
                }
            },
            {
                "type": "function",
                "function": {
                    "name": "analyze_company_fit",
                    "description": "Analyze company culture fit and compatibility based on user preferences",
                    "parameters": {
                        "type": "object",
                        "properties": {
                            "company_names": {
                                "type": "array",
                                "items": {"type": "string"},
                                "description": "Companies to analyze"
                            },
                            "user_preferences": {
                                "type": "object",
                                "properties": {
                                    "work_environment": {"type": "string", "enum": ["startup", "corporate", "remote", "hybrid"]},
                                    "company_size": {"type": "string", "enum": ["startup", "small", "medium", "large", "enterprise"]},
                                    "tech_stack_preference": {"type": "array", "items": {"type": "string"}},
                                    "career_growth": {"type": "string", "enum": ["fast", "moderate", "stable"]}
                                },
                                "description": "User preferences for company culture"
                            },
                            "include_reviews": {
                                "type": "boolean",
                                "description": "Whether to include employee reviews in analysis"
                            }
                        },
                        "required": ["company_names", "user_preferences"]
                    }
                }
            },
            {
                "type": "function",
                "function": {
                    "name": "generate_interview_prep",
                    "description": "Generate personalized interview preparation materials",
                    "parameters": {
                        "type": "object",
                        "properties": {
                            "company": {
                                "type": "string",
                                "description": "Company to prepare interview for"
                            },
                            "position": {
                                "type": "string", 
                                "description": "Position being interviewed for"
                            },
                            "experience_level": {
                                "type": "string",
                                "enum": ["junior", "mid", "senior", "lead"],
                                "description": "Experience level of the candidate"
                            },
                            "include_technical": {
                                "type": "boolean",
                                "description": "Whether to include technical questions"
                            },
                            "include_behavioral": {
                                "type": "boolean", 
                                "description": "Whether to include behavioral questions"
                            }
                        },
                        "required": ["company", "position"]
                    }
                }
            },
            {
                "type": "function",
                "function": {
                    "name": "optimize_cv_for_role",
                    "description": "Optimize CV content for specific job role and company",
                    "parameters": {
                        "type": "object",
                        "properties": {
                            "cv_content": {
                                "type": "string",
                                "description": "Current CV content to optimize"
                            },
                            "target_role": {
                                "type": "string",
                                "description": "Target job role"
                            },
                            "company": {
                                "type": "string",
                                "description": "Target company (if known)"
                            },
                            "optimization_focus": {
                                "type": "array",
                                "items": {"type": "string", "enum": ["keywords", "achievements", "formatting", "skills"]},
                                "description": "Areas to focus optimization on"
                            }
                        },
                        "required": ["cv_content", "target_role"]
                    }
                }
            }
        ]
    
    def execute_function(self, function_name: str, function_args: Dict[str, Any]) -> str:
        """Execute enhanced functions with RAG integration"""
        available_functions = {
            "search_cv_templates": self._search_cv_templates,
            "analyze_market_trends": self._analyze_market_trends,
            "compare_salary_benchmarks": self._compare_salary_benchmarks,
            "suggest_learning_path": self._suggest_learning_path,
            "analyze_company_fit": self._analyze_company_fit,
            "generate_interview_prep": self._generate_interview_prep,
            "optimize_cv_for_role": self._optimize_cv_for_role
        }
        
        function_to_call = available_functions.get(function_name)
        if function_to_call:
            try:
                return function_to_call(**function_args)
            except Exception as e:
                return f"Error executing function {function_name}: {str(e)}"
        else:
            return f"Function {function_name} not found"
    
    def _search_cv_templates(self, industry: str, experience_level: str = None, 
                           required_skills: List[str] = None, max_results: int = 5) -> str:
        """Search for CV templates using RAG"""
        query_parts = [f"{industry} CV template"]
        
        if experience_level:
            query_parts.append(f"{experience_level} level")
        
        if required_skills:
            query_parts.extend(required_skills)
        
        query = " ".join(query_parts)
        results = self.vector_store.search(query, data_types=["cvs"], k=max_results)
        
        if not results:
            return f"Không tìm thấy CV templates phù hợp cho ngành {industry}."
        
        response = f"Tìm thấy {len(results)} CV templates cho ngành {industry}:\n\n"
        
        for i, result in enumerate(results):
            metadata = result.metadata
            response += f"Template {i+1}:\n"
            response += f"- Tên: {metadata.get('full_name', 'Unknown')}\n"
            response += f"- Kinh nghiệm: {metadata.get('experience_level', 'Unknown')}\n"
            response += f"- Ngành: {metadata.get('industry', 'Unknown')}\n"
            response += f"- Kỹ năng chính: {self._extract_skills_preview(result.page_content)}\n\n"
        
        return response
    
    def _analyze_market_trends(self, industry: str, trend_category: str = "salary", 
                             time_period: str = "recent") -> str:
        """Analyze market trends using RAG"""
        query = f"{industry} {trend_category} trends {time_period}"
        results = self.vector_store.search(query, data_types=["market_trends"], k=5)
        
        if not results:
            return f"Không tìm thấy dữ liệu xu hướng {trend_category} cho ngành {industry}."
        
        response = f"Phân tích xu hướng {trend_category} ngành {industry}:\n\n"
        
        for i, result in enumerate(results):
            metadata = result.metadata
            response += f"Xu hướng {i+1}:\n"
            response += f"- Tiêu đề: {metadata.get('title', 'Unknown')}\n"
            response += f"- Nguồn: {metadata.get('source', 'Unknown')}\n"
            response += f"- Ngày: {metadata.get('date', 'Unknown')}\n"
            response += f"- Tóm tắt: {result.page_content[:200]}...\n\n"
        
        return response
    
    def _compare_salary_benchmarks(self, position: str, experience_levels: List[str] = None,
                                 locations: List[str] = None, include_benefits: bool = True) -> str:
        """Compare salary benchmarks using RAG"""
        query_parts = [f"{position} salary"]
        
        if experience_levels:
            query_parts.extend(experience_levels)
        
        if locations:
            query_parts.extend(locations)
        
        query = " ".join(query_parts)
        results = self.vector_store.search(query, data_types=["job_descriptions", "market_trends"], k=8)
        
        if not results:
            return f"Không tìm thấy dữ liệu lương cho vị trí {position}."
        
        # Extract salary information
        salary_data = []
        for result in results:
            if "salary" in result.page_content.lower():
                salary_match = self._extract_salary_info(result.page_content)
                if salary_match:
                    metadata = result.metadata
                    salary_data.append({
                        "source": metadata.get("company", metadata.get("title", "Unknown")),
                        "position": metadata.get("position", position),
                        "salary": salary_match,
                        "experience": metadata.get("experience_level", "Unknown")
                    })
        
        if not salary_data:
            return f"Không tìm thấy thông tin lương cụ thể cho vị trí {position}."
        
        response = f"So sánh mức lương cho vị trí {position}:\n\n"
        
        for data in salary_data[:5]:  # Show top 5 results
            response += f"- {data['source']}: {data['salary']} (Kinh nghiệm: {data['experience']})\n"
        
        if include_benefits:
            response += "\nLưu ý: Các con số trên chưa bao gồm phúc lợi và bonus. "
            response += "Tổng thu nhập thực tế có thể cao hơn 15-30%."
        
        return response
    
    def _suggest_learning_path(self, current_skills: List[str], target_role: str,
                             timeline: str = "medium_term", learning_style: str = "self_study") -> str:
        """Suggest learning path using RAG"""
        query = f"{target_role} skills learning path {timeline}"
        results = self.vector_store.search(query, data_types=["career_guides", "job_descriptions"], k=6)
        
        response = f"Lộ trình học tập cho vị trí {target_role}:\n\n"
        
        # Analyze skill gaps
        required_skills = self._extract_required_skills(results, target_role)
        current_skill_set = set(skill.lower() for skill in current_skills)
        missing_skills = [skill for skill in required_skills if skill.lower() not in current_skill_set]
        
        if missing_skills:
            response += "Kỹ năng cần phát triển:\n"
            for skill in missing_skills[:8]:  # Show top 8 missing skills
                response += f"- {skill}\n"
        
        # Add learning resources based on style
        response += f"\nPhương pháp học tập ({learning_style}):\n"
        if learning_style == "self_study":
            response += "- Học qua online courses (Coursera, Udemy)\n"
            response += "- Thực hành với personal projects\n"
            response += "- Tham gia cộng đồng open source\n"
        elif learning_style == "bootcamp":
            response += "- Tham gia bootcamp chuyên sâu\n"
            response += "- Xây dựng portfolio projects\n"
            response += "- Kết nối với mentor và alumni\n"
        
        # Add timeline guidance
        timeline_guidance = {
            "short_term": "3-6 tháng: Tập trung vào kỹ năng cốt lõi",
            "medium_term": "6-12 tháng: Phát triển chuyên sâu và build portfolio", 
            "long_term": "12+ tháng: Mastery và leadership skills"
        }
        
        response += f"\nKhuyến nghị thời gian: {timeline_guidance.get(timeline, '')}"
        
        return response
    
    def _analyze_company_fit(self, company_names: List[str], user_preferences: Dict[str, Any],
                           include_reviews: bool = True) -> str:
        """Analyze company culture fit using RAG"""
        response = "Phân tích phù hợp công ty:\n\n"
        
        for company in company_names:
            query = f"{company} culture work environment"
            results = self.vector_store.search(query, data_types=["company_profiles"], k=3)
            
            response += f"Công ty: {company}\n"
            
            if results:
                company_data = results[0]  # Use most relevant result
                metadata = company_data.metadata
                
                response += f"- Quy mô: {metadata.get('size', 'Unknown')}\n"
                response += f"- Ngành: {metadata.get('industry', 'Unknown')}\n"
                
                # Extract culture aspects
                culture_info = self._extract_culture_info(company_data.page_content)
                if culture_info:
                    response += f"- Văn hóa: {', '.join(culture_info[:3])}\n"
                
                if include_reviews:
                    review_score = self._extract_review_score(company_data.page_content)
                    if review_score:
                        response += f"- Đánh giá nhân viên: {review_score}/5\n"
            else:
                response += "- Không tìm thấy thông tin chi tiết\n"
            
            response += "\n"
        
        return response
    
    def _generate_interview_prep(self, company: str, position: str, experience_level: str = "mid",
                               include_technical: bool = True, include_behavioral: bool = True) -> str:
        """Generate interview preparation using RAG"""
        query = f"{company} {position} interview questions"
        results = self.vector_store.search(query, data_types=["company_profiles", "career_guides"], k=5)
        
        response = f"Chuẩn bị phỏng vấn {position} tại {company}:\n\n"
        
        if results:
            response += "Thông tin phỏng vấn:\n"
            
            # Extract interview questions
            questions = self._extract_interview_questions(results)
            if questions:
                response += "Câu hỏi phỏng vấn thường gặp:\n"
                for i, question in enumerate(questions[:5]):
                    response += f"{i+1}. {question}\n"
            
            # Add company-specific tips
            company_info = self._extract_company_interview_info(results)
            if company_info:
                response += f"\nĐặc điểm phỏng vấn tại {company}:\n"
                response += f"- {company_info}\n"
        else:
            response += "Không tìm thấy thông tin phỏng vấn cụ thể. "
            response += "Tuy nhiên, dưới đây là các câu hỏi phỏng vấn chung:\n\n"
            response += "Câu hỏi kỹ thuật:\n"
            response += "1. Giải thích về [công nghệ liên quan]\n"
            response += "2. Cách xử lý [tình huống kỹ thuật]\n"
            response += "3. Kinh nghiệm với [công cụ/framework]\n\n"
            response += "Câu hỏi hành vi:\n"
            response += "1. Kể về một dự án khó khăn\n"
            response += "2. Cách giải quyết xung đột trong team\n"
            response += "3. Định hướng phát triển sự nghiệp\n"
        
        return response
    
    def _optimize_cv_for_role(self, cv_content: str, target_role: str, company: str = None,
                            optimization_focus: List[str] = None) -> str:
        """Optimize CV content using RAG"""
        query = f"{target_role} job description skills requirements"
        if company:
            query += f" {company}"
        
        results = self.vector_store.search(query, data_types=["job_descriptions"], k=3)
        
        response = f"Tối ưu CV cho vị trí {target_role}"
        if company:
            response += f" tại {company}"
        response += ":\n\n"
        
        if results:
            # Extract key requirements from job descriptions
            key_requirements = self._extract_key_requirements(results)
            
            response += "Yêu cầu chính từ JD:\n"
            for req in key_requirements[:5]:
                response += f"- {req}\n"
            
            response += "\nKhuyến nghị tối ưu CV:\n"
            
            if optimization_focus and "keywords" in optimization_focus:
                response += "- Thêm từ khóa: " + ", ".join(self._extract_keywords(key_requirements)) + "\n"
            
            if optimization_focus and "achievements" in optimization_focus:
                response += "- Nhấn mạnh thành tích định lượng\n"
            
            if optimization_focus and "skills" in optimization_focus:
                response += "- Sắp xếp kỹ năng theo mức độ liên quan\n"
            
            if optimization_focus and "formatting" in optimization_focus:
                response += "- Tối ưu định dạng cho ATS (Applicant Tracking System)\n"
        else:
            response += "Không tìm thấy JD cụ thể. Tuy nhiên, dưới đây là các khuyến nghị chung:\n"
            response += "- Sử dụng từ khóa từ mô tả công việc\n"
            response += "- Nhấn mạnh thành tích và kết quả\n"
            response += "- Định dạng rõ ràng, dễ đọc\n"
            response += "- Tùy chỉnh theo từng công ty\n"
        
        return response
    
    # Helper methods for data extraction
    def _extract_skills_preview(self, content: str) -> str:
        """Extract skills preview from document content"""
        skills_keywords = ["Python", "Java", "JavaScript", "React", "Django", "SQL", "AWS", "Docker"]
        found_skills = []
        
        for skill in skills_keywords:
            if skill in content:
                found_skills.append(skill)
        
        return ", ".join(found_skills[:3]) if found_skills else "Various technical skills"
    
    def _extract_salary_info(self, content: str) -> str:
        """Extract salary information from content"""
        import re
        
        # Look for salary patterns
        patterns = [
            r"(\d+\.?\d*)\s*-\s*(\d+\.?\d*)\s*VND",
            r"(\d+\.?\d*)\s*-\s*(\d+\.?\d*)\s*tr",
            r"lương\s*(\d+\.?\d*)\s*-\s*(\d+\.?\d*)"
        ]
        
        for pattern in patterns:
            match = re.search(pattern, content, re.IGNORECASE)
            if match:
                return f"{match.group(1)} - {match.group(2)} VND"
        
        return "Thông tin lương không rõ ràng"
    
    def _extract_required_skills(self, results: List, target_role: str) -> List[str]:
        """Extract required skills from search results"""
        skills = set()
        
        for result in results:
            content = result.page_content.lower()
            
            # Common tech skills to look for
            tech_skills = ["python", "java", "javascript", "react", "angular", "vue", "node.js", 
                          "django", "flask", "spring", "sql", "mongodb", "postgresql", "aws", 
                          "azure", "docker", "kubernetes", "ci/cd", "git", "agile"]
            
            for skill in tech_skills:
                if skill in content:
                    skills.add(skill.title())
        
        return list(skills)[:10]  # Return top 10 skills
    
    def _extract_culture_info(self, content: str) -> List[str]:
        """Extract company culture information"""
        culture_keywords = ["collaborative", "innovative", "fast-paced", "learning", "remote", 
                           "hybrid", "startup", "corporate", "flexible", "teamwork"]
        
        found_culture = []
        content_lower = content.lower()
        
        for keyword in culture_keywords:
            if keyword in content_lower:
                found_culture.append(keyword)
        
        return found_culture
    
    def _extract_review_score(self, content: str) -> Optional[str]:
        """Extract review score from content"""
        import re
        
        # Look for rating patterns
        patterns = [
            r"rating:\s*(\d+\.?\d*)",
            r"(\d+\.?\d*)\s*\/\s*5",
            r"đánh giá\s*(\d+\.?\d*)"
        ]
        
        for pattern in patterns:
            match = re.search(pattern, content, re.IGNORECASE)
            if match:
                return match.group(1)
        
        return None
    
    def _extract_interview_questions(self, results: List) -> List[str]:
        """Extract interview questions from results"""
        questions = []
        
        for result in results:
            content = result.page_content
            # Simple extraction - look for question patterns
            lines = content.split('\n')
            for line in lines:
                if '?' in line and len(line) < 200:  # Simple heuristic for questions
                    questions.append(line.strip())
        
        return list(set(questions))[:8]  # Remove duplicates, return top 8
    
    def _extract_company_interview_info(self, results: List) -> str:
        """Extract company-specific interview information"""
        if not results:
            return ""
        
        # Use the first result's content for company info
        content = results[0].page_content
        sentences = content.split('.')
        
        # Look for interview-related sentences
        interview_keywords = ["interview", "phỏng vấn", "process", "quy trình", "technical", "kỹ thuật"]
        
        for sentence in sentences:
            if any(keyword in sentence.lower() for keyword in interview_keywords):
                return sentence.strip() + "."
        
        return "Thông tin phỏng vấn chi tiết không có sẵn."
    
    def _extract_key_requirements(self, results: List) -> List[str]:
        """Extract key requirements from job descriptions"""
        requirements = []
        
        for result in results:
            content = result.page_content
            lines = content.split('\n')
            
            # Look for requirement sections
            for line in lines:
                line_lower = line.lower()
                if any(keyword in line_lower for keyword in ["required", "yêu cầu", "qualifications", "skills"]):
                    if len(line) > 10:  # Avoid very short lines
                        requirements.append(line.strip())
        
        return requirements[:6] if requirements else ["Không tìm thấy yêu cầu cụ thể"]
    
    def _extract_keywords(self, requirements: List[str]) -> List[str]:
        """Extract keywords from requirements"""
        keywords = set()
        
        for req in requirements:
            # Simple keyword extraction - split and take important words
            words = req.split()
            for word in words:
                if len(word) > 4 and word.isalpha():  # Basic filtering
                    keywords.add(word.lower())
        
        return list(keywords)[:10]


# Test the enhanced function calling
if __name__ == "__main__":
    enhanced_functions = EnhancedFunctionCalling()
    
    # Test function definitions
    functions = enhanced_functions.define_enhanced_functions()
    print("Enhanced Functions Defined:")
    for func in functions:
        print(f"- {func['function']['name']}")
    
    # Test a function execution
    print("\nTesting CV template search:")
    result = enhanced_functions.execute_function(
        "search_cv_templates",
        {"industry": "software_development", "max_results": 3}
    )
    print(result)
