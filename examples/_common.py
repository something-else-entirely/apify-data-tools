"""Shared helper: run one tool on Apify and return its rows.

Tools are called by their permanent Apify IDs rather than by name, so a renamed or look-alike account can
never stand in for them, and every run carries a spending cap you can raise.
"""
import os
import sys

from apify_client import ApifyClient

# Permanent Actor IDs; the names are only labels. The Store pages are https://apify.com/somethingelseenirely/<name>.
ACTOR_IDS = {
    "domain-rank-checker": "YXiaLjYA5a8KFh5Lp",
    "on-page-seo-audit": "bxFPsw96N4Eg36btb",
    "domain-email-dns-checker": "noteeEHbPwFu9YHZq",
    "tech-stack-detector": "WF6NhQIXVvTd07bUx",
    "lighthouse-audit": "8dGKHO1rfv6oWoOkz",
    "eu-fuel-prices": "3viCv4e9b6o3XZ72V",
    "eu-tenders": "aimrY93TF4xmXPZYd",
    "eu-contract-awards": "8ApgwszkLZkEc854y",
    "european-universities": "eTPayh9jEwx4doQHf",
    "sports-venues": "jVaseDbSrbQFjgwgK",
    "sports-event-host-calendar": "ks8xGMPnzcgKlfemA",
}
MAX_CHARGE_USD = float(os.environ.get("MAX_CHARGE_USD", "0.25"))


def run(actor: str, run_input: dict) -> list[dict]:
    token = os.environ.get("APIFY_TOKEN")
    if not token:
        sys.exit("Set APIFY_TOKEN first: https://console.apify.com/settings/integrations")
    if actor not in ACTOR_IDS:
        sys.exit(f"Unknown tool {actor!r}; known: {', '.join(ACTOR_IDS)}")
    client = ApifyClient(token)
    tool = client.actor(ACTOR_IDS[actor])
    try:
        # A cap on what the run may charge (raise MAX_CHARGE_USD for bigger inputs), and no run log in your terminal.
        result = tool.call(run_input=run_input, max_total_charge_usd=MAX_CHARGE_USD, logger=None)
    except TypeError:
        result = tool.call(run_input=run_input)  # older apify-client versions
    if result is None:
        sys.exit("The run did not start.")
    status = result.get("status") if isinstance(result, dict) else getattr(result, "status", None)
    dataset_id = result.get("defaultDatasetId") if isinstance(result, dict) else getattr(result, "default_dataset_id", None)
    print(f"{actor}: run {status}")
    return list(client.dataset(dataset_id).iterate_items())
