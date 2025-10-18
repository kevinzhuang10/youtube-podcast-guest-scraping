#!/usr/bin/env python3
"""
Extract LinkedIn profiles from video descriptions
"""

import json
import re


def extract_linkedin_from_description(description):
    """
    Extract LinkedIn URL from video description

    Returns:
        str: LinkedIn URL or None
    """
    # Pattern to match LinkedIn URLs
    linkedin_pattern = r'LinkedIn:\s*(https?://(?:www\.)?linkedin\.com/in/[^\s\)]+)'
    match = re.search(linkedin_pattern, description)

    if match:
        return match.group(1).rstrip('/')

    return None


def extract_guest_info(title, description):
    """
    Extract guest name and company from title and description

    Returns:
        dict: Guest information
    """
    guest_name = None
    company = None

    # Extract name from title pattern: "... | Name (Company)" or "... | Name"
    title_pattern1 = r'\|\s*([A-Z][a-zA-Z\s\.\-]+?)(?:\s*\(|$)'
    match1 = re.search(title_pattern1, title)

    if match1:
        guest_name = match1.group(1).strip()
        # Remove common suffixes
        guest_name = re.sub(r'\s+\(.*$', '', guest_name)

    # Try to get from description first line
    if not guest_name and description:
        # Pattern: "First Last is a/the ..."
        first_line = description.split('\n')[0]
        desc_pattern = r'^([A-Z][a-z]+(?:\s+[A-Z][a-z]+)+?)\s+(?:is|was)\s+'
        match_desc = re.search(desc_pattern, first_line)
        if match_desc:
            guest_name = match_desc.group(1).strip()

    # Extract company from title: "(Title at Company)" or "(Company)"
    company_pattern = r'\((?:.*?at\s+)?([A-Z][a-zA-Z\s\.&\-]+?)\)'
    match_company = re.search(company_pattern, title)
    if match_company:
        company = match_company.group(1).strip()

    # Also try description
    if not company and description:
        first_line = description.split('\n')[0]
        # Various patterns for company mentions
        patterns = [
            r'at\s+([A-Z][a-zA-Z\s\.&\-]+?)(?:,|\.|$|\s+where)',
            r'of\s+([A-Z][a-zA-Z\s\.&\-]+?)(?:,|\.|$|\s+where)',
        ]
        for pattern in patterns:
            match = re.search(pattern, first_line)
            if match:
                company = match.group(1).strip()
                break

    return {
        'name': guest_name,
        'company': company
    }


def process_videos():
    """
    Process video data and extract LinkedIn profiles
    """
    print("Loading video data...")

    with open('channel_videos.json', 'r', encoding='utf-8') as f:
        videos = json.load(f)

    enriched_videos = []

    print(f"\nProcessing {len(videos)} videos...\n")

    for i, video in enumerate(videos, 1):
        title = video.get('title', '')
        description = video.get('description', '')

        # Extract guest info
        guest_info = extract_guest_info(title, description)

        # Extract LinkedIn
        linkedin_url = extract_linkedin_from_description(description)

        # Add to video data
        video['guest_name'] = guest_info['name']
        video['company'] = guest_info['company']
        video['linkedin_url'] = linkedin_url

        enriched_videos.append(video)

        print(f"{i}. {title[:70]}...")
        if guest_info['name']:
            print(f"   Guest: {guest_info['name']}")
        if guest_info['company']:
            print(f"   Company: {guest_info['company']}")
        if linkedin_url:
            print(f"   LinkedIn: {linkedin_url}")
        else:
            print(f"   LinkedIn: Not found in description")
        print()

    # Save enriched JSON
    with open('guests_with_linkedin.json', 'w', encoding='utf-8') as f:
        json.dump(enriched_videos, f, indent=2, ensure_ascii=False)

    print(f"✓ Saved enriched data to: guests_with_linkedin.json\n")

    # Generate formatted output
    generate_formatted_output(enriched_videos)


def generate_formatted_output(videos):
    """
    Generate formatted text output with guest information
    """
    with open('guests_with_linkedin.txt', 'w', encoding='utf-8') as f:
        f.write("How I AI Podcast - Guest List with LinkedIn Profiles\n")
        f.write(f"{'='*80}\n")
        f.write(f"Total Episodes: {len(videos)}\n")
        f.write(f"{'='*80}\n\n")

        for i, video in enumerate(videos, 1):
            f.write(f"{i}. {video.get('title', 'N/A')}\n")
            f.write(f"   Upload Date: {video.get('upload_date', 'N/A')}\n")

            if video.get('guest_name'):
                f.write(f"   Guest: {video['guest_name']}\n")

            if video.get('company'):
                f.write(f"   Company: {video['company']}\n")

            if video.get('linkedin_url'):
                f.write(f"   LinkedIn: {video['linkedin_url']}\n")
            else:
                f.write(f"   LinkedIn: Not available\n")

            f.write(f"   YouTube: {video.get('url', '')}\n")
            f.write(f"{'-'*80}\n\n")

    print(f"✓ Generated formatted guest list: guests_with_linkedin.txt")

    # Print summary
    linkedin_count = sum(1 for v in videos if v.get('linkedin_url'))
    print(f"\nSummary:")
    print(f"  Total videos: {len(videos)}")
    print(f"  LinkedIn profiles found: {linkedin_count}")
    print(f"  Missing LinkedIn: {len(videos) - linkedin_count}")


if __name__ == "__main__":
    process_videos()
