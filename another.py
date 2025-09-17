import requests
import datetime
from collections import Counter
import random
from colorama import init, Fore, Style

init(autoreset=True)

def random_color():
    colors = [Fore.GREEN, Fore.LIGHTGREEN_EX, Fore.CYAN, Fore.LIGHTCYAN_EX, Fore.LIGHTYELLOW_EX]
    return random.choice(colors)

print(Fore.CYAN + Style.BRIGHT + "=== GitHub User Info Finder ===")
print(Fore.CYAN + "=" * 60)

while True:
    username = input(Fore.YELLOW + "\nEnter GitHub username (or 'exit' to quit): " + Fore.RESET)
    if username.lower() == "exit":
        print(Fore.MAGENTA + "Goodbye! Thanks for using GitHub Info Finder.")
        break

    url = f"https://api.github.com/users/{username}"
    response = requests.get(url)

    if response.status_code == 200:
        user = response.json()

        print(Fore.LIGHTGREEN_EX + "\n[ PROFILE DATA ]")
        print(Fore.LIGHTWHITE_EX + "-" * 60)
        print(f"Name: {random_color()}{user['name'] or 'N/A'}")
        print(f"Username: {random_color()}{user['login']}")
        print(f"Location: {random_color()}{user['location'] or 'Unknown'}")
        print(f"Company: {random_color()}{user['company'] or 'N/A'}")
        print(f"Bio: {random_color()}{user['bio'] or 'No bio available'}")
        print(f"Blog/Website: {random_color()}{user['blog'] or 'No website'}")
        print(f"Profile URL: {random_color()}{user['html_url']}")
        print(f"Account Created: {random_color()}{datetime.datetime.strptime(user['created_at'], '%Y-%m-%dT%H:%M:%SZ').strftime('%d %B %Y')}")
        print(f"Last Updated: {random_color()}{datetime.datetime.strptime(user['updated_at'], '%Y-%m-%dT%H:%M:%SZ').strftime('%d %B %Y')}")
        print(f"Public Repositories: {random_color()}{user['public_repos']}")
        print(f"Public Gists: {random_color()}{user['public_gists']}")
        print(f"Followers: {random_color()}{user['followers']}")
        print(f"Following: {random_color()}{user['following']}")
        print(Fore.LIGHTWHITE_EX + "-" * 60)

        repos_url = f"https://api.github.com/users/{username}/repos?per_page=100"
        repos_response = requests.get(repos_url)

        if repos_response.status_code == 200:
            repos = repos_response.json()
            if repos:
                repos_sorted = sorted(repos, key=lambda r: r['stargazers_count'], reverse=True)
                print(Fore.LIGHTGREEN_EX + "\n[ TOP 5 REPOSITORIES ]")
                print(Fore.LIGHTWHITE_EX + "-" * 60)
                for repo in repos_sorted[:5]:
                    print(f"{random_color()}{repo['name']} | Stars: {random_color()}{repo['stargazers_count']} | Forks: {random_color()}{repo['forks_count']} | Language: {random_color()}{repo['language'] or 'N/A'}")
                    print(f"URL: {random_color()}{repo['html_url']}")
                print(Fore.LIGHTWHITE_EX + "-" * 60)

                total_stars = sum(r['stargazers_count'] for r in repos)
                total_forks = sum(r['forks_count'] for r in repos)
                languages = [r['language'] for r in repos if r['language']]
                most_common_lang = Counter(languages).most_common(1)
                top_language = most_common_lang[0][0] if most_common_lang else "Unknown"

                print(Fore.LIGHTGREEN_EX + "\n[ REPOSITORY STATISTICS ]")
                print(Fore.LIGHTWHITE_EX + "-" * 60)
                print(f"Total Stars: {random_color()}{total_stars}")
                print(f"Total Forks: {random_color()}{total_forks}")
                print(f"Most Used Language: {random_color()}{top_language}")
                print(f"Languages Breakdown: {random_color()}{dict(Counter(languages))}")
                print(Fore.LIGHTWHITE_EX + "-" * 60)
            else:
                print(Fore.RED + "This user has no public repositories.")

        followers_url = f"https://api.github.com/users/{username}/followers?per_page=5"
        followers_response = requests.get(followers_url)
        if followers_response.status_code == 200:
            followers = followers_response.json()
            if followers:
                print(Fore.LIGHTGREEN_EX + "\n[ FOLLOWERS (first 5) ]")
                for f in followers:
                    print(f"{random_color()}{f['login']} ({f['html_url']})")
            else:
                print(Fore.RED + "This user has no followers.")

        following_url = f"https://api.github.com/users/{username}/following?per_page=5"
        following_response = requests.get(following_url)
        if following_response.status_code == 200:
            following = following_response.json()
            if following:
                print(Fore.LIGHTGREEN_EX + "\n[ FOLLOWING (first 5) ]")
                for f in following:
                    print(f"{random_color()}{f['login']} ({f['html_url']})")
            else:
                print(Fore.RED + "This user is not following anyone.")

    elif response.status_code == 404:
        print(Fore.RED + "User not found! Please check the username.")
    else:
        print(Fore.RED + f"Error: {response.status_code} - Could not fetch data.")
