"""Shared helper: run one tool on Apify and return its rows."""
import os
import sys

from apify_client import ApifyClient


def run(actor: str, run_input: dict) -> list[dict]:
    token = os.environ.get("APIFY_TOKEN")
    if not token:
        sys.exit("Set APIFY_TOKEN first: https://console.apify.com/settings/integrations")
    client = ApifyClient(token)
    try:
        # logger=None keeps the run's own log out of your terminal (apify-client 2 and later).
        result = client.actor(f"somethingelseenirely/{actor}").call(run_input=run_input, logger=None)
    except TypeError:
        result = client.actor(f"somethingelseenirely/{actor}").call(run_input=run_input)
    if result is None:
        sys.exit("The run did not start.")
    status = result.get("status") if isinstance(result, dict) else getattr(result, "status", None)
    dataset_id = result.get("defaultDatasetId") if isinstance(result, dict) else getattr(result, "default_dataset_id", None)
    print(f"{actor}: run {status}")
    return list(client.dataset(dataset_id).iterate_items())
