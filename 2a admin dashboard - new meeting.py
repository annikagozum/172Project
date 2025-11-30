import dash
from dash import html, dcc
import dash_bootstrap_components as dbc
import webbrowser
import threading
from urllib.parse import parse_qs, urlencode
from dash.exceptions import PreventUpdate
from urllib.parse import parse_qs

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
            .ml-input-shell {{
                width: 100%;
                max-width: 260px;
                border: 1px solid rgba(30, 43, 60, 0.12);
                border-radius: 16px;
                background: #ffffff;
                box-shadow: 0 12px 26px rgba(23, 36, 51, 0.05);
                padding: 4px 12px;
                transition: box-shadow 0.2s ease, border 0.2s ease;
            }}
            .ml-input-shell:focus-within {{
                box-shadow: 0 18px 36px rgba(255, 149, 89, 0.25);
                border-color: rgba(255, 149, 89, 0.6);
            }}
            .ml-text-input {{
                border: none !important;
                width: 100%;
                padding: 10px 4px;
                font-family: {FONT};
                font-size: 0.9rem;
                color: {TEXT_COLOR};
                outline: none;
            }}
            .ml-text-input::placeholder {{
                color: {PLACEHOLDER_COLOR};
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
                font-size: 0.9rem;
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
                            "New Meeting",
                            style={
                                "font-family": "Open Sauce",
                                "letter-spacing": "-0.05rem",
                                "margin": "0 0 12px",
                                "color": TEXT_COLOR,
                                "font-size": "38px",
                            },
                        ),
                        html.Small(
                            "Dashboard  >  Admin  >  Add New Meeting",
                            id="page-subtitle",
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

# Form options
doctor_options = [
    {"label": "Dr. Santos", "value": "dr_santos"},
    {"label": "Dr. Reyes", "value": "dr_reyes"},
]

pt_options = [
    {"label": "PT Dela Cruz", "value": "pt_delacruz"},
    {"label": "PT Chan", "value": "pt_chan"},
]

patient_options = [
    {"label": "Patient 1", "value": "patient1"},
    {"label": "Patient 2", "value": "patient2"},
]

treatment_options = [
    {"label": "Consultation", "value": "consultation"},
    {"label": "Sports & General Conditioning", "value": "conditioning"},
    {"label": "Lymphatic Drainage Technique", "value": "lymphatic"},
]


def dropdown(options, placeholder):
    return dcc.Dropdown(
        options=options,
        placeholder=placeholder,
        clearable=False,
        searchable=False,
        className="ml-dropdown",
    )


# Content
content = html.Div(
    [
        html.Div(
            [
                html.Div(
                    [
                        html.Label(
                            "Date",
                            style={
                                "fontWeight": "600",
                                "fontSize": "0.82rem",
                                "color": MUTED_COLOR,
                                "marginBottom": "6px",
                            },
                        ),
                        html.Div(
                            dcc.Input(
                                type="text",
                                inputMode="text",
                                placeholder="MM/DD/YYYY",
                                className="ml-text-input",
                            ),
                            className="ml-input-shell",
                        ),
                    ],
                ),
                html.Div(
                    [
                        html.Label(
                            "Time Start",
                            style={
                                "fontWeight": "600",
                                "fontSize": "0.82rem",
                                "color": MUTED_COLOR,
                                "marginBottom": "6px",
                            },
                        ),
                        html.Div(
                            dcc.Input(
                                type="text",
                                inputMode="text",
                                placeholder="HH:MM AM",
                                className="ml-text-input",
                            ),
                            className="ml-input-shell",
                        ),
                    ],
                ),
                html.Div(
                    [
                        html.Label(
                            "Time End",
                            style={
                                "fontWeight": "600",
                                "fontSize": "0.82rem",
                                "color": MUTED_COLOR,
                                "marginBottom": "6px",
                            },
                        ),
                        html.Div(
                            dcc.Input(
                                type="text",
                                inputMode="text",
                                placeholder="HH:MM AM",
                                className="ml-text-input",
                            ),
                            className="ml-input-shell",
                        ),
                    ],
                ),
            ],
            style={
                "display": "flex",
                "gap": "26px",
                "flexWrap": "wrap",
                "marginBottom": "28px",
            },
        ),
        html.Div(
            [
                html.Div(
                    [
                        html.Label(
                            "Doctor Name",
                            style={
                                "fontWeight": "600",
                                "fontSize": "0.82rem",
                                "color": MUTED_COLOR,
                                "marginBottom": "6px",
                            },
                        ),
                        html.Div(dropdown(doctor_options, "Select doctor"), className="ml-input-shell"),
                    ]
                ),
                html.Div(
                    [
                        html.Label(
                            "PT Name",
                            style={
                                "fontWeight": "600",
                                "fontSize": "0.82rem",
                                "color": MUTED_COLOR,
                                "marginBottom": "6px",
                            },
                        ),
                        html.Div(dropdown(pt_options, "Select PT"), className="ml-input-shell"),
                    ]
                ),
                html.Div(
                    [
                        html.Label(
                            "Patient Name",
                            style={
                                "fontWeight": "600",
                                "fontSize": "0.82rem",
                                "color": MUTED_COLOR,
                                "marginBottom": "6px",
                            },
                        ),
                        html.Div(dropdown(patient_options, "Select patient"), className="ml-input-shell"),
                    ]
                ),
                html.Div(
                    [
                        html.Label(
                            "Treatment",
                            style={
                                "fontWeight": "600",
                                "fontSize": "0.82rem",
                                "color": MUTED_COLOR,
                                "marginBottom": "6px",
                            },
                        ),
                        html.Div(dropdown(treatment_options, "Select treatment"), className="ml-input-shell"),
                    ]
                ),
            ],
            style={
                "display": "grid",
                "gridTemplateColumns": "repeat(auto-fit, minmax(260px, 1fr))",
                "gap": "24px",
                "marginBottom": "36px",
            },
        ),
        html.Button(
            "SAVE",
            style={
                "padding": "14px 32px",
                "backgroundColor": ACTIVE_COLOR,
                "color": "#ffffff",
                "border": "none",
                "borderRadius": "16px",
                "fontWeight": "700",
                "letterSpacing": "0.08rem",
                "boxShadow": "0 18px 34px rgba(255, 149, 89, 0.35)",
                "textTransform": "uppercase",
                "fontSize": "0.85rem",
            },
        ),
    ],
    className="ml-card",
    style={
        "backgroundColor": "#ffffff",
        "borderRadius": "30px",
        "padding": "44px",
        "boxShadow": CARD_SHADOW,
        "maxWidth": "940px",
        "width": "100%",
    },
)

page = html.Div(
    [
        html.Div(content),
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
app.layout = html.Div(
    [
        dcc.Location(id="url"),
        dcc.Location(id="mode-redirect", refresh=True),
        sidebar,
        header,
        page,
    ]
)


@app.callback(
    dash.dependencies.Output("page-subtitle", "children"),
    [dash.dependencies.Input("url", "pathname"), dash.dependencies.Input("url", "search")],
)
def update_subtitle(pathname, query):
    mode = "Add New Meeting"
    detail = ""
    if pathname:
        segments = [seg for seg in pathname.strip("/").split("/") if seg]
        if len(segments) >= 3 and segments[0] == "dashboard" and segments[1] == "admin":
            action = segments[2]
            if action in {"add-meeting", "new-meeting"}:
                mode = "Add New Meeting"
                if len(segments) >= 4:
                    detail = segments[3]
            elif action in {"edit-meeting", "update-meeting"}:
                mode = "Edit Meeting"
                if len(segments) >= 4:
                    detail = segments[3]
    if query:
        params = parse_qs(query.lstrip("?"))
        mode_value = params.get("mode")
        if mode_value:
            value = mode_value[0].lower()
            if value == "add":
                mode = "Add New Meeting"
            elif value == "edit":
                mode = "Edit Meeting"
        if not detail:
            detail = params.get("id", [""])[0]
    subtitle = f"Dashboard  >  Admin  >  {mode}"
    if detail:
        subtitle = f"{subtitle} (ID: {detail})"
    return subtitle


@app.callback(
    dash.dependencies.Output("mode-redirect", "href"),
    [dash.dependencies.Input("url", "pathname"), dash.dependencies.Input("url", "search")],
    prevent_initial_call=True,
)
def enforce_add_mode(pathname, query):
    if not pathname:
        raise PreventUpdate
    segments = [seg for seg in pathname.strip("/").split("/") if seg]
    if len(segments) < 3 or segments[0] != "dashboard" or segments[1] != "admin":
        raise PreventUpdate
    query_dict = parse_qs(query.lstrip("?")) if query else {}
    current_mode = query_dict.get("mode", [""])[0].lower()
    if current_mode in {"add", "edit"}:
        raise PreventUpdate
    query_dict["mode"] = ["add"]
    new_query = "?" + urlencode({k: v[-1] for k, v in query_dict.items() if v and v[-1] != ""})
    return pathname + new_query

# Run App
if __name__ == "__main__":
    port = 8050
    url = f"http://127.0.0.1:{port}"

    def open_browser():
        webbrowser.open_new_tab(url)

    threading.Timer(1, open_browser).start()
    app.run(debug=False, port=port, use_reloader=False)







