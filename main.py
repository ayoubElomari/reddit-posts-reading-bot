from utils.scraper import get_post
from utils.output import output_media
import requests, random, os

# Getting posts from AskReddit subreddit
headers = { 'user-agent':'py-reddit-scraping:0:1.0 (by u/ur_name)' }
posts = requests.get('https://www.reddit.com/r/askReddit/top.json?t=day&limit=30', headers=headers).json()['data']['children']


# Filtering out nsfw posts
nsfw = True
while nsfw:
    rand_post = random.choice(posts)["data"]
    nsfw = rand_post['over_18']
        
# Creating Media
post = get_post(rand_post)
output_media(post, export_folder="testing")

# Removing temporary files
os.remove(post["screenshot"])
os.remove(post["audio"])
os.remove(post["comment"]["screenshot"])
os.remove(post["comment"]["audio"])

print("Done!")