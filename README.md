# reddit_agent

A read-only Python CLI tool that searches Reddit for posts matching a topic and summarizes results (titles, scores, top comments) to the terminal. Uses PRAW in script mode for personal research purposes. Does not post, vote, message, or modify any content.

## Setup

1. Create a Reddit app at https://www.reddit.com/prefs/apps (type: **script**)
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Copy `.env.example` to `.env` and fill in your credentials:
   ```bash
   cp .env.example .env
   ```

## Usage

```bash
# Search all of Reddit
python reddit_agent.py --topic "AI Agents" --limit 10

# Search a specific subreddit
python reddit_agent.py --topic "async patterns" --subreddit Python --limit 5
```

### Options

| Flag | Required | Default | Description |
|------|----------|---------|-------------|
| `--topic` | Yes | — | Search query |
| `--subreddit` | No | all | Subreddit to search |
| `--limit` | No | 10 | Max posts to return |

## Output

Prints a summary to stdout for each matching post:
- Subreddit, title, and permalink
- Score and comment count
- Top comment preview (author, score, first 120 chars)
