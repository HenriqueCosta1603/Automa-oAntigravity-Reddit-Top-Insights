# Directive: Extract Top Reddit Posts

## Goal
Fetch the most recent 100 posts from specified subreddits (`r/n8n`, `r/automation`) and extract the top 5 posts from each based on engagement and relevance.

## Inputs
- Subreddits: `n8n`, `automation`
- Number of recent posts to fetch: 100
- Number of top posts to extract: 5
- Engagement metric: `score` + `num_comments`

## Expected Outputs
- A JSON file in `.tmp/` containing the top 5 posts for each subreddit.
- The output should include: `title`, `url`, `score`, `num_comments`, `author`, `created_utc`, and `engagement_score`.

## Instructions / Edge Cases
1. Use Reddit's public JSON API (`https://www.reddit.com/r/{subreddit}/new.json?limit=100`).
2. Include a descriptive custom `User-Agent` header to avoid being rate-limited or blocked by Reddit (e.g., `Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 ...`).
3. Calculate the engagement rate as the sum of `score` and `num_comments`.
4. Sort the fetched 100 posts descending by the engagement score.
5. Take the top 5 from the sorted list.
6. Handle potential HTTP errors (e.g., 429 Too Many Requests) gracefully by logging the error.
7. Save the final curated list of posts to `.tmp/reddit_top_posts.json`.
