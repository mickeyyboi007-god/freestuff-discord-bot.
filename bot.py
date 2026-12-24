
import json
import os
import urllib.error
import urllib.request

# Epic Games notification role
EPIC_ROLE_IDS = ["1584211305144000533"]

API_URL = "https://www.gamerpower.com/api/giveaways?type=game"
WEBHOOK_URL = os.environ["DISCORD_WEBHOOK_URL"].strip()
IDS_FILE = "posted_ids.json"
USER_AGENT = "DiscordBot (https://github.com, 1.0)"


def get_data(url):
    request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(request, timeout=30) as response:
        return json.loads(response.read().decode("utf-8"))


def send_embed(game):
    title = game.get("title", "Free Game")
    platforms = game.get("platforms") or "PC"
    worth = game.get("worth")
    end_date = game.get("end_date")

    embed = {
        "title": title[:256],
        "url": game.get("open_giveaway_url"),
        "description": (game.get("description") or "Free game giveaway!")[:1800],
        "color": 0xE84A65,
        "fields": [
            {
                "name": "PRICE",
                "value": worth if worth not in (None, "", "N/A") else "Free",
                "inline": True,
            },
            {
                "name": "PLATFORM",
                "value": platforms[:1024],
                "inline": True,
            },
            {
                "name": "OFFER ENDS",
                "value": end_date if end_date not in (None, "", "N/A") else "Limited offer",
                "inline": True,
            },
        ],
        "footer": {"text": "FreeStuff • Game deals powered by GamerPower.com"},
    }

    # Discord rejects empty image URLs, so add them only if present
    for key in ("thumbnail", "image"):
        if game.get(key):
            embed[key] = {"url": game[key]}

    payload = {
        "username": "FreeStuff",
        "embeds": [embed],
        "allowed_mentions": {"parse": []},
    }

    # Ping the role for Epic Games offers
    if "Epic Games" in platforms:
        payload["content"] = " ".join(f"<@&{role}>" for role in EPIC_ROLE_IDS)
        payload["allowed_mentions"]["roles"] = EPIC_ROLE_IDS

    request = urllib.request.Request(
        WEBHOOK_URL,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json", "User-Agent": USER_AGENT},
        method="POST",
    )

    try:
        with urllib.request.urlopen(request, timeout=30):
            print("Posted:", title)
    except urllib.error.HTTPError as e:
        print("Discord Error:", e.code)
        print("Details:", e.read().decode(errors="replace"))
        raise


def save_ids(posted):
    with open(IDS_FILE, "w") as file:
        json.dump(sorted(posted), file, indent=2)


def main():
    try:
        with open(IDS_FILE, "r") as file:
            posted = set(json.load(file))
    except (FileNotFoundError, json.JSONDecodeError):
        posted = set()

    games = get_data(API_URL)
    if not isinstance(games, list):
        print("No giveaways found:", games)
        return

    new_games = [g for g in games if str(g.get("id")) not in posted]

    # Post at most 3 per run to avoid flooding the channel
    for game in new_games[:3]:
        send_embed(game)
        posted.add(str(game.get("id")))
        save_ids(posted)

    # Make sure the file exists even when there is nothing new
    save_ids(posted)


if __name__ == "__main__":
    main()
