"""Greenhouse job board scraper."""

import requests
from .base import BaseScraper, Job


class GreenhouseScraper(BaseScraper):
    """Scraper for Greenhouse job boards."""

    BASE_URL = "https://boards-api.greenhouse.io/v1/boards/{board_id}/jobs"

    def fetch_jobs(self, board_id: str, company_name: str) -> list[Job]:
        """Fetch all jobs from a Greenhouse job board."""
        url = self.BASE_URL.format(board_id=board_id)

        try:
            response = requests.get(url, params={"content": "true"}, timeout=30)
            response.raise_for_status()
            data = response.json()
        except requests.RequestException as e:
            print(f"Error fetching jobs from Greenhouse ({company_name}): {e}")
            return []

        jobs = []
        for job_data in data.get("jobs", []):
            job = Job(
                id=f"gh_{board_id}_{job_data['id']}",
                title=job_data.get("title", "Unknown"),
                company=company_name,
                location=self._extract_location(job_data),
                url=job_data.get("absolute_url", ""),
                department=self._extract_department(job_data),
                description=self._strip_html(job_data.get("content", "")),
            )
            jobs.append(job)

        return jobs

    def _extract_location(self, job_data: dict) -> str:
        """Extract location from job data."""
        location = job_data.get("location", {})
        if isinstance(location, dict):
            return location.get("name", "Unknown")
        return str(location) if location else "Unknown"

    def _extract_department(self, job_data: dict) -> str | None:
        """Extract department from job data."""
        departments = job_data.get("departments", [])
        if departments:
            return departments[0].get("name")
        return None

    def _strip_html(self, html: str) -> str:
        """Remove HTML tags from string."""
        import re

        clean = re.sub(r"<[^>]+>", " ", html)
        clean = re.sub(r"\s+", " ", clean)
        return clean.strip()[:1000]  # Limit description length
