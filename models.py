from datetime import datetime

class Todo:
    _id_counter = 0
    _todos = []

    def __init__(self, text: str):
        Todo._id_counter += 1
        self.id = Todo._id_counter
        self.text = text
        self.completed = False
        self.created_at = datetime.now()
        Todo._todos.append(self)

    @classmethod
    def all(cls) -> list:
        return sorted(cls._todos, key=lambda t: t.created_at, reverse=True)

    @classmethod
    def get(cls, todo_id: int):
        for todo in cls._todos:
            if todo.id == todo_id:
                return todo
        return None

    @classmethod
    def delete(cls, todo_id: int) -> bool:
        todo = cls.get(todo_id)
        if todo:
            cls._todos.remove(todo)
            return True
        return False

    @classmethod
    def toggle(cls, todo_id: int) -> bool:
        todo = cls.get(todo_id)
        if todo:
            todo.completed = not todo.completed
            return True
        return False

    @classmethod
    def update(cls, todo_id: int, text: str) -> bool:
        todo = cls.get(todo_id)
        if todo:
            todo.text = text
            return True
        return False

    @classmethod
    def clear_completed(cls) -> int:
        completed = [t for t in cls._todos if t.completed]
        for todo in completed:
            cls._todos.remove(todo)
        return len(completed)

    @classmethod
    def stats(cls) -> dict:
        total = len(cls._todos)
        completed = sum(1 for t in cls._todos if t.completed)
        return {"total": total, "completed": completed, "remaining": total - completed}


# Seed some initial data
Todo("Learn Pyx JSX syntax")
Todo("Build a FastAPI app with DaisyUI")
Todo("Deploy to production")
