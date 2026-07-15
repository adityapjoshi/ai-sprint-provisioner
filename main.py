import argparse,sys
from src.config import load_config
from src.jira_client import JiraClient
from src.provisioner import load_sprint,preview,create,validate

def main():
    p=argparse.ArgumentParser(description="AI Sprint Provisioner")
    sub=p.add_subparsers(dest="cmd",required=True)
    sub.add_parser("validate")
    q=sub.add_parser("preview"); q.add_argument("file")
    c=sub.add_parser("create"); c.add_argument("file"); c.add_argument("--force",action="store_true")
    a=p.parse_args()
    try:
        client=JiraClient(load_config())
        if a.cmd=="validate": validate(client)
        elif a.cmd=="preview": preview(load_sprint(a.file))
        else: create(client,load_sprint(a.file),a.force)
        return 0
    except Exception as e:
        print("\nERROR:",e)
        return 1

if __name__=="__main__":
    sys.exit(main())
