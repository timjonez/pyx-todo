# Pyx Todo

A fully server-rendered todo app built with [FastAPI](https://fastapi.tiangolo.com/) and **[Pyx](https://github.com/timjonez/pyx)** — a JSX-like syntax for Python that transpiles to plain HTML string generation.

No template engines. No client-side JavaScript frameworks. Just Python functions that return HTML, written in a syntax that looks familiar to anyone who has used React, Vue, or HTMX.

---

## What is Pyx?

[Pyx](https://github.com/timjonez/pyx) brings JSX-like syntax to Python. You write `.pyx` files with HTML-like tags inside Python `return (...)` blocks, then transpile them to standard `.py` files that generate HTML strings using a simple `_buf` list + `join()` pattern.

```python
# components/hello.pyx
def greeting(name: str) -> str:
    return (
        <div class="greeting">
            <h1>Hello, {name}!</h1>
        </div>
    )
```

Transpile it:

```bash
python -m pyx.cli hello.pyx
# Generates hello.py
```

The generated Python is plain, readable, and dependency-free at runtime — just string concatenation.

---

## Why This Project Exists

This app demonstrates **server-rendered HTML with component-based architecture in Python** — without reaching for Jinja2, Django templates, or a full-stack JavaScript framework.

### The Pitch

- **Write components as functions**, just like React — but in Python
- **No context objects or template globals** — pass data as plain function arguments
- **Control flow inside JSX** — `for` loops and `if`/`else` work directly in the markup
- **Zero client-side JS** — everything is rendered on the server and delivered as HTML
- **FastAPI-native** — return `HTMLResponse` directly from component functions

---

## Pyx in Action

### Components Compose Like Functions

The `todo_page` component imports `layout` and `todo_item` and nests them naturally:

```python
# components/todo_page.pyx
from .layout import layout
from .todo_item import todo_item

def todo_page(todos: list[dict], stats: dict, flash: str = "") -> str:
    content = (
        <div>
            <div class="card bg-base-100 shadow-xl mb-8">
                <div class="card-body">
                    <h2 class="card-title text-2xl mb-4">Add a Todo</h2>
                    <form action="/todos" method="post" class="flex gap-2">
                        <input type="text" name="text" placeholder="What needs to be done?"
                               class="input input-bordered flex-grow" required autofocus />
                        <button type="submit" class="btn btn-primary">Add</button>
                    </form>
                </div>
            </div>

            <div class="flex items-center justify-between mb-4 px-2">
                <div class="text-sm text-base-content/70">
                    <span class="font-semibold">{stats["remaining"]}</span> remaining
                    <span class="mx-2">·</span>
                    <span class="font-semibold">{stats["completed"]}</span> completed
                </div>
            </div>

            <div class="space-y-2">
                for todo in todos:
                    todo_item(todo=todo)
            </div>
        </div>
    )

    return layout(title="Pyx Todo", children=content, flash=flash)
```

Notice the `for` loop inside the JSX block — no separate template syntax, just Python.

### Conditionals and Variables

```python
# components/todo_item.pyx
def todo_item(todo: dict) -> str:
    completed = todo["completed"]
    text_class = "line-through text-base-content/50" if completed else ""
    row_class = "bg-base-100" if not completed else "bg-base-200"

    return (
        <div class={f"flex items-center gap-4 p-4 rounded-lg shadow-sm border border-base-300 {row_class}"}>
            <form action={f"/todos/{todo['id']}/toggle"} method="post" class="flex-shrink-0">
                <input type="checkbox" class="checkbox checkbox-primary checkbox-lg"
                       onchange="this.form.submit()" />
            </form>

            <span class={f"flex-grow text-lg {text_class}"}>
                {todo["text"]}
            </span>

            <div class="flex gap-2 flex-shrink-0">
                <a href={f"/todos/{todo['id']}/edit"} class="btn btn-ghost btn-sm">Edit</a>
                <form action={f"/todos/{todo['id']}/delete"} method="post" class="inline">
                    <button type="submit" class="btn btn-ghost btn-sm text-error"
                            onclick="return confirm('Delete this todo?')">Delete</button>
                </form>
            </div>
        </div>
    )
```

### Layout with Slots

The `layout` component acts as a base template with a `children` slot:

```python
# components/layout.pyx
from pyx.runtime import safe

def layout(title: str, children: str = "", flash: str = "") -> str:
    return (
        <!DOCTYPE html>
        <html lang="en" data-theme="light">
            <head>
                <meta charset="UTF-8" />
                <meta name="viewport" content="width=device-width, initial-scale=1.0" />
                <title>{title}</title>
                <link href="https://cdn.jsdelivr.net/npm/daisyui@4.12.14/dist/full.min.css"
                      rel="stylesheet" type="text/css" />
                <script src="https://cdn.tailwindcss.com"></script>
            </head>
            <body class="min-h-screen bg-base-200">
                <div class="navbar bg-primary text-primary-content shadow-lg">
                    <a href="/" class="btn btn-ghost text-xl">Pyx Todo</a>
                </div>
                <div class="container mx-auto px-4 py-8 max-w-3xl">
                    {safe(children)}
                </div>
            </body>
        </html>
    )
```

The `safe()` helper marks strings as trusted HTML so they are not double-escaped.

---

## Architecture

```
pyx-todo/
├── components/          # .pyx source files (JSX-like syntax)
│   ├── layout.pyx       # Base page template
│   ├── todo_page.pyx    # Main todo list page
│   ├── todo_item.pyx    # Individual todo row
│   └── edit_page.pyx    # Edit form page
├── components/          # .py transpiled output (generated by build.py)
│   ├── layout.py
│   ├── todo_page.py
│   ├── todo_item.py
│   └── edit_page.py
├── main.py              # FastAPI routes (imports from transpiled components)
├── models.py            # In-memory Todo model
├── build.py             # Transpiles all .pyx files -> .py
└── pyproject.toml       # uv project config
```

### The Build Step

Pyx is a compile-to-Python language. You write `.pyx`, run the build script, and get `.py`:

```bash
$ uv run python build.py
Transpiled: components/layout.pyx -> components/layout.py
Transpiled: components/todo_page.pyx -> components/todo_page.py
Transpiled: components/todo_item.pyx -> components/todo_item.py
Transpiled: components/edit_page.pyx -> components/edit_page.py
Build complete!
```

The transpiled `.py` files are pure Python with no runtime dependency on Pyx itself — they just build HTML strings.

---

## Getting Started

### Prerequisites

- [uv](https://docs.astral.sh/uv/) (Python package manager)

### Setup

```bash
# Clone the repo
git clone https://github.com/timjonez/pyx-todo.git
cd pyx-todo

# Install dependencies (creates .venv automatically)
uv sync

# Transpile .pyx components to .py
uv run python build.py

# Run the FastAPI dev server
uv run uvicorn main:app --reload
```

Open [http://127.0.0.1:8000](http://127.0.0.1:8000).

### After Editing Components

Whenever you change a `.pyx` file, rebuild:

```bash
uv run python build.py
```

The dev server will auto-reload the generated `.py` files.

---

## Features

- Create, toggle, edit, and delete todos
- Bulk-clear completed items
- Flash messages for user feedback
- Responsive DaisyUI styling (no custom CSS needed)
- Server-rendered — zero client-side JavaScript except for the checkbox `onchange` handler

---

## How the Transpiler Works (Briefly)

Pyx parses `.pyx` files and looks for JSX-like blocks inside `return (...)` or assignment statements. It tokenizes the HTML tags, expressions in `{}`, Python `for`/`if` statements, and function calls, then generates Python code that appends to a `_buf` list and joins it into a string.

```python
# Input (.pyx)
def greeting(name: str) -> str:
    return (
        <div class="greeting">
            <h1>Hello, {name}!</h1>
        </div>
    )

# Output (.py)
def greeting(name: str) -> str:
    _buf = []
    _buf.append("<div")
    _buf.append(' class="greeting"')
    _buf.append(">")
    _buf.append("<h1>")
    _buf.append(str(_escape(name)))
    _buf.append("</h1>")
    _buf.append("</div>")
    return "".join(_buf)
```

Values are automatically HTML-escaped for safety. Use `safe()` to mark trusted strings.

---

## Related

- [Pyx](https://github.com/timjonez/pyx) — JSX-like syntax for Python
- [FastAPI](https://fastapi.tiangolo.com/) — modern Python web framework
- [DaisyUI](https://daisyui.com/) — Tailwind CSS component library

---

## License

MIT
