import dash
from dash import html, dcc
import dash_bootstrap_components as dbc
import webbrowser
import threading
import datetime

# Initialize
app = dash.Dash(__name__, external_stylesheets=[dbc.themes.BOOTSTRAP])
app.title = "Motion-Line"

# Theme tokens
TEXT_COLOR = "#1d2433"
MUTED_COLOR = "#8996a8"
LINE_COLOR = "rgba(23, 36, 51, 0.08)"
ACTIVE_COLOR = "#ff9559"
FONT = "Canva Sans"
USER_NAME = "User Name"
USER_ROLE = "Physical Therapist"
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

# CSS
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
                            "Hello, Physical Therapist 1!",
                            style={
                                "font-family": "Open Sauce",
                                "letter-spacing": "-0.06rem",
                                "margin": "0 0 12px",
                                "color": TEXT_COLOR,
                                "font-size": "40px",
                            },
                        ),
                        html.Small(
                            "Dashboard  >  Physical Therapist",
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

# Schedule data
schedule_today = [
    {
        "time": "1:00 PM - 2:00 PM",
        "role": "PT",
        "name": "Physical Therapist 1",
        "session": "1",
        "patient": "Patient 2",
        "treatment": "Treatment 1",
    },
    {
        "time": "2:00 PM - 3:00 PM",
        "role": "PT",
        "name": "Physical Therapist 1",
        "session": "1",
        "patient": "Patient 3",
        "treatment": "Treatment 2",
    },
]

table_header_style = {
    "padding": "16px 18px",
    "textAlign": "left",
    "fontSize": "0.82rem",
    "textTransform": "uppercase",
    "letterSpacing": "0.06rem",
    "background": ACTIVE_COLOR,
    "color": "#ffffff",
}

table_cell_style = {
    "padding": "18px 18px",
    "fontSize": "0.92rem",
    "borderBottom": f"1px solid {LINE_COLOR}",
    "color": TEXT_COLOR,
}

today_label = datetime.date(2025, 9, 17).strftime("%B %d, %Y")

# Content
content = html.Div(
    [
        html.Div(
            [
                html.H2(
                    "Today's Schedule",
                    style={
                        "fontFamily": "Open Sauce",
                        "fontSize": "1.9rem",
                        "color": TEXT_COLOR,
                        "marginBottom": "6px",
                    },
                ),
                html.Div(
                    f"Today is {today_label}",
                    style={
                        "color": MUTED_COLOR,
                        "fontSize": "0.95rem",
                        "marginBottom": "18px",
                    },
                ),
                html.Div(
                    style={
                        "height": "1px",
                        "background": LINE_COLOR,
                        "marginBottom": "26px",
                        "width": "100%",
                    }
                ),
                html.Table(
                    [
                        html.Thead(
                            html.Tr(
                                [
                                    html.Th("Time", style=table_header_style),
                                    html.Th("Role", style=table_header_style),
                                    html.Th("Name", style=table_header_style),
                                    html.Th("Session No.", style=table_header_style),
                                    html.Th("Patient Name", style=table_header_style),
                                    html.Th("Treatment", style=table_header_style),
                                ]
                            )
                        ),
                        html.Tbody(
                            [
                                html.Tr(
                                    [
                                        html.Td(item["time"], style=table_cell_style),
                                        html.Td(item["role"], style=table_cell_style),
                                        html.Td(item["name"], style=table_cell_style),
                                        html.Td(item["session"], style=table_cell_style),
                                        html.Td(item["patient"], style=table_cell_style),
                                        html.Td(item["treatment"], style=table_cell_style),
                                    ],
                                    style={"backgroundColor": "#ffffff"},
                                )
                                for item in schedule_today
                            ]
                        ),
                    ],
                    style={
                        "width": "100%",
                        "borderCollapse": "collapse",
                        "borderRadius": "18px",
                        "overflow": "hidden",
                        "backgroundColor": "#ffffff",
                        "boxShadow": "0 12px 30px rgba(23, 36, 51, 0.05)",
                    },
                ),
            ],
            className="ml-card",
            style={
                "maxWidth": "980px",
                "padding": "36px 42px 48px",
                "backgroundColor": "#ffffff",
                "borderRadius": "30px",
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







