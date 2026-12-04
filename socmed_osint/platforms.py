"""Platform definitions for social media OSINT lookups.

Each platform entry contains:
  - name: human-readable platform name
  - url_pattern: URL template with {username} placeholder
  - indicator: substring to look for in response to confirm profile exists
"""

PLATFORMS = [
    {
        "name": "Instagram",
        "url_pattern": "https://www.instagram.com/{username}/",
        "indicator": "instagram",
    },
    {
        "name": "TikTok",
        "url_pattern": "https://www.tiktok.com/@{username}",
        "indicator": "tiktok",
    },
    {
        "name": "Facebook",
        "url_pattern": "https://www.facebook.com/{username}/",
        "indicator": "facebook",
    },
    {
        "name": "Pinterest",
        "url_pattern": "https://www.pinterest.com/{username}/",
        "indicator": "pinterest",
    },
    {
        "name": "Twitter / X",
        "url_pattern": "https://x.com/{username}",
        "indicator": "x.com",
    },
    {
        "name": "GitHub",
        "url_pattern": "https://github.com/{username}",
        "indicator": "github",
    },
    {
        "name": "Reddit",
        "url_pattern": "https://www.reddit.com/user/{username}/",
        "indicator": "reddit",
    },
    {
        "name": "YouTube",
        "url_pattern": "https://www.youtube.com/@{username}",
        "indicator": "youtube",
    },
    {
        "name": "Twitch",
        "url_pattern": "https://www.twitch.tv/{username}",
        "indicator": "twitch",
    },
    {
        "name": "LinkedIn",
        "url_pattern": "https://www.linkedin.com/in/{username}/",
        "indicator": "linkedin",
    },
]

PLATFORM_NAMES = [p["name"] for p in PLATFORMS]
