"""Jobvite job board scraper."""

import os
import requests
from .base import BaseScraper, Job


class JobviteScraper(BaseScraper):
    """Scraper for Jobvite job boards.

    Requires API credentials set via environment variables:
    - JOBVITE_API_KEY: API key issued by Jobvite
    - JOBVITE_SECRET_KEY: Service secret key
    """

    BASE_URL = "https://api.jobvite.com/v1/jobFeed"

    def __init__(self):
        self.api_key = os.getenv("JOBVITE_API_KEY")
        self.secret_key = os.getenv("JOBVITE_SECRET_KEY")

    def fetch_jobs(self, board_id: str, company_name: str) -> list[Job]:
        """Fetch all jobs from a Jobvite job board.

        Args:
            board_id: The Jobvite company ID (found in Admin/Profile Career Site section)
            company_name: Display name for the company
        """
        if not self.api_key or not self.secret_key:
            print(f"Skipping {company_name}: JOBVITE_API_KEY and JOBVITE_SECRET_KEY required")
            return []

        params = {
            "api": self.api_key,
            "sc": self.secret_key,
            "companyId": board_id,
            "count": 500,
        }

        try:
            response = requests.get(self.BASE_URL, params=params, timeout=30)
            response.raise_for_status()
            data = response.json()
        except requests.RequestException as e:
            print(f"Error fetching jobs from Jobvite ({company_name}): {e}")
            return []

        jobs = []
        for job_data in data.get("requisitions", []):
            job = Job(
                id=f"jv_{board_id}_{job_data.get('eId', '')}",
                title=job_data.get("title", "Unknown"),
                company=company_name,
                location=self._extract_location(job_data),
                url=job_data.get("detailUrl", ""),
                department=job_data.get("department"),
                description=job_data.get("briefDescription", "")[:1000],
            )
            jobs.append(job)

        return jobs

    def _extract_location(self, job_data: dict) -> str:
        """Extract location from job data."""
        location = job_data.get("location", "Unknown")
        return location if location else "Unknown"
