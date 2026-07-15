import json
from pathlib import Path
from .adf import epic_doc, story_doc

def load_sprint(path):
    data=json.loads(Path(path).read_text(encoding="utf-8"))
    if len(data.get("stories",[])) != 10:
        raise RuntimeError("Sprint must contain exactly 10 stories.")
    for i,s in enumerate(data["stories"],1):
        if len(s.get("tasks",[])) != 5:
            raise RuntimeError(f"Story {i} must contain exactly 5 tasks.")
    return data

def choose_type(types, names):
    for name in names:
        for t in types:
            if t.get("name","").lower()==name and not t.get("subtask",False):
                return t
    raise RuntimeError("Required issue type not found.")

def points_field(client, project_id, issue_type_id):
    for f in client.issue_fields(project_id, issue_type_id):
        if f.get("name","").lower() in {"story points","story point estimate"}:
            return f.get("fieldId")
    return None

def validate(client):
    user=client.current_user()
    project=client.project()
    types=client.issue_types(project["id"])
    print(f"Connected as: {user.get('displayName')}")
    print(f"Project: {project.get('name')} ({project.get('key')})")
    print("Issue types:", ", ".join(t["name"] for t in types))
    return project,types

def preview(data):
    print("\n"+data["sprint_id"])
    print("="*len(data["sprint_id"]))
    for i,s in enumerate(data["stories"],1):
        print(f"{i:02d}. {s['summary']} ({s['story_points']} points)")
        for task in s["tasks"]:
            print("   -",task)

def create(client,data,force=False):
    project,types=validate(client)
    existing=client.search_label(data["unique_label"])
    if existing and not force:
        raise RuntimeError(f"Duplicate protection: {len(existing)} item(s) already use {data['unique_label']}")
    epic_type=choose_type(types,("epic",))
    story_type=choose_type(types,("story","task"))
    sp_field=points_field(client,project["id"],story_type["id"])
    epic=client.create_issue({
        "project":{"id":project["id"]},
        "issuetype":{"id":epic_type["id"]},
        "summary":data["epic"]["summary"],
        "description":epic_doc(data["epic"]),
        "labels":[data["unique_label"],"ai-engineering-bootcamp"]
    })
    epic_key=epic["key"]
    print("Created Epic:",epic_key)
    made=[]
    for i,s in enumerate(data["stories"],1):
        fields={
            "project":{"id":project["id"]},
            "issuetype":{"id":story_type["id"]},
            "summary":s["summary"],
            "description":story_doc(s,f"story-{i}"),
            "labels":list(dict.fromkeys([data["unique_label"],*s["labels"]])),
            "priority":{"name":s["priority"]},
            "parent":{"key":epic_key},
        }
        if sp_field:
            fields[sp_field]=s["story_points"]
        issue=client.create_issue(fields)
        made.append(issue["key"])
        print(f"Created Story {i:02d}: {issue['key']} - {s['summary']}")
    print("\nSPRINT CREATED SUCCESSFULLY")
    print("Epic:",client.config.site+"/browse/"+epic_key)
    print("Stories created:",len(made))
