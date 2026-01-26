"""Lever job board scraper."""

import requests
from .base import BaseScraper, Job


class LeverScraper(BaseScraper):
    """Scraper for Lever job boards."""

    BASE_URL = "https://api.lever.co/v0/postings/{board_id}"

    def fetch_jobs(self, board_id: str, company_name: str) -> list[Job]:
        """Fetch all jobs from a Lever job board."""
        url = self.BASE_URL.format(board_id=board_id)

        try:
            response = requests.get(url, timeout=30)
            response.raise_for_status()
            data = response.json()
        except requests.RequestException as e:
            print(f"Error fetching jobs from Lever ({company_name}): {e}")
            return []

        jobs = []
        for job_data in data:
            job = Job(
                id=f"lever_{board_id}_{job_data['id']}",
                title=job_data.get("text", "Unknown"),
                company=company_name,
                location=self._extract_location(job_data),
                url=job_data.get("hostedUrl", ""),
                department=job_data.get("categories", {}).get("team"),
                description=job_data.get("descriptionPlain", "")[:1000],
            )
            jobs.append(job)

        return jobs

    def _extract_location(self, job_data: dict) -> str:
        """Extract location from job data."""
        categories = job_data.get("categories", {})
        location = categories.get("location", "Unknown")
        return location if location else "Unknown"
