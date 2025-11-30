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
USER_ROLE = "User Role"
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
            .ml-input-shell {{
                width: 100%;
                border: 1px solid rgba(30, 43, 60, 0.12);
                border-radius: 16px;
                background: #ffffff;
                box-shadow: 0 12px 24px rgba(23, 36, 51, 0.05);
                padding: 4px 14px;
                transition: box-shadow 0.2s ease, border 0.2s ease;
            }}
            .ml-input-shell:focus-within {{
                box-shadow: 0 18px 36px rgba(255, 149, 89, 0.25);
                border-color: rgba(255, 149, 89, 0.6);
            }}
            .ml-text-input {{
                border: none !important;
                width: 100%;
                padding: 10px 0;
                font-family: {FONT};
                font-size: 0.9rem;
                color: {TEXT_COLOR};
                outline: none;
            }}
            .ml-text-input::placeholder {{
                color: {PLACEHOLDER_COLOR};
            }}
            .ml-filter-label {{
                font-weight: 600;
                font-size: 0.75rem;
                letter-spacing: 0.03rem;
                color: {MUTED_COLOR};
                text-transform: uppercase;
                margin-bottom: 8px;
            }}
            .ml-avatar {{
                width: 44px;
                height: 44px;
                border-radius: 50%;
                display: inline-flex;
                align-items: center;
                justify-content: center;
                font-weight: 700;
                color: #ffffff;
                font-size: 0.9rem;
                box-shadow: 0 10px 20px rgba(23, 36, 51, 0.12);
            }}
            .ml-tag {{
                display: inline-flex;
                align-items: center;
                padding: 6px 12px;
                border-radius: 999px;
                font-weight: 600;
                font-size: 0.78rem;
                letter-spacing: 0.02rem;
            }}
            .ml-status-active {{
                background: rgba(99, 176, 113, 0.16);
                color: #2e7d32;
            }}
            .ml-status-inactive {{
                background: rgba(255, 149, 89, 0.18);
                color: {ACTIVE_COLOR};
            }}
            .ml-dropdown .Select-control {{
                border: none !important;
                box-shadow: none !important;
                background: transparent !important;
                min-height: 40px;
            }}
            .ml-dropdown .Select-placeholder,
            .ml-dropdown .Select-value-label,
            .ml-dropdown .Select-single-value {{
                color: {TEXT_COLOR};
                font-size: 0.88rem;
            }}
            .ml-dropdown .Select-menu-outer {{
                border-radius: 14px;
                border: 1px solid rgba(30, 43, 60, 0.12);
                box-shadow: 0 18px 40px rgba(23, 36, 51, 0.08);
            }}
            .ml-dropdown .Select-arrow-zone {{
                padding-right: 6px;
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
                            "Patients",
                            style={
                                "font-family": "Open Sauce",
                                "letter-spacing": "-0.05rem",
                                "margin": "0 0 12px",
                                "color": TEXT_COLOR,
                                "font-size": "40px",
                            },
                        ),
                        html.Small(
                            "Patient List Page",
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

# Patient data
patients_data = [
    {
        "name": "Juan dela Cruz",
        "status": "Active",
        "diagnosis": "Diagnosis 1",
        "service": "Service 1 Availed, Session Program",
        "sessions_total": 3,
        "sessions_remaining": "1 Session Remaining",
        "doctor": "Doctor 1",
        "color": "#7fc977",
    },
    {
        "name": "Maria Santos",
        "status": "Inactive",
        "diagnosis": "Diagnosis 2",
        "service": "Service 1 Availed, Session Program",
        "sessions_total": 5,
        "sessions_remaining": "0 Sessions Remaining",
        "doctor": "Doctor 2",
        "color": "#ff9559",
    },
    {
        "name": "Pedro Reyes",
        "status": "Active",
        "diagnosis": "Diagnosis 3",
        "service": "Service 1 Availed, Session Program",
        "sessions_total": 10,
        "sessions_remaining": "10 Sessions Remaining",
        "doctor": "Doctor 3",
        "color": "#7e8590",
    },
]


def status_tag(status):
    if status == "Active":
        return html.Span(status, className="ml-tag ml-status-active")
    return html.Span(status, className="ml-tag ml-status-inactive")


# Content
content = html.Div(
    [
        html.Div(
            [
                html.Div(
                    dcc.Input(
                        type="text",
                        placeholder="Search Patient Name",
                        className="ml-text-input",
                    ),
                    className="ml-input-shell",
                    style={"maxWidth": "560px", "marginBottom": "28px"},
                ),
                html.Div(
                    [
                        html.Div(
                            [
                                html.Div("Filter by Status", className="ml-filter-label"),
                                html.Div(
                                    dcc.Dropdown(
                                        options=[
                                            {"label": "Active", "value": "active"},
                                            {"label": "Inactive", "value": "inactive"},
                                        ],
                                        placeholder="All statuses",
                                        clearable=True,
                                        searchable=False,
                                        className="ml-dropdown",
                                    ),
                                    className="ml-input-shell",
                                    style={"width": "260px"},
                                ),
                            ]
                        ),
                        html.Div(
                            [
                                html.Div("Filter by Diagnosis", className="ml-filter-label"),
                                html.Div(
                                    dcc.Dropdown(
                                        options=[
                                            {"label": "Diagnosis 1", "value": "diagnosis1"},
                                            {"label": "Diagnosis 2", "value": "diagnosis2"},
                                            {"label": "Diagnosis 3", "value": "diagnosis3"},
                                        ],
                                        placeholder="All diagnoses",
                                        clearable=True,
                                        searchable=False,
                                        className="ml-dropdown",
                                    ),
                                    className="ml-input-shell",
                                    style={"width": "260px"},
                                ),
                            ]
                        ),
                        html.Div(
                            [
                                html.Div("Filter by Service", className="ml-filter-label"),
                                html.Div(
                                    dcc.Dropdown(
                                        options=[
                                            {"label": "Service 1", "value": "service1"},
                                            {"label": "Service 2", "value": "service2"},
                                        ],
                                        placeholder="All services",
                                        clearable=True,
                                        searchable=False,
                                        className="ml-dropdown",
                                    ),
                                    className="ml-input-shell",
                                    style={"width": "260px"},
                                ),
                            ]
                        ),
                        html.Div(
                            [
                                html.Div("Filter by Doctor", className="ml-filter-label"),
                                html.Div(
                                    dcc.Dropdown(
                                        options=[
                                            {"label": "Doctor 1", "value": "doctor1"},
                                            {"label": "Doctor 2", "value": "doctor2"},
                                            {"label": "Doctor 3", "value": "doctor3"},
                                        ],
                                        placeholder="All doctors",
                                        clearable=True,
                                        searchable=False,
                                        className="ml-dropdown",
                                    ),
                                    className="ml-input-shell",
                                    style={"width": "260px"},
                                ),
                            ]
                        ),
                        html.Button(
                            "FILTER",
                            style={
                                "alignSelf": "flex-end",
                                "padding": "12px 24px",
                                "backgroundColor": ACTIVE_COLOR,
                                "color": "#ffffff",
                                "border": "none",
                                "borderRadius": "14px",
                                "fontWeight": "700",
                                "letterSpacing": "0.08rem",
                                "boxShadow": "0 14px 30px rgba(255, 149, 89, 0.35)",
                                "textTransform": "uppercase",
                                "fontSize": "0.78rem",
                                "marginBottom": "2px",
                            },
                        ),
                    ],
                    style={
                        "display": "flex",
                        "gap": "22px",
                        "flexWrap": "wrap",
                        "marginBottom": "28px",
                        "alignItems": "flex-end",
                    },
                ),
                html.Div(
                    [
                        html.Table(
                            [
                                html.Thead(
                                    html.Tr(
                                        [
                                            html.Th("", style={"width": "60px", "padding": "16px 18px"}),
                                            html.Th("Name", style={"padding": "16px 18px", "textAlign": "left"}),
                                            html.Th("Status", style={"padding": "16px 18px", "textAlign": "left"}),
                                            html.Th("Diagnosis", style={"padding": "16px 18px", "textAlign": "left"}),
                                            html.Th("Service", style={"padding": "16px 18px", "textAlign": "left"}),
                                            html.Th("Qty of Sessions", style={"padding": "16px 18px", "textAlign": "left"}),
                                            html.Th("Sessions", style={"padding": "16px 18px", "textAlign": "left"}),
                                            html.Th("", style={"padding": "16px 18px"}),
                                        ],
                                        style={
                                            "background": ACTIVE_COLOR,
                                            "textTransform": "uppercase",
                                            "letterSpacing": "0.05rem",
                                            "fontSize": "0.78rem",
                                            "color": "#ffffff",
                                        },
                                    )
                                ),
                                html.Tbody(
                                    [
                                        html.Tr(
                                            [
                                                html.Td(
                                                    html.Div(
                                                        item["name"][0],
                                                        className="ml-avatar",
                                                        style={"background": item["color"]},
                                                    ),
                                                    style={
                                                        "padding": "18px 16px",
                                                        "textAlign": "center",
                                                        "borderBottom": f"1px solid {LINE_COLOR}",
                                                    },
                                                ),
                                                html.Td(
                                                    item["name"],
                                                    style={
                                                        "padding": "18px 16px",
                                                        "fontWeight": "600",
                                                        "color": TEXT_COLOR,
                                                        "borderBottom": f"1px solid {LINE_COLOR}",
                                                    },
                                                ),
                                                html.Td(
                                                    status_tag(item["status"]),
                                                    style={
                                                        "padding": "18px 16px",
                                                        "borderBottom": f"1px solid {LINE_COLOR}",
                                                    },
                                                ),
                                                html.Td(
                                                    item["diagnosis"],
                                                    style={
                                                        "padding": "18px 16px",
                                                        "color": TEXT_COLOR,
                                                        "borderBottom": f"1px solid {LINE_COLOR}",
                                                    },
                                                ),
                                                html.Td(
                                                    item["service"],
                                                    style={
                                                        "padding": "18px 16px",
                                                        "color": MUTED_COLOR,
                                                        "fontSize": "0.86rem",
                                                        "borderBottom": f"1px solid {LINE_COLOR}",
                                                    },
                                                ),
                                                html.Td(
                                                    str(item["sessions_total"]),
                                                    style={
                                                        "padding": "18px 16px",
                                                        "fontWeight": "600",
                                                        "borderBottom": f"1px solid {LINE_COLOR}",
                                                    },
                                                ),
                                                html.Td(
                                                    item["sessions_remaining"],
                                                    style={
                                                        "padding": "18px 16px",
                                                        "color": MUTED_COLOR,
                                                        "borderBottom": f"1px solid {LINE_COLOR}",
                                                    },
                                                ),
                                                html.Td(
                                                    html.Button(
                                                        "Edit Details",
                                                        style={
                                                            "padding": "10px 22px",
                                                            "backgroundColor": "rgba(23, 36, 51, 0.08)",
                                                            "color": TEXT_COLOR,
                                                            "border": "none",
                                                            "borderRadius": "12px",
                                                            "fontWeight": "600",
                                                            "letterSpacing": "0.02rem",
                                                        },
                                                    ),
                                                    style={
                                                        "padding": "18px 16px",
                                                        "borderBottom": f"1px solid {LINE_COLOR}",
                                                        "textAlign": "right",
                                                    },
                                                ),
                                            ],
                                            style={"background": "#ffffff"},
                                        )
                                        for item in patients_data
                                    ]
                                ),
                            ],
                            style={
                                "width": "100%",
                                "borderCollapse": "collapse",
                                "borderRadius": "24px",
                                "overflow": "hidden",
                                "boxShadow": CARD_SHADOW,
                                "backgroundColor": "#ffffff",
                            },
                        ),
                    ],
                ),
            ],
            className="ml-card",
            style={
                "maxWidth": "1080px",
                "width": "100%",
                "backgroundColor": "#ffffff",
                "borderRadius": "30px",
                "padding": "40px 44px 48px",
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







