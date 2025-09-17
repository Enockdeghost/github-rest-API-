# GitHub User Info Finder

A professional, interactive command-line tool to fetch and display detailed GitHub user profile information, repository statistics, and social connections (followers/following) using the official GitHub REST API.

## Features

- **Colorful Terminal Output**: Uses `colorama` for vibrant, readable output.
- **Comprehensive Profile Data**: Fetches and displays name, username, location, company, bio, website, public repo/gist counts, followers, following, join date, last updated, and profile URL.
- **Top 5 Repositories**: Lists a user's top 5 repositories sorted by stars, with fork count, language, and links.
- **Repository Statistics**: Aggregates total stars, total forks, most used language, and a breakdown of languages used.
- **Social Connections**: Shows the first 5 followers and following users, with direct profile links.
- **Graceful User Experience**: Friendly prompts, error handling for missing users, and elegant program exit.



## Code Overview

- **APIs Used**: 
  - `GET /users/{username}`
  - `GET /users/{username}/repos`
  - `GET /users/{username}/followers`
  - `GET /users/{username}/following`

- **Libraries**: 
  - `requests` for API calls
  - `colorama` for colorful CLI output
  - `datetime` for date formatting
  - `collections.Counter` for language statistics
  - `random` for random color selection

## Customization

- Easily modify the script to show more/fewer repositories, followers, or following users.

## Notes

- **Rate Limits**: Unauthenticated GitHub API requests are limited to 60 per hour. For higher volume, consider authenticating your requests.


