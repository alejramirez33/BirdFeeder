#!/usr/bin/env python3
"""Main job monitoring script."""

import json
import os
import sys
from pathlib import Path

# Add src to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent))

from src.config import (
    COMPANIES,
    KEYWORDS,
    SEEN_JOBS_FILE,
    TELEGRAM_BOT_TOKEN,
    TELEGRAM_CHAT_ID,
)
from src.scrapers import GreenhouseScraper, JobviteScraper, LeverScraper
from src.scrapers.base import Job
from src.notifications import TelegramNotifier


def load_seen_jobs(filepath: str) -> set[str]:
    """Load previously seen job IDs from file."""
    try:
        with open(filepath, "r") as f:
            data = json.load(f)
            return set(data.get("seen_ids", []))
    except (FileNotFoundError, json.JSONDecodeError):
        return set()


def save_seen_jobs(filepath: str, job_ids: set[str]) -> None:
    """Save seen job IDs to file."""
    os.makedirs(os.path.dirname(filepath) or ".", exist_ok=True)
    with open(filepath, "w") as f:
        json.dump({"seen_ids": list(job_ids)}, f, indent=2)


def fetch_all_jobs() -> list[Job]:
    """Fetch jobs from all configured companies."""
    greenhouse = GreenhouseScraper()
    jobvite = JobviteScraper()
    lever = LeverScraper()

    all_jobs = []

    for company in COMPANIES:
        print(f"Fetching jobs from {company['name']}...")

        if company["platform"] == "greenhouse":
            jobs = greenhouse.fetch_jobs(company["board_id"], company["name"])
        elif company["platform"] == "jobvite":
            jobs = jobvite.fetch_jobs(company["board_id"], company["name"])
        elif company["platform"] == "lever":
            jobs = lever.fetch_jobs(company["board_id"], company["name"])
        else:
            print(f"Unknown platform: {company['platform']}")
            continue

        print(f"  Found {len(jobs)} jobs")
        all_jobs.extend(jobs)

    return all_jobs


def filter_matching_jobs(
    jobs: list[Job], keywords: list[str]
) -> list[tuple[Job, list[str]]]:
    """Filter jobs that match any keyword. Returns list of (job, matched_keywords)."""
    matching = []

    for job in jobs:
        matched = job.matches_keywords(keywords)
        if matched:
            matching.append((job, matched))

    return matching


def main():
    """Main entry point."""
    print("=" * 50)
    print("Job Monitor - Drone Industry Jobs")
    print("=" * 50)
    print()

    # Initialize notifier
    notifier = TelegramNotifier(TELEGRAM_BOT_TOKEN, TELEGRAM_CHAT_ID)

    # Load previously seen jobs
    seen_jobs = load_seen_jobs(SEEN_JOBS_FILE)
    print(f"Loaded {len(seen_jobs)} previously seen job IDs")
    print()

    # Fetch all jobs
    all_jobs = fetch_all_jobs()
    print()
    print(f"Total jobs fetched: {len(all_jobs)}")

    # Filter for matching keywords
    matching_jobs = filter_matching_jobs(all_jobs, KEYWORDS)
    print(f"Jobs matching keywords: {len(matching_jobs)}")

    # Find new jobs
    new_jobs = [
        (job, keywords)
        for job, keywords in matching_jobs
        if job.id not in seen_jobs
    ]
    print(f"New jobs to alert: {len(new_jobs)}")
    print()

    # Send alerts for new jobs
    alerts_sent = 0
    for job, matched_keywords in new_jobs:
        print(f"Alerting: {job.title} at {job.company}")
        success = notifier.send_job_alert(
            title=job.title,
            company=job.company,
            location=job.location,
            url=job.url,
            matched_keywords=matched_keywords,
            department=job.department,
        )
        if success:
            alerts_sent += 1
            seen_jobs.add(job.id)

    # Send summary (only if Telegram is configured)
    if TELEGRAM_BOT_TOKEN and TELEGRAM_CHAT_ID:
        notifier.send_summary(alerts_sent, len(all_jobs))

    # Save updated seen jobs
    # Include all current job IDs to track them, even if they don't match keywords
    all_job_ids = {job.id for job in all_jobs}
    # Keep old IDs + new IDs (in case jobs are reposted later)
    updated_seen = seen_jobs.union(all_job_ids)
    save_seen_jobs(SEEN_JOBS_FILE, updated_seen)
    print(f"Saved {len(updated_seen)} job IDs to {SEEN_JOBS_FILE}")

    print()
    print("=" * 50)
    print(f"Complete! Sent {alerts_sent} alerts.")
    print("=" * 50)

    return 0 if alerts_sent >= 0 else 1


if __name__ == "__main__":
    sys.exit(main())
