from fasthtml.common import *
from components.layout import PageLayout
from components.ui import Card

def ConstructionHomeView():
    return PageLayout(
        H1("Construction Management App"),
        Card(
            H3("Coming Soon"),
            P("This is a placeholder for a future construction management side project.")
        )
    )
