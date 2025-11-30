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
LINE_COLOR = "rgba(23, 36, 51, 0.08)"
ACTIVE_COLOR = "#ff9559"
PLACEHOLDER_COLOR = "#b7c1cf"
FONT = "Canva Sans"
USER_NAME = "User Name"
USER_ROLE = "Admin"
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
            }}
            .ml-input:focus {{
                outline: none;
                border-color: rgba(255, 149, 89, 0.6);
                box-shadow: 0 16px 34px rgba(255, 149, 89, 0.18);
            }}
            .ml-helper {{
                color: {MUTED_COLOR};
                font-size: 0.75rem;
                margin-top: 6px;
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
                            "Profile Management",
                            style={
                                "font-family": "Open Sauce",
                                "letter-spacing": "-0.05rem",
                                "margin": "0 0 12px",
                                "color": TEXT_COLOR,
                                "font-size": "40px",
                            },
                        ),
                        html.Small(
                            "Profile Management  >  Admin",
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


def labeled_input(label, placeholder="", input_type="text", helper=None):
    return html.Div(
        [
            html.Label(
                label,
                style={
                    "fontWeight": "600",
                    "fontSize": "0.88rem",
                    "color": TEXT_COLOR,
                    "marginBottom": "8px",
                    "display": "block",
                },
            ),
            dcc.Input(type=input_type, placeholder=placeholder, className="ml-input"),
            html.Div(helper, className="ml-helper") if helper else None,
        ],
        style={"flex": "1", "minWidth": "220px"},
    )


# Content
content = html.Div(
    [
        html.Div(
            [
                html.Div(
                    [
                        html.Label(
                            "Full Name",
                            style={
                                "fontWeight": "600",
                                "fontSize": "0.88rem",
                                "color": TEXT_COLOR,
                                "marginBottom": "10px",
                                "display": "block",
                            },
                        ),
                        html.Div(
                            [
                                dcc.Input(placeholder="First Name", className="ml-input"),
                                dcc.Input(placeholder="Middle Name", className="ml-input"),
                                dcc.Input(placeholder="Last Name", className="ml-input"),
                            ],
                            style={
                                "display": "grid",
                                "gridTemplateColumns": "repeat(auto-fit, minmax(200px, 1fr))",
                                "gap": "18px",
                                "marginBottom": "28px",
                            },
                        ),
                    ]
                ),
                html.Div(
                    [
                        labeled_input("Current Password", "************", "password"),
                        labeled_input(
                            "New Password",
                            "************",
                            "password",
                            helper="Min. 8 characters, at least 1 lowercase, at least 1 uppercase, at least 1 number, at least 1 symbol (!@#^*?)",
                        ),
                    ],
                    style={"display": "grid", "gap": "24px", "marginBottom": "28px"},
                ),
                html.Div(
                    [
                        labeled_input("Date of Birth", "MM/DD/YYYY"),
                        labeled_input("Phone Number", "09** *** ****"),
                        labeled_input("Email", "ex. email@gmail.com", "email"),
                    ],
                    style={
                        "display": "grid",
                        "gridTemplateColumns": "repeat(auto-fit, minmax(220px, 1fr))",
                        "gap": "24px",
                        "marginBottom": "32px",
                    },
                ),
                html.Button(
                    "SAVE",
                    style={
                        "padding": "14px 28px",
                        "backgroundColor": ACTIVE_COLOR,
                        "color": "#ffffff",
                        "border": "none",
                        "borderRadius": "16px",
                        "fontWeight": "700",
                        "letterSpacing": "0.08rem",
                        "boxShadow": "0 18px 36px rgba(255, 149, 89, 0.35)",
                        "textTransform": "uppercase",
                        "fontSize": "0.85rem",
                        "width": "120px",
                    },
                ),
            ],
            className="ml-card-section",
            style={
                "maxWidth": "860px",
                "backgroundColor": "#ffffff",
                "borderRadius": "30px",
                "padding": "44px 48px",
                "boxShadow": CARD_SHADOW,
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
        "display": "flex",
        "justifyContent": "flex-start",
        "alignItems": "flex-start",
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







