def create_task_list(project_name: str):

    tasks = [
        {
            "Task": "Requirement Analysis",
            "Priority": "High"
        },
        {
            "Task": "Database Design",
            "Priority": "High"
        },
        {
            "Task": "Frontend",
            "Priority": "Medium"
        },
        {
            "Task": "Backend",
            "Priority": "High"
        },
        {
            "Task": "Testing",
            "Priority": "Medium"
        },
        {
            "Task": "Deployment",
            "Priority": "Low"
        }
    ]

    return {
        "Project": project_name,
        "Tasks": tasks
    }