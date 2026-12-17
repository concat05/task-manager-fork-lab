def get_task_status(completed):
    if completed:
        return "Completed"

    return "Pending"


if __name__ == "__main__":
    print(get_task_status(True))
    print(get_task_status(False))
