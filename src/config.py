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
# Career page URLs for reference:
#   - Anduril: https://www.anduril.com/careers
#   - Skydio: https://www.skydio.com/careers#job-listing
#   - Shield AI: https://jobs.lever.co/shieldai
#   - Pyka: https://jobs.lever.co/pyka
#   - Zipline: https://www.zipline.com/careers/open-roles
#   - Wing: https://wing.com/careers#job-list
#   - Neros: https://job-boards.greenhouse.io/nerostechnologies
#   - Pivotal: https://jobs.lever.co/pivotal
#   - AEVEX: https://job-boards.greenhouse.io/aevexaerospace
COMPANIES = [
    {"name": "Anduril", "platform": "greenhouse", "board_id": "andurilindustries"},
    {"name": "Skydio", "platform": "greenhouse", "board_id": "skydio"},
    {"name": "Shield AI", "platform": "lever", "board_id": "shieldai"},
    {"name": "Pyka", "platform": "lever", "board_id": "pyka"},
    {"name": "Zipline", "platform": "greenhouse", "board_id": "flyzipline"},
    {"name": "Wing", "platform": "greenhouse", "board_id": "wing"},
    {"name": "Neros Technologies", "platform": "greenhouse", "board_id": "nerostechnologies"},
    {"name": "Pivotal", "platform": "lever", "board_id": "pivotal"},
    {"name": "AEVEX Aerospace", "platform": "greenhouse", "board_id": "aevexaerospace"},
]

# Companies that don't use Greenhouse/Lever (for reference):
# - AeroVironment: https://avinc.dejobs.org/jobs/
# - Red Cat / Teal Drones: https://tealdrones.com/careers/
# - Brinc Drones: https://brincdrones.com/work-at-brinc/
# - Insitu (Boeing): https://insitu.wd1.myworkdayjobs.com/Careers
# - Unusual Machines: https://www.unusualmachines.com/careers
# - Silent Falcon UAS: https://silentfalconuas.com/jobs
# - Lockheed Martin: https://www.lockheedmartinjobs.com/search-jobs
# - Northrop Grumman: https://ngc.wd1.myworkdayjobs.com/Northrop_Grumman_External_Site
# - General Dynamics: https://www.gd.com/careers/job-search

# File to store seen job IDs
SEEN_JOBS_FILE = os.getenv("SEEN_JOBS_FILE", "data/seen_jobs.json")
