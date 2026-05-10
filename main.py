from fastapi import FastAPI, Form, Request
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from urllib.parse import quote

from models import Todo

app = FastAPI()
app.mount("/static", StaticFiles(directory="static"), name="static")


def flash_redirect(url: str, message: str, msg_type: str = "success") -> RedirectResponse:
    sep = "&" if "?" in url else "?"
    return RedirectResponse(
        url=f"{url}{sep}flash={quote(message)}&type={quote(msg_type)}",
        status_code=303,
    )


def parse_flash(request: Request) -> tuple[str, str]:
    flash = request.query_params.get("flash", "")
    flash_type = request.query_params.get("type", "info")
    return flash, flash_type


def todo_to_dict(todo) -> dict:
    return {
        "id": todo.id,
        "text": todo.text,
        "completed": todo.completed,
        "created_at": todo.created_at.isoformat(),
    }


@app.get("/", response_class=HTMLResponse)
async def index(request: Request) -> str:
    from components.todo_page import todo_page

    flash, flash_type = parse_flash(request)
    todos = [todo_to_dict(t) for t in Todo.all()]
    return todo_page(todos=todos, stats=Todo.stats(), flash=flash, flash_type=flash_type)


@app.post("/todos")
async def create_todo(text: str = Form(...)) -> RedirectResponse:
    text = text.strip()
    if not text:
        return flash_redirect("/", "Todo text cannot be empty.", "error")
    Todo(text)
    return flash_redirect("/", "Todo added successfully!", "success")


@app.post("/todos/{todo_id}/toggle")
async def toggle_todo(todo_id: int) -> RedirectResponse:
    if Todo.toggle(todo_id):
        return RedirectResponse(url="/", status_code=303)
    return flash_redirect("/", "Todo not found.", "error")


@app.get("/todos/{todo_id}/edit", response_class=HTMLResponse)
async def edit_form(todo_id: int) -> str:
    from components.edit_page import edit_page

    todo = Todo.get(todo_id)
    if not todo:
        return flash_redirect("/", "Todo not found.", "error")
    return edit_page(todo=todo_to_dict(todo))


@app.post("/todos/{todo_id}/edit")
async def update_todo(todo_id: int, text: str = Form(...)) -> RedirectResponse:
    text = text.strip()
    if not text:
        return flash_redirect(f"/todos/{todo_id}/edit", "Todo text cannot be empty.", "error")
    if Todo.update(todo_id, text):
        return flash_redirect("/", "Todo updated!", "success")
    return flash_redirect("/", "Todo not found.", "error")


@app.post("/todos/{todo_id}/delete")
async def delete_todo(todo_id: int) -> RedirectResponse:
    if Todo.delete(todo_id):
        return flash_redirect("/", "Todo deleted.", "success")
    return flash_redirect("/", "Todo not found.", "error")


@app.post("/todos/clear-completed")
async def clear_completed() -> RedirectResponse:
    count = Todo.clear_completed()
    if count > 0:
        return flash_redirect("/", f"Cleared {count} completed todo{'s' if count > 1 else ''}.", "success")
    return RedirectResponse(url="/", status_code=303)
