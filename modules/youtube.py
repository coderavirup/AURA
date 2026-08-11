import os
import math
from datetime import datetime, timezone

import requests
from dotenv import load_dotenv


load_dotenv()

YOUTUBE_API_KEY = os.getenv("YOUTUBE_API_KEY")


def youtube_search(query):

    # ==========================================
    # STEP 1: Search for more videos
    # ==========================================

    search_url = "https://www.googleapis.com/youtube/v3/search"

    search_params = {
        "part": "snippet",
        "q": query,
        "maxResults": 15,
        "type": "video",
        "key": YOUTUBE_API_KEY
    }

    try:

        search_response = requests.get(
            search_url,
            params=search_params,
            timeout=15
        )

        search_data = search_response.json()

    except requests.RequestException:

        return "Could not connect to YouTube."

    except ValueError:

        return "Invalid response from YouTube."

    if "items" not in search_data:

        return "No videos found."

    # ==========================================
    # STEP 2: Get video IDs
    # ==========================================

    video_ids = []

    for item in search_data["items"]:

        if "videoId" in item.get("id", {}):

            video_ids.append(
                item["id"]["videoId"]
            )

    if not video_ids:

        return "No videos found."

    # ==========================================
    # STEP 3: Get video details
    # ==========================================

    videos_url = (
        "https://www.googleapis.com/youtube/v3/videos"
    )

    videos_params = {
        "part": "snippet,statistics,contentDetails",
        "id": ",".join(video_ids),
        "key": YOUTUBE_API_KEY
    }

    try:

        videos_response = requests.get(
            videos_url,
            params=videos_params,
            timeout=15
        )

        videos_data = videos_response.json()

    except requests.RequestException:

        return "Could not get video details from YouTube."

    except ValueError:

        return "Invalid video details response."

    if "items" not in videos_data:

        return "Could not get video details."

    # ==========================================
    # STEP 4: Prepare video data
    # ==========================================

    videos = []

    # Keep original YouTube search order
    search_positions = {}

    for position, item in enumerate(
        search_data["items"]
    ):

        video_id = item.get(
            "id",
            {}
        ).get(
            "videoId"
        )

        if video_id:

            search_positions[video_id] = position

    for video in videos_data["items"]:

        snippet = video.get(
            "snippet",
            {}
        )

        statistics = video.get(
            "statistics",
            {}
        )

        title = snippet.get(
            "title",
            "Unknown Title"
        )

        channel = snippet.get(
            "channelTitle",
            "Unknown Channel"
        )

        video_id = video.get(
            "id",
            ""
        )

        video_url = (
            f"https://www.youtube.com/watch?v={video_id}"
        )

        # ==========================================
        # Statistics
        # ==========================================

        try:

            views = int(
                statistics.get(
                    "viewCount",
                    0
                )
            )

        except (ValueError, TypeError):

            views = 0

        try:

            likes = int(
                statistics.get(
                    "likeCount",
                    0
                )
            )

        except (ValueError, TypeError):

            likes = 0

        try:

            comments = int(
                statistics.get(
                    "commentCount",
                    0
                )
            )

        except (ValueError, TypeError):

            comments = 0

        # ==========================================
        # Published date
        # ==========================================

        published = snippet.get(
            "publishedAt",
            ""
        )

        videos.append(
            {
                "title": title,
                "channel": channel,
                "views": views,
                "likes": likes,
                "comments": comments,
                "published": published,
                "link": video_url,
                "search_index": search_positions.get(
                    video_id,
                    14
                )
            }
        )

    # ==========================================
    # STEP 5: Calculate scores
    # ==========================================

    total_videos = len(videos)

    for video in videos:

        views = video["views"]
        likes = video["likes"]
        comments = video["comments"]

        # ======================================
        # 1. Popularity score
        # ======================================

        popularity_score = math.log10(
            views + 1
        )

        # ======================================
        # 2. Engagement score
        # ======================================

        if views > 0:

            engagement_rate = (
                likes + comments
            ) / views

        else:

            engagement_rate = 0

        engagement_score = (
            engagement_rate * 1000
        )

        # ======================================
        # 3. Search relevance score
        # ======================================

        search_score = (
            total_videos
            - video["search_index"]
        )

        # ======================================
        # 4. Recency score
        # ======================================

        recency_score = 0

        try:

            published_date = datetime.fromisoformat(
                video["published"].replace(
                    "Z",
                    "+00:00"
                )
            )

            now = datetime.now(
                timezone.utc
            )

            age_days = (
                now - published_date
            ).days

            if age_days < 0:
                age_days = 0

            recency_score = max(
                0,
                5 - (age_days / 365)
            )

        except (ValueError, TypeError):

            recency_score = 0

        # ======================================
        # FINAL SCORE
        # ======================================

        video["score"] = (
            popularity_score * 2
            + engagement_score * 3
            + search_score * 1.5
            + recency_score
        )

    # ==========================================
    # STEP 6: Sort all videos
    # ==========================================

    videos.sort(
        key=lambda video: video["score"],
        reverse=True
    )

    # ==========================================
    # STEP 7: Keep only the best 5
    # ==========================================

    best_videos = videos[:5]

    # ==========================================
    # STEP 8: Format results
    # ==========================================

    result = (
        f'YouTube results for "{query}":\n\n'
    )

    for i, video in enumerate(
        best_videos,
        start=1
    ):

        result += (
            f"{i}. {video['title']}\n"
            f"   Channel: {video['channel']}\n"
            f"   Views: {video['views']}\n"
            f"   Likes: {video['likes']}\n"
            f"   Comments: {video['comments']}\n"
            f"   Published: {video['published']}\n"
            f"   Link: {video['link']}\n\n"
        )

    return result