#!/usr/bin/env python3
"""
YouTube Channel Guest Scraper using yt-dlp
Extracts video titles and descriptions to identify podcast guests
"""

import json
import subprocess
import sys
from pathlib import Path


def scrape_channel_videos(channel_url, output_file="channel_videos.json"):
    """
    Scrape all videos from a YouTube channel using yt-dlp

    Args:
        channel_url: URL of the YouTube channel (e.g., https://www.youtube.com/@channelname/videos)
        output_file: JSON file to save results
    """
    print(f"Scraping channel: {channel_url}")
    print("This may take a few minutes depending on the number of videos...\n")

    try:
        # Use yt-dlp to extract video metadata without downloading videos
        cmd = [
            "yt-dlp",
            "--skip-download",
            "--dump-json",
            "--flat-playlist",
            "--playlist-end", "1000",  # Limit to first 1000 videos
            channel_url
        ]

        result = subprocess.run(cmd, capture_output=True, text=True, check=True)

        # Parse JSON lines (each line is a separate JSON object)
        videos = []
        for line in result.stdout.strip().split('\n'):
            if line:
                video_data = json.loads(line)
                videos.append({
                    'title': video_data.get('title', 'N/A'),
                    'url': f"https://www.youtube.com/watch?v={video_data.get('id', '')}",
                    'upload_date': video_data.get('upload_date', 'N/A'),
                    'duration': video_data.get('duration', 0),
                    'view_count': video_data.get('view_count', 0)
                })

        print(f"Found {len(videos)} videos")
        print("\nNow fetching detailed descriptions (this will take longer)...\n")

        # Fetch detailed info including descriptions for each video
        detailed_videos = []
        for i, video in enumerate(videos, 1):
            print(f"Fetching {i}/{len(videos)}: {video['title'][:60]}...")

            cmd_detail = [
                "yt-dlp",
                "--skip-download",
                "--dump-json",
                video['url']
            ]

            try:
                result_detail = subprocess.run(cmd_detail, capture_output=True, text=True, check=True)
                video_detail = json.loads(result_detail.stdout)

                detailed_videos.append({
                    'title': video_detail.get('title', 'N/A'),
                    'url': video['url'],
                    'description': video_detail.get('description', ''),
                    'upload_date': video_detail.get('upload_date', 'N/A'),
                    'duration': video_detail.get('duration', 0),
                    'view_count': video_detail.get('view_count', 0),
                    'channel': video_detail.get('channel', 'N/A')
                })
            except subprocess.CalledProcessError as e:
                print(f"  Warning: Failed to fetch details for this video")
                detailed_videos.append(video)

        # Save to JSON file
        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(detailed_videos, f, indent=2, ensure_ascii=False)

        print(f"\n✓ Scraped {len(detailed_videos)} videos")
        print(f"✓ Data saved to: {output_file}")

        return detailed_videos

    except subprocess.CalledProcessError as e:
        print(f"Error running yt-dlp: {e}")
        print(f"stderr: {e.stderr}")
        sys.exit(1)
    except FileNotFoundError:
        print("Error: yt-dlp not found. Please install it first:")
        print("  pip install yt-dlp")
        print("  or: brew install yt-dlp")
        sys.exit(1)


def extract_guests(videos, output_file="guests.txt"):
    """
    Extract and display guest information from video titles and descriptions

    Args:
        videos: List of video dictionaries
        output_file: Text file to save guest list
    """
    print(f"\n{'='*80}")
    print("GUEST LIST")
    print(f"{'='*80}\n")

    guests = []

    for video in videos:
        title = video.get('title', '')
        description = video.get('description', '')

        # Common patterns for guest names in podcast titles
        # Customize these patterns based on the channel's format
        guest_info = {
            'title': title,
            'url': video.get('url', ''),
            'upload_date': video.get('upload_date', 'N/A'),
            'description_preview': description[:200] + '...' if len(description) > 200 else description
        }

        guests.append(guest_info)

        # Print to console
        print(f"Title: {title}")
        print(f"Date: {video.get('upload_date', 'N/A')}")
        print(f"URL: {video.get('url', '')}")
        print(f"Description preview:\n{guest_info['description_preview']}")
        print(f"{'-'*80}\n")

    # Save to text file
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(f"Guest List - Total Videos: {len(guests)}\n")
        f.write(f"{'='*80}\n\n")

        for guest in guests:
            f.write(f"Title: {guest['title']}\n")
            f.write(f"Date: {guest['upload_date']}\n")
            f.write(f"URL: {guest['url']}\n")
            f.write(f"Description:\n{guest['description_preview']}\n")
            f.write(f"{'-'*80}\n\n")

    print(f"✓ Guest list saved to: {output_file}")


def main():
    if len(sys.argv) < 2:
        print("Usage: python youtube_guest_scraper.py <channel_url>")
        print("\nExample:")
        print("  python youtube_guest_scraper.py https://www.youtube.com/@howiaipodcast/videos")
        sys.exit(1)

    channel_url = sys.argv[1]

    # Scrape videos
    videos = scrape_channel_videos(channel_url)

    # Extract and display guests
    extract_guests(videos)


if __name__ == "__main__":
    main()
