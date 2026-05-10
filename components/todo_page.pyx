from .layout import layout
from .todo_item import todo_item

def todo_page(todos: list[dict], stats: dict, flash: str = "", flash_type: str = "info") -> str:
    total = stats["total"]
    completed = stats["completed"]
    remaining = stats["remaining"]

    empty_state = ""
    if total == 0:
        empty_state = (
            <div class="text-center py-16">
                <div class="text-6xl mb-4">📝</div>
                <h3 class="text-xl font-semibold text-base-content/70">No todos yet</h3>
                <p class="text-base-content/50 mt-2">Add your first todo above!</p>
            </div>
        )

    content = (
        <div>
            <div class="card bg-base-100 shadow-xl mb-8">
                <div class="card-body">
                    <h2 class="card-title text-2xl mb-4">Add a Todo</h2>
                    <form action="/todos" method="post" class="flex gap-2">
                        <input type="text" name="text" placeholder="What needs to be done?" class="input input-bordered flex-grow" required autofocus />
                        <button type="submit" class="btn btn-primary">Add</button>
                    </form>
                </div>
            </div>

            if total > 0:
                <div class="flex items-center justify-between mb-4 px-2">
                    <div class="text-sm text-base-content/70">
                        <span class="font-semibold">{remaining}</span> remaining
                        <span class="mx-2">·</span>
                        <span class="font-semibold">{completed}</span> completed
                    </div>
                    if completed > 0:
                        <form action="/todos/clear-completed" method="post">
                            <button type="submit" class="btn btn-ghost btn-sm text-error">
                                Clear completed
                            </button>
                        </form>
                </div>

                <div class="space-y-2">
                    for todo in todos:
                        todo_item(todo=todo)
                </div>
            else:
                {empty_state}
        </div>
    )

    return layout(title="Pyx Todo", children=content, flash=flash, flash_type=flash_type)
