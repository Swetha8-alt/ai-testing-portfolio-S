
import os
import requests

from dotenv import load_dotenv
from requests.auth import HTTPBasicAuth

load_dotenv()

ORG = os.getenv("AZURE_DEVOPS_ORG")
PROJECT = os.getenv("AZURE_DEVOPS_PROJECT")
PAT = os.getenv("AZURE_DEVOPS_PAT")


def fetch_user_story(work_item_id):

    if not all([ORG, PROJECT, PAT]):
        raise RuntimeError(
            "Azure DevOps configuration is missing"
        )

    url = (
        f"https://dev.azure.com/{ORG}/"
        f"{PROJECT}/_apis/wit/workitems/"
        f"{work_item_id}"
    )

    params = {
        "$expand": "all",
        "api-version": "7.1"
    }

    response = requests.get(
        url,
        params=params,
        auth=HTTPBasicAuth("", PAT),
        timeout=30
    )

    response.raise_for_status()

    data = response.json()

    fields = data.get("fields", {})

    return {
        "story_id": data["id"],
        "title": fields.get(
            "System.Title", ""
        ),
        "description": fields.get(
            "System.Description", ""
        ),
        "acceptance_criteria": fields.get(
            "Microsoft.VSTS.Common.AcceptanceCriteria",
            ""
        ),
        "work_item_type": fields.get(
            "System.WorkItemType", ""
        ),
        "state": fields.get(
            "System.State", ""
        )
    }
