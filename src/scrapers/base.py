"""Base scraper class."""

from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import Optional


@dataclass
class Job:
    """Represents a job posting."""

    id: str
    title: str
    company: str
    location: str
    url: str
    department: Optional[str] = None
    description: Optional[str] = None

    def matches_keywords(self, keywords: list[str]) -> list[str]:
        """Check if job matches any keywords. Returns list of matched keywords."""
        matched = []
        searchable = f"{self.title} {self.department or ''} {self.description or ''}".lower()

        for keyword in keywords:
            if keyword.lower() in searchable:
                matched.append(keyword)

        return matched


class BaseScraper(ABC):
    """Abstract base class for job board scrapers."""

    @abstractmethod
    def fetch_jobs(self, board_id: str, company_name: str) -> list[Job]:
        """Fetch all jobs from a company's job board."""
        pass
