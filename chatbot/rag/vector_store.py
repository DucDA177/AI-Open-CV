import os
import json
import pickle
from typing import List, Dict, Any, Optional, Union
import numpy as np
import faiss
from langchain_community.vectorstores import FAISS
from langchain_openai import OpenAIEmbeddings
from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter
from .schemas import CVData, JobDescription, CareerGuide, CompanyProfile, MarketTrend
from .data.mock_data_generator import MockDataGenerator


class RAGVectorStore:
    """FAISS-based vector store for RAG chatbot system"""
    
    def __init__(self, persist_directory: str = "chatbot/rag/vector_store"):
        self.persist_directory = persist_directory
        self.embeddings = OpenAIEmbeddings(
            model="text-embedding-3-small",
            openai_api_key=os.getenv("OPEN_API_EMBEDDING_KEY"),
            openai_api_base=os.getenv("OPENAI_BASE_URL", "https://aiportalapi.stu-platform.live/jpe")
        )
        self.text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=1000,
            chunk_overlap=200,
            length_function=len,
        )
        
        # Separate vector stores for different data types
        self.vector_stores = {
            "cvs": None,
            "job_descriptions": None,
            "career_guides": None,
            "company_profiles": None,
            "market_trends": None
        }
        
        # Metadata for filtering
        self.metadata_store = {}
    
    def _cv_to_documents(self, cv: CVData) -> List[Document]:
        """Convert CV data to Langchain documents"""
        documents = []
        
        # Main CV document
        main_content = f"""
CV Profile: {cv.full_name}
Industry: {cv.industry.value}
Experience Level: {cv.experience_level.value}
Summary: {cv.summary}

Skills:
{chr(10).join([f"- {skill['name']} ({skill['level'].value}, {skill['years']} years)" for skill in cv.skills])}

Experience:
{chr(10).join([f"- {exp['position']} at {exp['company']} ({exp['duration']}): {exp['description']}" for exp in cv.experience])}

Education:
{chr(10).join([f"- {edu['degree']} from {edu['institution']} ({edu['year']})" for edu in cv.education])}

Projects:
{chr(10).join([f"- {proj['name']}: {proj['description']} (Technologies: {', '.join(proj['technologies'])})" for proj in cv.projects])}

Certifications: {', '.join(cv.certifications)}
Languages: {', '.join([f"{lang['language']} ({lang['proficiency']})" for lang in cv.languages])}
Salary Expectation: {cv.salary_expectation} VND
Availability: {cv.availability}
"""
        
        documents.append(Document(
            page_content=main_content,
            metadata={
                "type": "cv",
                "id": cv.id,
                "industry": cv.industry.value,
                "experience_level": cv.experience_level.value,
                "full_name": cv.full_name,
                "created_at": cv.created_at.isoformat()
            }
        ))
        
        return documents
    
    def _jd_to_documents(self, jd: JobDescription) -> List[Document]:
        """Convert job description to Langchain documents"""
        documents = []
        
        # Main JD document
        main_content = f"""
Job Description: {jd.position} at {jd.company}
Industry: {jd.industry.value}
Required Experience: {jd.required_experience.value}
Location: {jd.location}
Remote Policy: {jd.remote_policy}

Company Description: {jd.company_description}

Salary Range: {jd.salary_range['min']} - {jd.salary_range['max']} VND

Required Skills:
{chr(10).join([f"- {skill['name']} ({skill['level'].value})" for skill in jd.required_skills])}

Preferred Skills:
{chr(10).join([f"- {skill['name']} ({skill['level'].value})" for skill in jd.preferred_skills])}

Responsibilities:
{chr(10).join([f"- {resp}" for resp in jd.responsibilities])}

Qualifications:
{chr(10).join([f"- {qual}" for qual in jd.qualifications])}

Benefits:
{chr(10).join([f"- {benefit}" for benefit in jd.benefits])}

Application Deadline: {jd.application_deadline}
"""
        
        documents.append(Document(
            page_content=main_content,
            metadata={
                "type": "job_description",
                "id": jd.id,
                "industry": jd.industry.value,
                "experience_level": jd.required_experience.value,
                "company": jd.company,
                "position": jd.position,
                "created_at": jd.created_at.isoformat()
            }
        ))
        
        return documents
    
    def _career_guide_to_documents(self, guide: CareerGuide) -> List[Document]:
        """Convert career guide to Langchain documents"""
        documents = []
        
        content = f"""
Career Guide: {guide.title}
Category: {guide.category}
Industry Focus: {', '.join([ind.value for ind in guide.industry_focus])}
Target Audience: {', '.join([exp.value for exp in guide.target_audience])}

Content: {guide.content}

Key Points:
{chr(10).join([f"- {point}" for point in guide.key_points])}
"""
        
        documents.append(Document(
            page_content=content,
            metadata={
                "type": "career_guide",
                "id": guide.id,
                "category": guide.category,
                "industries": [ind.value for ind in guide.industry_focus],
                "experience_levels": [exp.value for exp in guide.target_audience],
                "title": guide.title,
                "created_at": guide.created_at.isoformat()
            }
        ))
        
        return documents
    
    def _company_profile_to_documents(self, company: CompanyProfile) -> List[Document]:
        """Convert company profile to Langchain documents"""
        documents = []
        
        # Main company profile
        main_content = f"""
Company Profile: {company.name}
Industry: {company.industry.value}
Size: {company.size}
Location: {company.location}

Description: {company.description}

Culture:
{chr(10).join([f"- {aspect}" for aspect in company.culture])}

Tech Stack:
{chr(10).join([f"- {tech}" for tech in company.tech_stack])}

Hiring Process:
{chr(10).join([f"- {step}" for step in company.hiring_process])}

Benefits:
{chr(10).join([f"- {benefit}" for benefit in company.benefits])}

Interview Questions:
{chr(10).join([f"- {question}" for question in company.interview_questions])}
"""
        
        documents.append(Document(
            page_content=main_content,
            metadata={
                "type": "company_profile",
                "id": company.id,
                "industry": company.industry.value,
                "company_name": company.name,
                "size": company.size,
                "created_at": company.created_at.isoformat()
            }
        ))
        
        # Employee reviews as separate documents
        for i, review in enumerate(company.employee_reviews):
            review_content = f"""
Employee Review for {company.name}:
Rating: {review['rating']}/5
Comment: {review['comment']}

Pros:
{chr(10).join([f"- {pro}" for pro in review['pros']])}

Cons:
{chr(10).join([f"- {con}" for con in review['cons']])}
"""
            
            documents.append(Document(
                page_content=review_content,
                metadata={
                    "type": "employee_review",
                    "id": f"{company.id}_review_{i}",
                    "company_id": company.id,
                    "company_name": company.name,
                    "rating": review['rating'],
                    "created_at": company.created_at.isoformat()
                }
            ))
        
        return documents
    
    def _market_trend_to_documents(self, trend: MarketTrend) -> List[Document]:
        """Convert market trend to Langchain documents"""
        documents = []
        
        content = f"""
Market Trend: {trend.title}
Category: {trend.category}
Industry: {trend.industry.value}
Experience Level: {trend.experience_level.value}
Source: {trend.source}
Date: {trend.date}

Data:
{json.dumps(trend.data, indent=2)}

Insights:
{chr(10).join([f"- {insight}" for insight in trend.insights])}
"""
        
        documents.append(Document(
            page_content=content,
            metadata={
                "type": "market_trend",
                "id": trend.id,
                "category": trend.category,
                "industry": trend.industry.value,
                "experience_level": trend.experience_level.value,
                "source": trend.source,
                "date": trend.date.isoformat(),
                "created_at": trend.date.isoformat()
            }
        ))
        
        return documents
    
    def _convert_dict_to_enums(self, data_dict: Dict[str, Any]) -> Dict[str, Any]:
        """Convert string values back to enum instances in dictionary"""
        from .schemas import Industry, ExperienceLevel, SkillLevel
        
        converted = {}
        for key, value in data_dict.items():
            if key == "industry" and isinstance(value, str):
                try:
                    converted[key] = Industry(value)
                except ValueError:
                    converted[key] = Industry.software_development  # default
            elif key in ["experience_level", "required_experience"] and isinstance(value, str):
                try:
                    converted[key] = ExperienceLevel(value)
                except ValueError:
                    converted[key] = ExperienceLevel.mid  # default
            elif key == "level" and isinstance(value, str):
                try:
                    converted[key] = SkillLevel(value)
                except ValueError:
                    converted[key] = SkillLevel.INTERMEDIATE  # default
            elif isinstance(value, dict):
                converted[key] = self._convert_dict_to_enums(value)
            elif isinstance(value, list):
                converted[key] = [self._convert_dict_to_enums(item) if isinstance(item, dict) else item for item in value]
            else:
                converted[key] = value
        return converted
    
    def load_mock_data(self, data_dir: str = "chatbot/rag/data/generated") -> Dict[str, List[Document]]:
        """Load mock data and convert to documents"""
        all_documents = {
            "cvs": [],
            "job_descriptions": [],
            "career_guides": [],
            "company_profiles": [],
            "market_trends": []
        }
        
        try:
            # Load CVs
            with open(f"{data_dir}/cvs.json", "r", encoding="utf-8") as f:
                cv_data = json.load(f)
                for cv_dict in cv_data:
                    converted_cv = self._convert_dict_to_enums(cv_dict)
                    cv = CVData(**converted_cv)
                    all_documents["cvs"].extend(self._cv_to_documents(cv))
            
            # Load Job Descriptions
            with open(f"{data_dir}/job_descriptions.json", "r", encoding="utf-8") as f:
                jd_data = json.load(f)
                for jd_dict in jd_data:
                    converted_jd = self._convert_dict_to_enums(jd_dict)
                    jd = JobDescription(**converted_jd)
                    all_documents["job_descriptions"].extend(self._jd_to_documents(jd))
            
            # Load Career Guides
            with open(f"{data_dir}/career_guides.json", "r", encoding="utf-8") as f:
                guide_data = json.load(f)
                for guide_dict in guide_data:
                    converted_guide = self._convert_dict_to_enums(guide_dict)
                    guide = CareerGuide(**converted_guide)
                    all_documents["career_guides"].extend(self._career_guide_to_documents(guide))
            
            # Load Company Profiles
            with open(f"{data_dir}/company_profiles.json", "r", encoding="utf-8") as f:
                company_data = json.load(f)
                for company_dict in company_data:
                    converted_company = self._convert_dict_to_enums(company_dict)
                    company = CompanyProfile(**converted_company)
                    all_documents["company_profiles"].extend(self._company_profile_to_documents(company))
            
            # Load Market Trends
            with open(f"{data_dir}/market_trends.json", "r", encoding="utf-8") as f:
                trend_data = json.load(f)
                for trend_dict in trend_data:
                    converted_trend = self._convert_dict_to_enums(trend_dict)
                    trend = MarketTrend(**converted_trend)
                    all_documents["market_trends"].extend(self._market_trend_to_documents(trend))
                    
        except FileNotFoundError:
            print("Mock data files not found. Generating new data...")
            generator = MockDataGenerator()
            generator.save_mock_data(data_dir)
            return self.load_mock_data(data_dir)
        
        return all_documents
    
    def build_vector_stores(self, documents: Dict[str, List[Document]]):
        """Build separate FAISS vector stores for each data type"""
        os.makedirs(self.persist_directory, exist_ok=True)
        
        for data_type, docs in documents.items():
            if docs:
                print(f"Building vector store for {data_type} with {len(docs)} documents...")
                
                # Split documents into chunks
                split_docs = []
                for doc in docs:
                    chunks = self.text_splitter.split_documents([doc])
                    split_docs.extend(chunks)
                
                # Create FAISS vector store
                vector_store = FAISS.from_documents(
                    documents=split_docs,
                    embedding=self.embeddings
                )
                
                # Save vector store
                store_path = f"{self.persist_directory}/{data_type}"
                vector_store.save_local(store_path)
                self.vector_stores[data_type] = vector_store
                
                print(f"Saved {data_type} vector store with {len(split_docs)} chunks")
    
    def load_vector_stores(self):
        """Load existing vector stores from disk"""
        for data_type in self.vector_stores.keys():
            store_path = f"{self.persist_directory}/{data_type}"
            if os.path.exists(f"{store_path}/index.faiss"):
                try:
                    self.vector_stores[data_type] = FAISS.load_local(
                        store_path,
                        self.embeddings,
                        allow_dangerous_deserialization=True
                    )
                    print(f"Loaded {data_type} vector store")
                except Exception as e:
                    print(f"Error loading {data_type} vector store: {e}")
    
    def search(self, query: str, data_types: List[str] = None, filters: Dict[str, Any] = None, k: int = 5) -> List[Document]:
        """Search across specified vector stores with optional filters"""
        if data_types is None:
            data_types = list(self.vector_stores.keys())
        
        all_results = []
        
        for data_type in data_types:
            vector_store = self.vector_stores.get(data_type)
            if vector_store is None:
                continue
            
            # Apply filters if provided
            search_kwargs = {"k": k}
            if filters:
                search_kwargs["filter"] = filters
            
            try:
                results = vector_store.similarity_search(query, **search_kwargs)
                for result in results:
                    result.metadata["data_type"] = data_type
                all_results.extend(results)
            except Exception as e:
                print(f"Error searching {data_type}: {e}")
        
        # Sort by relevance score (if available) and return top k
        return all_results[:k]
    
    def hybrid_search(self, query: str, data_types: List[str] = None, k: int = 5) -> List[Document]:
        """Perform hybrid search combining multiple data types with weighted results"""
        if data_types is None:
            data_types = list(self.vector_stores.keys())
        
        # Weight different data types based on query context
        weights = {
            "cvs": 0.8 if any(keyword in query.lower() for keyword in ["cv", "resume", "profile"]) else 0.3,
            "job_descriptions": 0.8 if any(keyword in query.lower() for keyword in ["job", "jd", "position", "role"]) else 0.4,
            "career_guides": 0.7 if any(keyword in query.lower() for keyword in ["guide", "advice", "how to", "career"]) else 0.3,
            "company_profiles": 0.6 if any(keyword in query.lower() for keyword in ["company", "firm", "organization"]) else 0.2,
            "market_trends": 0.7 if any(keyword in query.lower() for keyword in ["trend", "salary", "market", "industry"]) else 0.3
        }
        
        all_results = []
        
        for data_type in data_types:
            vector_store = self.vector_stores.get(data_type)
            if vector_store is None:
                continue
            
            weight = weights.get(data_type, 0.3)
            search_k = max(1, int(k * weight))
            
            try:
                results = vector_store.similarity_search(query, k=search_k)
                for result in results:
                    result.metadata["data_type"] = data_type
                    result.metadata["weight"] = weight
                all_results.extend(results)
            except Exception as e:
                print(f"Error in hybrid search for {data_type}: {e}")
        
        # Sort by relevance and return top k
        return all_results[:k]
    
    def get_statistics(self) -> Dict[str, Any]:
        """Get statistics about the vector stores"""
        stats = {}
        total_documents = 0
        
        for data_type, vector_store in self.vector_stores.items():
            if vector_store:
                # FAISS doesn't directly expose document count, so we estimate
                # based on the index size
                try:
                    index = vector_store.index
                    doc_count = index.ntotal if hasattr(index, 'ntotal') else "unknown"
                    stats[data_type] = {
                        "document_count": doc_count,
                        "dimension": index.d if hasattr(index, 'd') else "unknown"
                    }
                    if isinstance(doc_count, int):
                        total_documents += doc_count
                except Exception as e:
                    stats[data_type] = {"error": str(e)}
            else:
                stats[data_type] = {"status": "not_loaded"}
        
        stats["total_documents"] = total_documents
        return stats


def initialize_rag_system():
    """Initialize the complete RAG system"""
    vector_store = RAGVectorStore()
    
    # Check if vector stores already exist
    vector_store.load_vector_stores()
    
    # If no vector stores exist, build them
    if all(store is None for store in vector_store.vector_stores.values()):
        print("Building new vector stores from mock data...")
        documents = vector_store.load_mock_data()
        vector_store.build_vector_stores(documents)
    else:
        print("Loaded existing vector stores")
    
    return vector_store


if __name__ == "__main__":
    # Test the vector store
    rag_system = initialize_rag_system()
    stats = rag_system.get_statistics()
    print("Vector Store Statistics:")
    print(json.dumps(stats, indent=2))
    
    # Test search
    test_queries = [
        "Python developer salary in Vietnam",
        "How to improve my CV for software engineering",
        "What skills are needed for data science roles",
    ]
    
    for query in test_queries:
        print(f"\nQuery: {query}")
        results = rag_system.hybrid_search(query, k=3)
        for i, result in enumerate(results):
            print(f"Result {i+1} ({result.metadata['data_type']}): {result.page_content[:200]}...")
