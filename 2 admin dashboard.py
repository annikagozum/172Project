import dash
from dash import html, dcc
import dash_bootstrap_components as dbc
import webbrowser, threading

# Initialize
app = dash.Dash(__name__, external_stylesheets=[dbc.themes.BOOTSTRAP])
app.title = "Motion-Line"

# Colors & Font
TEXT_COLOR = "#1d2433"
MUTED_COLOR = "#8996a8"
ACTIVE_COLOR = "#ff9559"
FONT = "Canva Sans"

USER_NAME = "User Name"
USER_ROLE = "Administrator"

SCHEDULE_ROWS = [
    {
        "time": "11:00 AM - 12:00 PM",
        "role": "Doctor",
        "name": "Doctor 1",
        "session": "0",
        "patient": "Patient 1",
        "treatment": "Consultation",
    },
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

SUMMARY_METRICS = [
    ("Total Revenue", "Php 25,000"),
    ("Outstanding Balance", "Php 2,500"),
    ("Average Monthly Income", "Php 18,500"),
    ("Paid/Unpaid Patients", "80% Paid / 20% Unpaid"),
]

TABLE_HEADER_STYLE = {
    "padding": "14px 18px",
    "backgroundColor": ACTIVE_COLOR,
    "color": "#ffffff",
    "fontWeight": "700",
    "fontSize": "0.9rem",
    "textTransform": "uppercase",
    "letterSpacing": "0.06rem",
}

TABLE_CELL_STYLE = {
    "padding": "14px 18px",
    "borderBottom": "1px solid rgba(23, 36, 51, 0.08)",
    "fontSize": "0.95rem",
    "color": TEXT_COLOR,
}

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
                            "Hello, Admin!",
                            style={
                                "font-family": "Open Sauce",
                                "letter-spacing": "-0.06rem",
                                "margin": "0",
                                "color": TEXT_COLOR,
                                "font-size": "38px",
                            },
                        ),
                        html.Small(
                            "Dashboard     >     Admin",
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
                        html.Div(
                            [
                                html.H2(
                                    "Today's Schedule",
                                    style={
                                        "font-family": "Open Sauce",
                                        "margin": "0",
                                        "fontSize": "1.8rem",
                                        "color": TEXT_COLOR,
                                    },
                                ),
                                html.Small(
                                    "Today is September 17, 2025",
                                    style={
                                        "color": MUTED_COLOR,
                                        "marginTop": "6px",
                                        "fontSize": "0.95rem",
                                    },
                                ),
                            ],
                        ),
                        html.Button(
                            "Add New Meeting",
                            className="ml-save-btn",
                            style={"alignSelf": "flex-start"},
                        ),
                    ],
                    style={
                        "display": "flex",
                        "justifyContent": "space-between",
                        "alignItems": "center",
                        "gap": "24px",
                        "marginBottom": "28px",
                        "flexWrap": "wrap",
                    },
                ),
                html.Table(
                    [
                        html.Thead(
                            html.Tr(
                                [
                                    html.Th(col, style=TABLE_HEADER_STYLE)
                                    for col in ["Time", "Role", "Name", "Session No.", "Patient Name", "Treatment"]
                                ]
                            )
                        ),
                        html.Tbody(
                            [
                                html.Tr(
                                    [
                                        html.Td(row["time"], style=TABLE_CELL_STYLE),
                                        html.Td(row["role"], style=TABLE_CELL_STYLE),
                                        html.Td(row["name"], style=TABLE_CELL_STYLE),
                                        html.Td(row["session"], style=TABLE_CELL_STYLE),
                                        html.Td(row["patient"], style=TABLE_CELL_STYLE),
                                        html.Td(row["treatment"], style=TABLE_CELL_STYLE),
                                    ]
                                )
                                for row in SCHEDULE_ROWS
                            ]
                        ),
                    ],
                    style={
                        "width": "100%",
                        "borderCollapse": "collapse",
                        "backgroundColor": "#ffffff",
                        "borderRadius": "18px",
                        "overflow": "hidden",
                    },
                ),
            ],
            className="ml-card",
            style={"maxWidth": "1000px", "padding": "36px 40px"},
        ),
        html.Div(
            [
                html.H2(
                    "Summary",
                    style={
                        "font-family": "Open Sauce",
                        "margin": "48px 0 8px",
                        "fontSize": "1.8rem",
                        "color": TEXT_COLOR,
                    },
                ),
                html.Div(
                    style={
                        "height": "2px",
                        "backgroundColor": "rgba(23, 36, 51, 0.1)",
                        "width": "100%",
                        "marginBottom": "28px",
                    }
                ),
            ],
            style={"maxWidth": "1000px"},
        ),
        html.Div(
            [
                html.Table(
                    [
                        html.Thead(
                            html.Tr(
                                [
                                    html.Th(metric[0], style=TABLE_HEADER_STYLE)
                                    for metric in SUMMARY_METRICS
                                ]
                            )
                        ),
                        html.Tbody(
                            html.Tr(
                                [
                                    html.Td(metric[1], style=TABLE_CELL_STYLE)
                                    for metric in SUMMARY_METRICS
                                ]
                            )
                        ),
                    ],
                    style={
                        "width": "100%",
                        "borderCollapse": "collapse",
                        "backgroundColor": "#ffffff",
                        "borderRadius": "18px",
                        "overflow": "hidden",
                    },
                ),
            ],
            className="ml-card",
            style={"maxWidth": "1000px", "padding": "32px 36px"},
        ),
    ],
    id="page-content",
    style={
        "margin-left": "260px",
        "padding": "32px 64px 64px",
        "font-family": FONT,
        "font-size": "13.5px",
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







