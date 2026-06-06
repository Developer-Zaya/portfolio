from fasthtml.common import *
from side_projects.construction.views import ConstructionHomeView

def setup_routes(app):
    @app.get("/apps/construction")
    def construction_home():
        return ConstructionHomeView()
