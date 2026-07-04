from enum import Enum
from discord_webhook import DiscordWebhook
import requests


class HookSvc(str, Enum):
    SLACK   = "Slack"
    DISCORD = "Discord"


def slack(webhook, host):
    payload = {
        "text": f"Credentials guessed for host: {host}"
    }
    response = requests.post(webhook, json=payload)
    response.raise_for_status()  # Raises an error for bad responses


def discord(webhook, host):
    notify = DiscordWebhook(
        url=webhook, content=f"Credentials guessed for host: {host}"
    )
    response = webhook.execute()
