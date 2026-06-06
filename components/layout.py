from fasthtml.common import *

def Navbar():
    return Nav(
        Ul(
            Li(Strong("Arun Jaya"))
        ),
        Ul(
            Li(A("Home", href="/")),
            Li(A("Work History", href="/work-history")),
            Li(A("Construction App", href="/apps/construction"))
        )
    )

def PageLayout(*content):
    return Div(
        Navbar(),
        Main(*content, cls="container"),
        Footer(
            P("Built with Python & FastHTML", style="text-align: center; margin-top: 2rem; color: gray;")
        )
    )
