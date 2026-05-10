from .layout import layout

def edit_page(todo: dict, error: str = "") -> str:
    id = todo["id"]
    text = todo["text"]
    edit_url = f"/todos/{id}/edit"

    error_alert = ""
    if error:
        error_alert = (
            <div role="alert" class="alert alert-error mb-4">
                <span>{error}</span>
            </div>
        )

    content = (
        <div class="card bg-base-100 shadow-xl max-w-xl mx-auto">
            <div class="card-body">
                <h2 class="card-title text-2xl">Edit Todo</h2>
                {error_alert}
                <form action={edit_url} method="post" class="space-y-4">
                    <div class="form-control">
                        <label class="label">
                            <span class="label-text">Todo text</span>
                        </label>
                        <input type="text" name="text" value={text} class="input input-bordered w-full" required />
                    </div>
                    <div class="card-actions justify-end gap-2 mt-4">
                        <a href="/" class="btn btn-ghost">Cancel</a>
                        <button type="submit" class="btn btn-primary">Save Changes</button>
                    </div>
                </form>
            </div>
        </div>
    )

    return layout(title="Edit Todo - Pyx Todo", children=content)
