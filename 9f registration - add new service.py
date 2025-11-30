import dash
from dash import html, dcc
import dash_bootstrap_components as dbc
import webbrowser
import threading
from urllib.parse import parse_qs, urlencode
from dash.exceptions import PreventUpdate

# Initialize
app = dash.Dash(__name__, external_stylesheets=[dbc.themes.BOOTSTRAP])
app.title = "Motion-Line"

# Theme tokens
TEXT_COLOR = "#1d2433"
MUTED_COLOR = "#8996a8"
PLACEHOLDER_COLOR = "#b7c1cf"
LINE_COLOR = "rgba(23, 36, 51, 0.08)"
ACTIVE_COLOR = "#ff9559"
FONT = "Canva Sans"
USER_NAME = "User Name"
USER_ROLE = "Administrator"
CARD_SHADOW = "0 18px 40px rgba(23, 36, 51, 0.08)"

# Sidebar
sidebar = html.Div(
    [
        html.Div(
            [
                html.Img(
                    src=app.get_asset_url("motionlinne-logo.jpg"),
                    alt="Motion-Line",
                ),
                html.Div(
                    [
                        html.Div("Motion-Line", className="ml-brand-name"),
                        html.Div("Physical Therapy", className="ml-brand-tagline"),
                    ],
                ),
            ],
            className="ml-brand",
        ),
        dbc.Nav(
            [
                dbc.NavLink("Dashboard", href="/dashboard", active="exact"),
                dbc.NavLink("Registration", href="/registration", active="exact"),
                dbc.NavLink("Profile", href="/profile", active="exact"),
                dbc.NavLink("Staff", href="/staff", active="exact"),
                dbc.NavLink("Patients", href="/patients?mode=view", active="exact"),
                dbc.NavLink("Scheduling", href="/scheduling", active="exact"),
                dbc.NavLink("Financials", href="/financials?mode=view", active="exact"),
                dbc.NavLink("Support", href="/support?mode=help", active="exact"),
            ],
            vertical=True,
            pills=True,
        ),
    ],
    className="ml-sidebar",
)

# Custom CSS
app.index_string = f"""
<!DOCTYPE html>
<html>
    <head>
        {{%metas%}}
        <title>{{%title%}}</title>
        {{%favicon%}}
        {{%css%}}
        <style>
            a.nav-link {{
                color: {MUTED_COLOR} !important;
                font-family: {FONT};
                font-size: 14px;
                padding: 10px 16px;
                outline: none !important;
                box-shadow: none !important;
                border-radius: 12px;
                letter-spacing: 0.03rem;
                transition: color 0.2s ease, background 0.2s ease;
            }}
            a.nav-link:hover {{
                color: {ACTIVE_COLOR} !important;
                text-decoration: none !important;
                background: rgba(255, 149, 89, 0.12);
            }}
            a.nav-link.active {{
                color: {ACTIVE_COLOR} !important;
                font-weight: 700;
                text-decoration: none !important;
                background: rgba(255, 149, 89, 0.16);
            }}
            a.nav-link:focus,
            a.nav-link:focus-visible,
            a.nav-link:focus-within,
            .nav-pills .nav-link.active:focus,
            .nav-pills .show > .nav-link:focus {{
                outline: none !important;
                box-shadow: none !important;
                background-color: transparent !important;
            }}
            .nav-pills .nav-link.active,
            .nav-pills .show > .nav-link {{
                background-color: transparent !important;
            }}
            .ml-input {{
                width: 100%;
                padding: 14px 16px;
                border-radius: 14px;
                border: 1px solid rgba(30, 43, 60, 0.12);
                background-color: #ffffff;
                color: {TEXT_COLOR};
                font-size: 0.9rem;
                transition: border 0.2s ease, box-shadow 0.2s ease;
                box-sizing: border-box;
            }}
            .ml-input:focus {{
                outline: none;
                border-color: rgba(255, 149, 89, 0.6);
                box-shadow: 0 16px 34px rgba(255, 149, 89, 0.18);
            }}
        </style>
    </head>
    <body>
        {{%app_entry%}}
        <footer>
            {{%config%}}
            {{%scripts%}}
            {{%renderer%}}
        </footer>
    </body>
</html>
"""

# Header
header = html.Div(
    [
        html.Div(
            [
                html.Div(
                    [
                        html.H1(
                            "Add New",
                            style={
                                "font-family": "Open Sauce",
                                "letter-spacing": "-0.05rem",
                                "margin": "0 0 12px",
                                "color": TEXT_COLOR,
                                "font-size": "38px",
                            },
                        ),
                        html.Small(
                            "Registration  >  Add New  >  Service",
                            style={
                                "display": "inline-flex",
                                "align-items": "center",
                                "justify-content": "center",
                                "padding": "8px 18px",
                                "border-radius": "999px",
                                "background": "rgba(127, 195, 138, 0.18)",
                                "color": "#4f9b6c",
                                "font-weight": "600",
                                "letter-spacing": "0.08rem",
                                "text-transform": "uppercase",
                                "font-size": "12px",
                                "margin-top": "18px",
                            },
                        ),
                    ],
                    style={"flex": "1", "minWidth": "260px"},
                ),
                html.Div(
                    [
                        html.Div(
                            style={
                                "width": "42px",
                                "height": "42px",
                                "borderRadius": "50%",
                                "background": "rgba(29, 36, 51, 0.18)",
                                "boxShadow": "0 12px 24px rgba(23, 36, 51, 0.15)",
                            }
                        ),
                        html.Div(
                            [
                                html.Div(
                                    USER_NAME,
                                    style={
                                        "fontWeight": "700",
                                        "fontSize": "0.95rem",
                                        "color": TEXT_COLOR,
                                    },
                                ),
                                html.Div(
                                    USER_ROLE,
                                    style={
                                        "fontSize": "0.78rem",
                                        "color": MUTED_COLOR,
                                    },
                                ),
                            ],
                        ),
                    ],
                    style={
                        "display": "flex",
                        "alignItems": "center",
                        "gap": "12px",
                        "background": "#ffffff",
                        "padding": "10px 16px",
                        "borderRadius": "999px",
                        "boxShadow": "0 16px 30px rgba(23, 36, 51, 0.08)",
                        "minWidth": "200px",
                    },
                ),
            ],
            style={
                "padding": "36px 44px",
                "display": "flex",
                "justifyContent": "space-between",
                "alignItems": "center",
                "gap": "32px",
                "flexWrap": "wrap",
            },
        ),
    ],
    style={
        "margin-left": "260px",
        "padding": "48px 64px 0",
        "font-family": FONT,
        "color": TEXT_COLOR,
    },
    className="ml-hero",
)

