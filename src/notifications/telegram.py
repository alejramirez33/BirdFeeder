"""Telegram notification sender."""

import requests
from typing import Optional


class TelegramNotifier:
    """Send notifications via Telegram bot."""

    API_URL = "https://api.telegram.org/bot{token}/sendMessage"

    def __init__(self, bot_token: str, chat_id: str):
        self.bot_token = bot_token
        self.chat_id = chat_id
        self.api_url = self.API_URL.format(token=bot_token)

    def send_message(self, message: str, parse_mode: str = "HTML") -> bool:
        """Send a message via Telegram."""
        if not self.bot_token or not self.chat_id:
            print("Telegram not configured, skipping notification")
            return False

        payload = {
            "chat_id": self.chat_id,
            "text": message,
            "parse_mode": parse_mode,
            "disable_web_page_preview": True,
        }

        try:
            response = requests.post(self.api_url, json=payload, timeout=10)
            response.raise_for_status()
            return True
        except requests.RequestException as e:
            print(f"Error sending Telegram message: {e}")
            return False

    def send_job_alert(
        self,
        title: str,
        company: str,
        location: str,
        url: str,
        matched_keywords: list[str],
        department: Optional[str] = None,
    ) -> bool:
        """Send a formatted job alert."""
        keywords_str = ", ".join(matched_keywords)
        dept_str = f"\n<b>Department:</b> {department}" if department else ""

        message = (
            f"🎯 <b>New Job Match!</b>\n\n"
            f"<b>Title:</b> {self._escape_html(title)}\n"
            f"<b>Company:</b> {self._escape_html(company)}\n"
            f"<b>Location:</b> {self._escape_html(location)}"
            f"{dept_str}\n"
            f"<b>Keywords:</b> {self._escape_html(keywords_str)}\n\n"
            f"<a href=\"{url}\">Apply Now</a>"
        )

        return self.send_message(message)

    def send_summary(self, new_jobs_count: int, total_scanned: int) -> bool:
        """Send a summary message."""
        if new_jobs_count == 0:
            message = f"✅ Job scan complete. Scanned {total_scanned} jobs, no new matches found."
        else:
            message = f"📊 Job scan complete. Found {new_jobs_count} new matching jobs out of {total_scanned} scanned."

        return self.send_message(message)

    def _escape_html(self, text: str) -> str:
        """Escape HTML special characters."""
        return (
            text.replace("&", "&amp;")
            .replace("<", "&lt;")
            .replace(">", "&gt;")
        )
