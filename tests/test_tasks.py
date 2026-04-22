from task_manager import add_task

def test_add_task():
    tasks = []
    tasks = add_task(tasks, "Test Task")
    assert len(tasks) == 1
    assert tasks[0]["title"] == "Test Task"
    assert tasks[0]["done"] == False