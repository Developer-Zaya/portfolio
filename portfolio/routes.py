from fasthtml.common import *
from portfolio.views import HomeView, WorkHistoryView

def setup_routes(app):
    @app.get("/")
    def home():
        return HomeView()

    @app.get("/work-history")
    def work_history():
        return WorkHistoryView()
