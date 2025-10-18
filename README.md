# YouTube Podcast Guest Scraper

A Python tool to scrape YouTube podcast channels and extract guest information including LinkedIn profiles from video descriptions.

## Features

- 📹 Scrapes all videos from a YouTube channel using `yt-dlp`
- 👥 Extracts guest names and companies from video titles and descriptions
- 🔗 Automatically parses LinkedIn profile URLs from video descriptions
- 📊 Outputs data in both JSON and human-readable text formats
- 🚀 No API keys required

## Installation

1. Clone this repository:
```bash
git clone https://github.com/yourusername/youtube-podcast-guest-scraping.git
cd youtube-podcast-guest-scraping
```

2. Install required dependencies:
```bash
pip install yt-dlp
```

## Usage

### Step 1: Scrape Channel Videos

Run the main scraper to fetch all videos and their descriptions:

```bash
python3 youtube_guest_scraper.py "https://www.youtube.com/@channelname/videos"
```

**Example:**
```bash
python3 youtube_guest_scraper.py "https://www.youtube.com/@howiaipodcast/videos"
```

This will generate:
- `channel_videos.json` - Full video data with titles, descriptions, URLs, dates, etc.
- `guests.txt` - Formatted text file with guest information

### Step 2: Extract LinkedIn Profiles

Run the LinkedIn extractor to parse guest information and LinkedIn URLs:

```bash
python3 extract_linkedin.py
```

This will generate:
- `guests_with_linkedin.json` - Enriched data with guest names, companies, and LinkedIn URLs
- `guests_with_linkedin.txt` - Formatted guest list with LinkedIn profiles

## Output Example

The generated `guests_with_linkedin.txt` file looks like:

```
How I AI Podcast - Guest List with LinkedIn Profiles
================================================================================
Total Episodes: 27
================================================================================

1. Evals, error analysis, and better prompts: A systematic approach to improving your AI products
   Upload Date: 20251013
   Guest: Hamel Husain
   LinkedIn: https://www.linkedin.com/in/hamelhusain/
   YouTube: https://www.youtube.com/watch?v=PgzOBNse2EA
--------------------------------------------------------------------------------

2. "I'm incapable of doing my job without AI": How this PM uses Claude + ChatGPT as his second brain
   Upload Date: 20251006
   Guest: Amir Klein
   Company: Monday
   LinkedIn: https://www.linkedin.com/in/amir-klein-9b8444189
   YouTube: https://www.youtube.com/watch?v=Qj-67aJmEDA
--------------------------------------------------------------------------------
```

## How It Works

1. **Video Scraping** (`youtube_guest_scraper.py`):
   - Uses `yt-dlp` to fetch video metadata without downloading videos
   - First gets a list of all videos in the channel
   - Then fetches detailed information including full descriptions for each video

2. **LinkedIn Extraction** (`extract_linkedin.py`):
   - Parses video titles and descriptions using regex patterns
   - Extracts guest names, company affiliations, and LinkedIn URLs
   - Generates formatted output files

## Requirements

- Python 3.6+
- yt-dlp

## Use Cases

- Research podcast guests for potential collaborations
- Build contact lists from podcast channels
- Analyze guest demographics and company representation
- Track guest appearances across multiple channels

## Notes

- The scraper respects YouTube's rate limits by processing videos sequentially
- Generated files are excluded from version control (see `.gitignore`)
- LinkedIn URLs are only extracted if they're already present in video descriptions

## Example Channels

Works great with video podcast channels like:
- [How I AI](https://www.youtube.com/@howiaipodcast/videos)
- [Lenny's Podcast](https://www.youtube.com/@LennysPodcast/videos)
- [The Tim Ferriss Show](https://www.youtube.com/@timferriss/videos)
- Any YouTube channel with consistent guest formatting

## License

MIT License - feel free to use and modify as needed.

## Contributing

Contributions welcome! Feel free to open issues or submit pull requests.

## Disclaimer

This tool is for educational and research purposes. Please respect YouTube's Terms of Service and rate limits. Do not use this tool for spam or commercial scraping without permission.
