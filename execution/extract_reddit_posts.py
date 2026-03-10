import urllib.request
import json
import os
import time

def fetch_reddit_posts(subreddit, limit=100):
    url = f"https://www.reddit.com/r/{subreddit}/new.json?limit={limit}"
    
    # Reddit requires a custom User-Agent to avoid 429 Too Many Requests
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36 Antigravity-Agent/1.0'
    }
    
    req = urllib.request.Request(url, headers=headers)
    
    try:
        with urllib.request.urlopen(req) as response:
            data = json.loads(response.read().decode('utf-8'))
            return data.get('data', {}).get('children', [])
    except urllib.error.HTTPError as e:
        print(f"HTTP Error {e.code} while fetching r/{subreddit}: {e.reason}")
        return []
    except Exception as e:
        print(f"Error fetching r/{subreddit}: {e}")
        return []

def process_and_sort_posts(posts, top_n=5):
    processed_posts = []
    
    for post in posts:
        post_data = post.get('data', {})
        score = post_data.get('score', 0)
        num_comments = post_data.get('num_comments', 0)
        
        # Define engagement score as score + num_comments
        engagement_score = score + num_comments
        
        processed_posts.append({
            'title': post_data.get('title', ''),
            'url': f"https://www.reddit.com{post_data.get('permalink', '')}",
            'score': score,
            'num_comments': num_comments,
            'author': post_data.get('author', ''),
            'created_utc': post_data.get('created_utc', 0),
            'engagement_score': engagement_score
        })
    
    # Sort by engagement score descending
    processed_posts.sort(key=lambda x: x['engagement_score'], reverse=True)
    
    return processed_posts[:top_n]

def main():
    subreddits = ['n8n', 'automation']
    top_n = 5
    fetch_limit = 100
    results = {}
    
    print(f"Starting Reddit extraction task...")
    
    for subreddit in subreddits:
        print(f"Fetching {fetch_limit} recent posts from r/{subreddit}...")
        posts = fetch_reddit_posts(subreddit, limit=fetch_limit)
        
        if not posts:
            print(f"Failed to fetch posts for r/{subreddit} or no posts found.")
            results[subreddit] = []
            continue
            
        print(f"Successfully fetched {len(posts)} posts. Calculating engagement and sorting...")
        top_posts = process_and_sort_posts(posts, top_n=top_n)
        results[subreddit] = top_posts
        
        # Be nice to Reddit API
        time.sleep(2)
        
    # Ensure .tmp directory exists
    tmp_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), '.tmp')
    os.makedirs(tmp_dir, exist_ok=True)
    
    output_file = os.path.join(tmp_dir, 'reddit_top_posts.json')
    
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(results, f, indent=4, ensure_ascii=False)
        
    print(f"Extraction complete. Results saved to {output_file}")
    
    # Optional: Print summary to standard output
    for subreddit, posts in results.items():
        print(f"\n--- Top {top_n} posts in r/{subreddit} ---")
        for i, post in enumerate(posts, 1):
            print(f"{i}. [{post['engagement_score']} engagement] {post['title'][:60]}...")

if __name__ == '__main__':
    main()
