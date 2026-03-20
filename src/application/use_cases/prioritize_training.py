from src.adapters.outbound.persistence.postgres_lms_repository import PostgresLMSRepository
from src.domain.ports.outbound.i_prediction_repository import IPredictionRepository

class PrioritizeTraining:
    def __init__(self, lms_repo: PostgresLMSRepository, prediction_repo: IPredictionRepository):
        self.lms_repo = lms_repo
        self.prediction_repo = prediction_repo

    def execute(self) -> list[dict]:
        courses = self.lms_repo.list_courses()
        prioritized = []

        for course in courses:
            total_predicted_demand = 0.0
            for skill_id in course.target_skills:
                # Obtener las últimas predicciones para cada skill del curso
                predictions = self.prediction_repo.get_latest_for_skill(skill_id)
                if predictions:
                    # Sumar el valor estimado para el horizonte más lejano (o promedio)
                    total_predicted_demand += sum(p.estimated_value for p in predictions)
            
            prioritized.append({
                "course_title": course.title,
                "provider": course.provider,
                "score": total_predicted_demand,
                "skills": len(course.target_skills)
            })

        # Ordenar por score descendente
        return sorted(prioritized, key=lambda x: x["score"], reverse=True)
