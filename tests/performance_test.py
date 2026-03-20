import time
import uuid
from datetime import date
from src.application.use_cases.extract_skills import ExtractSkills
from src.adapters.outbound.nlp.spacy_nlp_engine import SpacyNLPEngine
from src.application.dtos.job_posting_dto import JobPostingDTO

def run_load_test(n_postings: int = 100):
    print(f"--- Iniciando prueba de carga con {n_postings} vacantes ---")
    nlp_engine = SpacyNLPEngine()
    use_case = ExtractSkills(nlp_engine)
    
    sample_text = """
    We are looking for a Senior Software Engineer with 5+ years of experience in Python and FastAPI.
    The ideal candidate should have strong knowledge of AWS, Docker, and PostgreSQL.
    Experience with Machine Learning and Natural Language Processing is a plus.
    Excellent communication skills and ability to work in an agile team.
    """
    
    postings = [
        JobPostingDTO(
            id=uuid.uuid4(),
            title=f"Engineer {i}",
            description=sample_text,
            industry="Tech",
            country="US",
            posted_at=date.today(),
            skills_raw=[]
        ) for i in range(n_postings)
    ]
    
    start_time = time.time()
    for posting in postings:
        use_case.execute(posting)
    end_time = time.time()
    
    total_time = end_time - start_time
    avg_time = total_time / n_postings
    
    print(f"Tiempo total: {total_time:.2f} segundos")
    print(f"Tiempo promedio por vacante: {avg_time:.4f} segundos")
    print(f"Capacidad estimada: {3600 / avg_time:.0f} vacantes/hora")
    print("--- Prueba finalizada ---")

if __name__ == "__main__":
    # Ejecutar con un número pequeño para demostración, aumentar para pruebas reales
    run_load_test(50)
