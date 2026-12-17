def get_task_status(completed):
    if completed:
        return "Completed"

    return "Pending"

def get_priority_label(priority):
    if type(priority) is not int:
        return "Unknown"

    labels = {
        1: "High",
        2: "Medium",
        3: "Low"
    }

    return labels.get(priority, "Unknown")

if __name__ == "__main__":
    print(get_task_status(True))
    print(get_task_status(False))
