def text(value):
    return {"type":"text","text":value}

def paragraph(value):
    return {"type":"paragraph","content":[text(value)]}

def heading(value, level=2):
    return {"type":"heading","attrs":{"level":level},"content":[text(value)]}

def bullets(items):
    return {"type":"bulletList","content":[
        {"type":"listItem","content":[paragraph(item)]} for item in items
    ]}

def tasks(items, prefix):
    return {"type":"taskList","attrs":{"localId":prefix+"-tasks"},"content":[
        {"type":"taskItem","attrs":{"localId":f"{prefix}-{i}","state":"TODO"},"content":[text(item)]}
        for i,item in enumerate(items,1)
    ]}

def story_doc(story, prefix):
    content = [
        heading("Business Value"), paragraph(story["business_value"]),
        heading("Learning Objective"), paragraph(story["learning_objective"]),
        heading("Tasks"), tasks(story["tasks"], prefix),
        heading("Acceptance Criteria"), bullets(story["acceptance_criteria"]),
        heading("Definition of Done"), bullets(story["definition_of_done"]),
        heading("Evidence Required"), bullets(story["evidence"]),
        heading("Reflection"), bullets(story["reflection"]),
    ]
    return {"version":1,"type":"doc","content":content}

def epic_doc(epic):
    content = [
        heading("Sprint Goal"), paragraph(epic["sprint_goal"]),
        heading("Business Objective"), paragraph(epic["business_objective"]),
        heading("Deliverables"), bullets(epic["deliverables"]),
        heading("Sprint Definition of Done"), bullets(epic["definition_of_done"]),
    ]
    return {"version":1,"type":"doc","content":content}
