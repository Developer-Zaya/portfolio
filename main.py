from fasthtml.common import *
from portfolio import routes as portfolio_routes
from side_projects.construction import routes as construction_routes

# FastHTML natively includes Pico.css when using fast_app
app, rt = fast_app(pico=True)

# Mount routes
portfolio_routes.setup_routes(app)
construction_routes.setup_routes(app)

if __name__ == '__main__':
    serve()
