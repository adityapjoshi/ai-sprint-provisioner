import os
from dataclasses import dataclass
from dotenv import load_dotenv

@dataclass(frozen=True)
class JiraConfig:
    site: str
    project_key: str
    email: str
    api_token: str

def load_config() -> JiraConfig:
    load_dotenv()
    vals = {k: os.getenv(k, "").strip() for k in (
        "JIRA_SITE","JIRA_PROJECT_KEY","JIRA_EMAIL","JIRA_API_TOKEN"
    )}
    missing = [k for k,v in vals.items() if not v]
    if missing:
        raise RuntimeError("Missing .env value(s): " + ", ".join(missing))
    return JiraConfig(vals["JIRA_SITE"].rstrip("/"), vals["JIRA_PROJECT_KEY"].upper(),
                      vals["JIRA_EMAIL"], vals["JIRA_API_TOKEN"])
