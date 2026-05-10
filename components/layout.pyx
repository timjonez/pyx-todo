from pyx.runtime import safe

def layout(title: str, children: str = "", flash: str = "", flash_type: str = "info") -> str:
    alert_html = ""
    if flash:
        alert_class = f"alert alert-{flash_type} mb-6"
        alert_html = (
            f'<div role="alert" class="{alert_class}">'
            f'<span>{flash}</span>'
            f'</div>'
        )

    return (
        <!DOCTYPE html>
        <html lang="en" data-theme="light">
            <head>
                <meta charset="UTF-8" />
                <meta name="viewport" content="width=device-width, initial-scale=1.0" />
                <title>{title}</title>
                <link href="https://cdn.jsdelivr.net/npm/daisyui@4.12.14/dist/full.min.css" rel="stylesheet" type="text/css" />
                <script src="https://cdn.tailwindcss.com"></script>
            </head>
            <body class="min-h-screen bg-base-200">
                <div class="navbar bg-primary text-primary-content shadow-lg">
                    <div class="navbar-start">
                        <a href="/" class="btn btn-ghost text-xl">Pyx Todo</a>
                    </div>
                    <div class="navbar-end">
                        <a href="https://github.com/timjonez/pyx" target="_blank" class="btn btn-ghost btn-sm">Pyx on GitHub</a>
                    </div>
                </div>

                <div class="container mx-auto px-4 py-8 max-w-3xl">
                    {safe(alert_html)}
                    {safe(children)}
                </div>
            </body>
        </html>
    )
