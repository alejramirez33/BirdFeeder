"""Configuration for job monitoring system."""

import os
from dotenv import load_dotenv

load_dotenv()

# Telegram configuration
TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
TELEGRAM_CHAT_ID = os.getenv("TELEGRAM_CHAT_ID")

# Keywords to match (case-insensitive)
KEYWORDS = [
    "drone",
    "fpv",
    "uas",
    "mesh",
    "manet",
    "tactical",
    "uav",
    "unmanned",
    "autonomous flight",
    "flight software",
]

# Companies to monitor
# Format: {"name": str, "platform": "greenhouse"|"lever", "board_id": str}
COMPANIES = [
    {"name": "Anduril", "platform": "greenhouse", "board_id": "andurilindustries"},
    {"name": "Skydio", "platform": "greenhouse", "board_id": "skydio"},
    {"name": "Shield AI", "platform": "greenhouse", "board_id": "shieldai"},
    {"name": "Pyka", "platform": "lever", "board_id": "pyka"},
    {"name": "AeroVironment", "platform": "greenhouse", "board_id": "aaborncareers"},
    {"name": "Zipline", "platform": "lever", "board_id": "flyzipline"},
    {"name": "Wing", "platform": "lever", "board_id": "wing"},
    {"name": "Neros Technologies", "platform": "greenhouse", "board_id": "nerostechnologies"},
    {"name": "Pivotal", "platform": "lever", "board_id": "pivotal"},
    {"name": "AEVEX Aerospace", "platform": "greenhouse", "board_id": "aevexaerospace"},
    {"name": "Edge Autonomy", "platform": "jobvite", "board_id": "edgeautonomy"},
]

# Companies that don't use Greenhouse/Lever (for reference):
# - Red Cat / Teal Drones: https://tealdrones.com/careers/
# - Brinc Drones: https://brincdrones.com/work-at-brinc/
# - Insitu (Boeing): https://insitu.wd1.myworkdayjobs.com/Careers
# - Unusual Machines: https://www.unusualmachines.com/careers
# - Silent Falcon UAS: https://silentfalconuas.com/jobs
# - Lockheed Martin: https://www.lockheedmartinjobs.com/search-jobs
# - Northrop Grumman: https://ngc.wd1.myworkdayjobs.com/Northrop_Grumman_External_Site
# - General Dynamics: https://www.gd.com/careers/job-search
# - Launch Firestorm: https://www.launchfirestorm.com/careers

# File to store seen job IDs
SEEN_JOBS_FILE = os.getenv("SEEN_JOBS_FILE", "data/seen_jobs.json")
