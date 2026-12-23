
import json
import os
import urllib.request
import urllib.parse
import json
import os
import urllib.request
import urllib.parse
import urllib.error
# Epic Games notification role
EPIC_ROLE_IDS = ["1584211305144000533"]

API_URL = "https://www.gamerpower.net/api/giveaways?type=game"
WEBHOOK_URL = os.environ["DISCORD_WEBHOOK_URL"]
IDS_FILE = "posted_ids.json"


def get_data(url):
   request = urllib.request.Request(
        url,
        headers={"User-Agent": "FreeStuffDiscordBot/1.0"}
    )

    with urllib.request.urlopen(request, timeout=30) as response:
        return json.loads(response.read().decode())
    
except urllib.error.HTTPError as e:
    print("Discord Error:", e.code)
    print("Details:", e.read().decode())
    raise





def send_embed(game):
    title = game.get("title", "Free Game")
    description = game.get("description", "Free game giveaway!")
try:
    with urllib.request.urlopen(request, timeout=30) as response:
        print("Posted:", title)

except urllib.error.HTTPError as e:
    print("Discord Error:", e.code)
    print("Details:", e.read().decode())
    raise
    embed = {
        "title": title[:256],
        "url": game.get("open_giveaway_url"),
        "description": description[:1800],
        "color": 0xE84A65,
        "thumbnail": {
            "url": game.get("thumbnail", "")
        },
        "image": {
            "url": game.get("image", "")
        },
        "fields": [
            {
                "name": "PRICE",
                "value": game.get("worth") or "Free",
                "inline": True
            },
            {
                "name": "PLATFORM",
                "value": game.get("platforms", "PC"),
                "inline": True
            },
            {
                "name": "OFFER ENDS",
                "value": game.get("end_date") or "Limited offer",
                "inline": True
            }
        ],
        "footer": {
            "text": "FreeStuff • Game deals powered by GamerPower"
        }
    }

    payload = {
        "username": "FreeStuff",
        "embeds": [embed],
        "allowed_mentions": {"parse": []}
    }

    data = json.dumps(payload).encode("utf-8")
    request = urllib.request.Request(
        WEBHOOK_URL,
        data=data,
        headers={"Content-Type": "application/json"},
        method="POST"
    )

    try:
    with urllib.request.urlopen(request, timeout=30) as response:
        print("Posted:", title)

except urllib.error.HTTPError as e:
    print("Discord Error:", e.code)
    print("Details:", e.read().decode())
    raise

def main():
    try:
        with open(IDS_FILE, "r") as file:
            posted = set(json.load(file))
    except (FileNotFoundError, json.JSONDecodeError):
        posted = set()

    games =
def get_data(url):
    request = urllib.request.Request(
        url,
        headers={"User-Agent": "FreeStuffDiscordBot/1.0"
    )

    with urllib.request.urlopen(request, timeout=30) as response:
        return json.loads(response.read().decode())


    new_games = [
        game for game in games
        if str(game.get("id")) not in posted
    ]

    # Limit the first run to avoid flooding the channel.
    for game in new_games[:3]:
        send_embed(game)
        posted.add(str(game.get("id")))
        


    with open(IDS_FILE, "w") as file:
        json.dump(sorted(posted), file, indent=2)
if __name__ == "__main__":
    main()

