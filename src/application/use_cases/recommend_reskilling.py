from uuid import UUID
from src.adapters.outbound.persistence.postgres_lms_repository import PostgresLMSRepository
from src.domain.ports.outbound.i_skill_repository import ISkillRepository
from src.domain.entities.course import Course

class RecommendReskilling:
    def __init__(self, lms_repo: PostgresLMSRepository, skill_repo: ISkillRepository):
        self.lms_repo = lms_repo
        self.skill_repo = skill_repo

    def execute(self, role_id: UUID) -> dict:
        role = self.lms_repo.get_role_by_id(role_id)
        if not role:
            return {"error": "Role not found"}

        # 1. Identify current required skills
        current_skills = self.skill_repo.list(limit=1000, offset=0)
        role_skill_ids = set(role.required_skills)
        
        # 2. Find emerging skills in the market that are related or relevant
        emerging_skills = [s for s in current_skills if s.is_emerging() and s.id not in role_skill_ids]
        
        # 3. Recommend courses for these emerging skills
        all_courses = self.lms_repo.list_courses()
        recommendations = []
        
        for skill in emerging_skills:
            relevant_courses = [
                c for c in all_courses if skill.id in c.target_skills
            ]
            if relevant_courses:
                recommendations.append({
                    "skill_name": skill.name,
                    "trend": skill.trend_signal,
                    "suggested_courses": [
                        {"title": c.title, "provider": c.provider} for c in relevant_courses
                    ]
                })

        return {
            "role_name": role.name,
            "department": role.department,
            "reskilling_path": recommendations
        }
