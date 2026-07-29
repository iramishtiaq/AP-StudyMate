import streamlit.components.v1 as components


def render_mermaid(mermaid_code: str):
    html = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <meta charset="utf-8">

        <script type="module">
            import mermaid from "https://cdn.jsdelivr.net/npm/mermaid@10/dist/mermaid.esm.min.mjs";

            mermaid.initialize({{
                startOnLoad: false,
                theme: "default",
                securityLevel: "loose"
            }});

            window.addEventListener("load", async () => {{
                await mermaid.run();
            }});
        </script>

        <style>
            body {{
                margin: 0;
                padding: 20px;
                background: white;
                font-family: Arial, sans-serif;
            }}

            .mermaid {{
                display: flex;
                justify-content: center;
            }}
        </style>

    </head>

    <body>

        <div class="mermaid">
{mermaid_code}
        </div>

    </body>
    </html>
    """

    components.html(html, height=700, scrolling=True)