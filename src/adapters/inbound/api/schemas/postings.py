from pydantic import BaseModel

from src.application.dtos.job_posting_dto import JobPostingDTO


class IngestPostingsRequest(BaseModel):
    items: list[JobPostingDTO]


class IngestPostingsResponse(BaseModel):
    ingested: int
