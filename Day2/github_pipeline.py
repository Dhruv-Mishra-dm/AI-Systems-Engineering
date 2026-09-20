import requests
import csv
def fetch_github_user(username):
    url = f"https://api.github.com/users/{username}"
    
    try:
        response = requests.get(url)
        
        if response.status_code == 200:
            data = response.json()
            return{
                "username" : username,
                "repos": data.get("public_repos",0),
                "followers": data.get("followers", 0)
            }
        elif response.status_code == 404:
            print(f"Error: User '{username}' not found on GitHub.")
            return None
        else:
            print(f"Error: GitHub API returned status code {response.status_code}")
    except requests.exceptions.RequestException as e:
        print(f"Network error occured: {e}")
        return None
    
target_user = input("Enter a Github username to scrape: ")
    
user_data = fetch_github_user(target_user)
    
if user_data:
    with open("github_stats.csv", mode="a", newline="") as file:
        fieldnames = ["username", "repos","followers"]
        writer = csv.DictWriter(file, fieldnames=fieldnames)
            
        writer.writerow(user_data)
            
    print(f"Success! Data for {target_user} saved to github_stats.csv")