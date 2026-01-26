# BirdFeeder - Drone Industry Job Monitor

Automated job scraper that monitors Greenhouse, Lever, and Jobvite job boards for drone industry positions and sends alerts via Telegram when new jobs match your keywords.

## Features

- Scrapes job boards from major drone companies (Anduril, Skydio, Shield AI, Pyka, AeroVironment, etc.)
- Keyword-based filtering (drone, FPV, UAS, mesh, MANET, tactical, etc.)
- Telegram notifications for new matching jobs
- GitHub Actions for free automated monitoring (runs every 6 hours)
- Deduplication to avoid repeat alerts

## Monitored Companies

| Company | Platform | Focus Area |
|---------|----------|------------|
| Anduril | Greenhouse | Defense drones |
| Skydio | Greenhouse | Autonomous drones |
| Shield AI | Greenhouse | AI-powered aircraft |
| Pyka | Lever | Autonomous cargo aircraft |
| AeroVironment | Greenhouse | Tactical UAS |
| Zipline | Lever | Delivery drones |
| Wing | Lever | Delivery drones |
| Neros Technologies | Greenhouse | Defense/FPV drones |
| Pivotal | Lever | VTOL aircraft |
| AEVEX Aerospace | Greenhouse | ISR/Defense aerospace |
| Edge Autonomy | Jobvite* | UAS/Autonomous systems |

*Requires Jobvite API credentials (see [Jobvite Configuration](#jobvite-configuration))

### Companies Not Using Greenhouse/Lever

These companies use custom job portals and require manual checking:

- [Red Cat / Teal Drones](https://tealdrones.com/careers/)
- [Brinc Drones](https://brincdrones.com/work-at-brinc/)
- [Insitu (Boeing)](https://insitu.wd1.myworkdayjobs.com/Careers)
- [Unusual Machines](https://www.unusualmachines.com/careers)
- [Silent Falcon UAS](https://silentfalconuas.com/jobs)
- [Lockheed Martin](https://www.lockheedmartinjobs.com/search-jobs)
- [Northrop Grumman](https://ngc.wd1.myworkdayjobs.com/Northrop_Grumman_External_Site)
- [General Dynamics](https://www.gd.com/careers/job-search)
- [Launch Firestorm](https://www.launchfirestorm.com/careers)

## Quick Start

### 1. Set Up Telegram Bot

1. Message [@BotFather](https://t.me/botfather) on Telegram
2. Create a new bot with `/newbot`
3. Save the bot token provided
4. Start a chat with your new bot
5. Get your chat ID by visiting:
   ```
   https://api.telegram.org/bot<YOUR_BOT_TOKEN>/getUpdates
   ```
   Send a message to your bot first, then check the response for `chat.id`

### 2. Configure GitHub Secrets

In your GitHub repository, go to **Settings > Secrets and variables > Actions** and add:

- `TELEGRAM_BOT_TOKEN` - Your bot token from BotFather
- `TELEGRAM_CHAT_ID` - Your chat ID

#### Jobvite Configuration

To monitor companies using Jobvite (like Edge Autonomy), you'll need API credentials:

- `JOBVITE_API_KEY` - API key from Jobvite
- `JOBVITE_SECRET_KEY` - Secret key from Jobvite

Contact the company's recruiting team or Jobvite support to request API access. Without these keys, Jobvite companies will be skipped during monitoring.

### 3. Enable GitHub Actions

The workflow runs automatically every 6 hours. You can also:
- Trigger manually from **Actions** tab > **Job Monitor** > **Run workflow**
- Modify the schedule in `.github/workflows/job-monitor.yml`

## Local Development

### Installation

```bash
# Clone the repository
git clone https://github.com/yourusername/BirdFeeder.git
cd BirdFeeder

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Configure environment
cp .env.example .env
# Edit .env with your Telegram credentials
```

### Running Locally

```bash
python src/job_monitor.py
```

## Configuration

### Adding Companies

Edit `src/config.py` to add more companies:

```python
COMPANIES = [
    {"name": "Company Name", "platform": "greenhouse", "board_id": "company-id"},
    {"name": "Another Co", "platform": "lever", "board_id": "another-co"},
    {"name": "Third Co", "platform": "jobvite", "board_id": "company-id"},
]
```

**Finding board IDs:**
- Greenhouse: Look at the company's careers page URL, e.g., `boards.greenhouse.io/andurilindustries` → `andurilindustries`
- Lever: Look at the careers page URL, e.g., `jobs.lever.co/pyka` → `pyka`
- Jobvite: The company ID from Admin/Profile Career Site section (requires API access)

### Customizing Keywords

Edit the `KEYWORDS` list in `src/config.py`:

```python
KEYWORDS = [
    "drone",
    "fpv",
    "uas",
    "mesh",
    "manet",
    "tactical",
    # Add your keywords here
]
```

## Project Structure

```
BirdFeeder/
├── .github/
│   └── workflows/
│       └── job-monitor.yml    # GitHub Actions workflow
├── data/
│   └── seen_jobs.json         # Tracks seen job IDs
├── src/
│   ├── config.py              # Configuration settings
│   ├── job_monitor.py         # Main script
│   ├── scrapers/
│   │   ├── base.py            # Base scraper class
│   │   ├── greenhouse.py      # Greenhouse API scraper
│   │   ├── jobvite.py         # Jobvite API scraper
│   │   └── lever.py           # Lever API scraper
│   └── notifications/
│       └── telegram.py        # Telegram notification sender
├── .env.example               # Environment template
├── .gitignore
├── requirements.txt
└── README.md
```

## GitHub Actions Schedule

The default schedule runs every 6 hours (4 times daily), which stays well within GitHub's free tier limits:
- Free tier: 2,000 minutes/month
- This workflow uses ~1-2 minutes per run
- 4 runs/day × 30 days × 2 min = ~240 minutes/month

To change the schedule, edit the cron expression in `.github/workflows/job-monitor.yml`:

```yaml
on:
  schedule:
    - cron: '0 */6 * * *'  # Every 6 hours
    # Other examples:
    # - cron: '0 9 * * *'    # Daily at 9 AM UTC
    # - cron: '0 */12 * * *' # Every 12 hours
```

## Troubleshooting

### No Telegram notifications

1. Verify bot token and chat ID are correct
2. Ensure you've started a conversation with your bot
3. Check the Actions logs for error messages

### Missing jobs from a company

1. Verify the company's board ID is correct
2. Check if the company uses Greenhouse or Lever
3. Some companies may have multiple job boards

### Rate limiting

The APIs used are public and have generous limits. If issues occur:
1. Add delays between requests in the scrapers
2. Reduce the workflow run frequency

## License

MIT License - See LICENSE file for details.
