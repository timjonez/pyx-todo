def todo_item(todo: dict) -> str:
    id = todo["id"]
    text = todo["text"]
    completed = todo["completed"]

    text_class = "line-through text-base-content/50" if completed else ""
    row_class = "bg-base-100" if not completed else "bg-base-200"
    toggle_url = f"/todos/{id}/toggle"
    edit_url = f"/todos/{id}/edit"
    delete_url = f"/todos/{id}/delete"
    row_class_val = f"flex items-center gap-4 p-4 rounded-lg shadow-sm border border-base-300 {row_class}"
    text_class_val = f"flex-grow text-lg {text_class}"

    return (
        <div class={row_class_val}>
            <form action={toggle_url} method="post" class="flex-shrink-0">
                <input type="checkbox" class="checkbox checkbox-primary checkbox-lg" onchange="this.form.submit()" />
            </form>

            <span class={text_class_val}>
                {text}
            </span>

            <div class="flex gap-2 flex-shrink-0">
                <a href={edit_url} class="btn btn-ghost btn-sm">
                    Edit
                </a>
                <form action={delete_url} method="post" class="inline">
                    <button type="submit" class="btn btn-ghost btn-sm text-error" onclick="return confirm('Delete this todo?')">
                        Delete
                    </button>
                </form>
            </div>
        </div>
    )
