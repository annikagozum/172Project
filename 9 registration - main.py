import dash
from dash import html, dcc
import dash_bootstrap_components as dbc
import webbrowser
import threading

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
            .ml-role-dropdown .Select-control {{
                border: none !important;
                box-shadow: none !important;
                background: transparent !important;
                min-height: 46px;
            }}
            .ml-role-dropdown .Select-placeholder,
            .ml-role-dropdown .Select-value-label,
            .ml-role-dropdown .Select-single-value {{
                color: {TEXT_COLOR};
                font-size: 0.88rem;
                letter-spacing: 0.01rem;
            }}
            .ml-role-dropdown .Select-menu-outer {{
                border-radius: 12px;
                border: 1px solid rgba(30, 43, 60, 0.12);
                box-shadow: 0 18px 40px rgba(23, 36, 51, 0.08);
            }}
            .ml-role-dropdown .Select-arrow-zone {{
                padding-right: 8px;
                color: {MUTED_COLOR};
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
                            "Registration",
                            style={
                                "font-family": "Open Sauce",
                                "letter-spacing": "-0.05rem",
                                "margin": "0 0 12px",
                                "color": TEXT_COLOR,
                                "font-size": "40px",
                            },
                        ),
                        html.Small(
                            "Registration",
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
                "justifyContent": "space_between",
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
role_dropdown = dcc.Dropdown(
    options=[
        {"label": "Doctor", "value": "doctor"},
        {"label": "Admin", "value": "admin"},
        {"label": "Physical Therapist", "value": "pt"},
        {"label": "Patient", "value": "patient"},
    ],
    placeholder="Select role",
    clearable=False,
    searchable=False,
    className="ml-role-dropdown",
    style={"width": "100%"},
)

content = html.Div(
    [
        html.Div(
            [
                html.Div(
                    [
                        html.Div(
                            [
                                html.Div(
                                    [
                                        html.H2(
                                            "Create New User",
                                            style={
                                                "fontSize": "26px",
                                                "fontWeight": "700",
                                                "letterSpacing": "-0.03rem",
                                                "color": TEXT_COLOR,
                                                "marginBottom": "12px",
                                            },
                                        ),
                                        html.P(
                                            "Choose the role you want to register and continue with the guided form.",
                                            style={
                                                "color": MUTED_COLOR,
                                                "fontSize": "0.9rem",
                                                "marginBottom": "20px",
                                            },
                                        ),
                                        html.Label(
                                            "Role",
                                            style={
                                                "fontWeight": "600",
                                                "fontSize": "0.85rem",
                                                "color": MUTED_COLOR,
                                                "marginBottom": "8px",
                                                "display": "block",
                                            },
                                        ),
                                        html.Div(
                                            role_dropdown,
                                            style={
                                                "border": "1px solid rgba(30, 43, 60, 0.12)",
                                                "borderRadius": "16px",
                                                "padding": "4px 12px",
                                                "boxShadow": "0 16px 36px rgba(23, 36, 51, 0.06)",
                                                "backgroundColor": "#ffffff",
                                                "maxWidth": "320px",
                                            },
                                        ),
                                        html.Button(
                                            "CREATE NEW USER",
                                            style={
                                                "marginTop": "28px",
                                                "padding": "14px 26px",
                                                "border": "none",
                                                "borderRadius": "16px",
                                                "background": ACTIVE_COLOR,
                                                "color": "#ffffff",
                                                "fontWeight": "700",
                                                "letterSpacing": "0.08rem",
                                                "boxShadow": "0 18px 36px rgba(255, 149, 89, 0.35)",
                                                "textTransform": "uppercase",
                                                "fontSize": "0.85rem",
                                            },
                                        ),
                                    ]
                                )
                            ],
                            style={"flex": "1"},
                        ),
                        html.Div(
                            [
                                html.H3(
                                    "Add New",
                                    style={
                                        "fontSize": "22px",
                                        "fontWeight": "700",
                                        "letterSpacing": "-0.02rem",
                                        "color": TEXT_COLOR,
                                        "marginBottom": "10px",
                                    },
                                ),
                                html.P(
                                    "Quick shortcuts to create additional records.",
                                    style={"color": MUTED_COLOR, "fontSize": "0.88rem"},
                                ),
                                html.Div(
                                    [
                                        html.Button(
                                            "ADD NEW SERVICE",
                                            style={
                                                "padding": "12px 20px",
                                                "border": "1px solid rgba(30, 43, 60, 0.14)",
                                                "borderRadius": "14px",
                                                "background": "#ffffff",
                                                "color": TEXT_COLOR,
                                                "fontWeight": "600",
                                                "letterSpacing": "0.04rem",
                                                "minWidth": "190px",
                                                "boxShadow": "0 12px 24px rgba(23, 36, 51, 0.05)",
                                                "marginRight": "12px",
                                            },
                                        ),
                                        html.Button(
                                            "ADD NEW DIAGNOSIS",
                                            style={
                                                "padding": "12px 20px",
                                                "border": "1px solid rgba(30, 43, 60, 0.14)",
                                                "borderRadius": "14px",
                                                "background": "#ffffff",
                                                "color": TEXT_COLOR,
                                                "fontWeight": "600",
                                                "letterSpacing": "0.04rem",
                                                "minWidth": "190px",
                                                "boxShadow": "0 12px 24px rgba(23, 36, 51, 0.05)",
                                            },
                                        ),
                                    ],
                                    style={
                                        "display": "flex",
                                        "flexWrap": "wrap",
                                        "gap": "16px",
                                        "marginTop": "20px",
                                    },
                                ),
                            ],
                            style={
                                "minWidth": "280px",
                                "flex": "0 0 320px",
                                "background": "rgba(255, 149, 89, 0.08)",
                                "borderRadius": "22px",
                                "padding": "26px 28px",
                                "boxShadow": "inset 0 0 0 1px rgba(255, 149, 89, 0.2)",
                            },
                        ),
                    ],
                    style={
                        "display": "flex",
                        "gap": "40px",
                        "justifyContent": "space-between",
                        "flexWrap": "wrap",
                    },
                ),
            ],
            className="ml-card",
            style={
                "backgroundColor": "#ffffff",
                "borderRadius": "30px",
                "padding": "44px",
                "boxShadow": CARD_SHADOW,
                "maxWidth": "1080px",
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
        "minHeight": "100vh",
    },
)

# Layout
app.layout = html.Div([dcc.Location(id="url"), sidebar, header, content])

# Run App
if __name__ == "__main__":
    port = 8050
    url = f"http://127.0.0.1:{port}"

    def open_browser():
        webbrowser.open_new_tab(url)

    threading.Timer(1, open_browser).start()
    app.run(debug=False, port=port, use_reloader=False)







