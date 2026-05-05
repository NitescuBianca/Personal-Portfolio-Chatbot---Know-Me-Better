import httpx
from knowledge import INFO


async def fetch_repos() -> list[dict]:
    """
    Fetches the 5 most recently updated non-fork repositories
    for the configured GitHub username.

    Returns a list of dicts with: name, description, url, language, stars.
    Raises httpx.HTTPStatusError on API failure.
    """
    url = f"https://api.github.com/users/{INFO['github_username']}/repos"

    params = {
        "sort": "updated",
        "direction": "desc",
        "per_page": 5,
    }

    headers = {
        "User-Agent": "PortfolioAgent/1.0",
        "Accept": "application/vnd.github+json",
    }

    async with httpx.AsyncClient(timeout=8.0) as client:
        response = await client.get(url, params=params, headers=headers)
        response.raise_for_status()
        repos = response.json()

    # Filter out forks and format the response
    return [
        {
            "name": repo["name"],
            "description": repo["description"] or "No description provided.",
            "url": repo["html_url"],
            "language": repo["language"] or "N/A",
            "stars": repo["stargazers_count"],
        }
        for repo in repos
        if not repo["fork"]
    ]


def format_repos(repos: list[dict]) -> str:
    """Formats a list of repos into a readable markdown-style string."""
    lines = []
    for repo in repos:
        stars = f" ★{repo['stars']}" if repo["stars"] > 0 else ""
        lines.append(
            f"• **{repo['name']}** ({repo['language']}{stars})\n"
            f"  {repo['description']}\n"
            f"  {repo['url']}"
        )
    return "\n\n".join(lines)
