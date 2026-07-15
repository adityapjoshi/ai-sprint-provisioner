import requests
from requests.auth import HTTPBasicAuth

class JiraClient:
    def __init__(self, config):
        self.config = config
        self.auth = HTTPBasicAuth(config.email, config.api_token)

    def request(self, method, path, payload=None):
        url = self.config.site + path
        r = requests.request(method, url, auth=self.auth,
            headers={"Accept":"application/json","Content-Type":"application/json"},
            json=payload, timeout=30)
        if not r.ok:
            try:
                detail = r.json()
            except ValueError:
                detail = r.text
            raise RuntimeError(f"{r.status_code} {r.reason}\n{url}\n{detail}")
        return None if r.status_code == 204 or not r.content else r.json()

    def current_user(self):
        return self.request("GET","/rest/api/3/myself")

    def project(self):
        return self.request("GET",f"/rest/api/3/project/{self.config.project_key}")

    def issue_types(self, project_id):
        return self.request("GET",f"/rest/api/3/issue/createmeta/{project_id}/issuetypes").get("issueTypes",[])

    def issue_fields(self, project_id, issue_type_id):
        return self.request("GET",f"/rest/api/3/issue/createmeta/{project_id}/issuetypes/{issue_type_id}").get("fields",[])

    def search_label(self, label):
        payload={"jql":f'project = "{self.config.project_key}" AND labels = "{label}"',
                 "fields":["summary"],"maxResults":100}
        return self.request("POST","/rest/api/3/search/jql",payload).get("issues",[])

    def create_issue(self, fields):
        return self.request("POST","/rest/api/3/issue",{"fields":fields})
