from apscheduler.schedulers.background import BackgroundScheduler

from src.infrastructure.di_container import build_container


def build_scheduler() -> BackgroundScheduler:
    scheduler = BackgroundScheduler()
    container = build_container()
    scheduler.add_job(container["train_prediction_model"].execute, "interval", hours=24, id="retrain-models")
    return scheduler