# Content
content = html.Div(
    [
        html.Div(
            [
                html.Div(
                    [
                        html.Label(
                            "Service Name",
                            style={
                                "fontWeight": "600",
                                "fontSize": "0.88rem",
                                "color": TEXT_COLOR,
                                "marginBottom": "8px",
                            },
                        ),
                        dcc.Input(
                            type="text",
                            placeholder="Enter service name",
                            className="ml-input",
                            style={"maxWidth": "520px", "width": "100%"},
                        ),
                    ],
                    style={"marginBottom": "24px"},
                ),
                html.Div(
                    [
                        html.Label(
                            "Price",
                            style={
                                "fontWeight": "600",
                                "fontSize": "0.88rem",
                                "color": TEXT_COLOR,
                                "marginBottom": "8px",
                            },
                        ),
                        dcc.Input(
                            type="text",
                            placeholder="Enter price",
                            className="ml-input",
                            style={"maxWidth": "320px", "width": "100%"},
                        ),
                        html.Small(
                            "In pesos. Do not include peso sign.",
                            style={
                                "display": "block",
                                "marginTop": "8px",
                                "color": MUTED_COLOR,
                                "fontSize": "0.78rem",
                            },
                        ),
                    ],
                    style={"marginBottom": "24px"},
                ),
                html.Div(
                    [
                        html.Label(
                            "Description",
                            style={
                                "fontWeight": "600",
                                "fontSize": "0.88rem",
                                "color": TEXT_COLOR,
                                "marginBottom": "8px",
                            },
                        ),
                        dcc.Textarea(
                            placeholder="Summarize the service details",
                            className="ml-input",
                            style={
                                "height": "200px",
                                "resize": "none",
                                "maxWidth": "520px",
                                "width": "100%",
                            },
                        ),
                    ],
                    style={"marginBottom": "32px"},
                ),
                html.Button(
                    "SAVE",
                    style={
                        "padding": "14px 30px",
                        "backgroundColor": ACTIVE_COLOR,
                        "color": "#ffffff",
                        "border": "none",
                        "borderRadius": "16px",
                        "fontWeight": "700",
                        "letterSpacing": "0.08rem",
                        "boxShadow": "0 18px 36px rgba(255, 149, 89, 0.35)",
                        "textTransform": "uppercase",
                        "fontSize": "0.85rem",
                    },
                ),
            ],
            className="ml-card",
            style={
                "backgroundColor": "#ffffff",
                "borderRadius": "28px",
                "padding": "40px",
                "boxShadow": CARD_SHADOW,
                "maxWidth": "680px",
                "margin": "0 auto",
                "width": "100%",
            },
        ),
    ],
    id="page-content",
    style={
        "margin-left": "260px",
        "padding": "32px 64px 64px",
        "font-family": FONT,
        "font-size": "14px",
        "backgroundColor": "#f5f6fa",
        "display": "flex",
        "justifyContent": "center",
        "alignItems": "flex-start",
        "minHeight": "100vh",
    },
)

# Layout
app.layout = html.Div(
    [
        dcc.Location(id="url"),
        dcc.Location(id="mode-redirect", refresh=True),
        sidebar,
        header,
        content,
    ]
)

# Run App
@app.callback(
    dash.dependencies.Output("mode-redirect", "href"),
    [dash.dependencies.Input("url", "pathname"), dash.dependencies.Input("url", "search")],
    prevent_initial_call=True,
)
def enforce_add_mode(pathname, query):
    if not pathname:
        raise PreventUpdate
    segments = [seg for seg in pathname.strip("/").split("/") if seg]
    if len(segments) < 2 or segments[0] != "registration":
        raise PreventUpdate
    query_dict = parse_qs(query.lstrip("?")) if query else {}
    current_mode = query_dict.get("mode", [""])[0].lower()
    if current_mode == "add":
        raise PreventUpdate
    query_dict["mode"] = ["add"]
    new_query = "?" + urlencode({k: v[-1] for k, v in query_dict.items() if v and v[-1] != ""})
    return pathname + new_query

if __name__ == "__main__":
    port = 8050
    url = f"http://127.0.0.1:{port}"

    def open_browser():
        webbrowser.open_new_tab(url)

    threading.Timer(1, open_browser).start()
    app.run(debug=False, port=port, use_reloader=False)







