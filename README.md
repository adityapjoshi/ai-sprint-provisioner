# AI Sprint Provisioner

Configuration-driven Python CLI for creating Jira Cloud sprint backlogs.

## Commands

```powershell
python main.py validate
python main.py preview data/sprint01.json
python main.py create data/sprint01.json
```

The create command has duplicate protection. Use `--force` only when duplicates are intentional.
