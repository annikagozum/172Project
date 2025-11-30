import dash
from dash import html, dcc
import dash_bootstrap_components as dbc
import webbrowser
import threading
import datetime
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
            .ml-dropdown {{
                border: 1px solid rgba(30, 43, 60, 0.12);
                border-radius: 14px;
                padding: 0 10px;
                box-shadow: 0 12px 24px rgba(23, 36, 51, 0.05);
                background: #ffffff;
            }}
            .ml-dropdown .Select-control {{
                border: none !important;
                box-shadow: none !important;
                background: transparent !important;
                min-height: 46px;
            }}
            .ml-dropdown .Select-placeholder,
            .ml-dropdown .Select-value-label,
            .ml-dropdown .Select-single-value {{
                color: {TEXT_COLOR};
                font-size: 0.9rem;
            }}
            .ml-dropdown .Select-menu-outer {{
                border-radius: 12px;
                border: 1px solid rgba(30, 43, 60, 0.12);
                box-shadow: 0 18px 40px rgba(23, 36, 51, 0.08);
            }}
            .ml-dropdown .Select-arrow-zone {{
                padding-right: 6px;
                color: {MUTED_COLOR};
            }}
            .ml-date-picker {{
                display: inline-flex;
                border: 1px solid rgba(30, 43, 60, 0.12);
                border-radius: 14px;
                box-shadow: 0 12px 24px rgba(23, 36, 51, 0.05);
                background: #ffffff;
            }}
            .ml-date-picker .DateInput {{
                border: none !important;
                background: transparent !important;
                border-radius: 14px;
            }}
            .ml-date-picker .DateInput_input {{
                font-family: {FONT};
                font-size: 0.9rem;
                color: {TEXT_COLOR};
                padding: 10px 16px;
                border: none !important;
                width: 140px;
            }}
            .ml-date-picker .DateInput_input::placeholder {{
                color: {PLACEHOLDER_COLOR};
            }}
            .ml-date-picker .DateInput_input:focus {{
                outline: none !important;
            }}
            .ml-date-picker .DateInput_input__focused {{
                border-bottom: none !important;
            }}
            .ml-timeslot {{
                padding: 10px 18px;
                border: 1px solid rgba(30, 43, 60, 0.2);
                border-radius: 18px;
                font-weight: 600;
                font-size: 0.86rem;
                background: #ffffff;
                color: {TEXT_COLOR};
                cursor: pointer;
                transition: background 0.2s ease, color 0.2s ease, border 0.2s ease;
            }}
            .ml-timeslot-active {{
                background: {ACTIVE_COLOR};
                color: #ffffff;
                border-color: {ACTIVE_COLOR};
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
                            "Scheduling",
                            style={
                                "font-family": "Open Sauce",
                                "letter-spacing": "-0.05rem",
                                "margin": "0 0 12px",
                                "color": TEXT_COLOR,
                                "font-size": "40px",
                            },
                        ),
                        html.Small(
                            "Scheduling  >  Consultation Scheduling",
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

timeslots = ["9:00 AM", "10:00 AM", "11:00 AM", "12:00 PM", "1:00 PM", "2:00 PM", "3:00 PM", "4:00 PM", "5:00 PM"]


# Content
content = html.Div(
    [
        html.Div(
            [
                html.Div(
                    [
                        html.Label(
                            "Patient",
                            style={
                                "fontWeight": "600",
                                "fontSize": "0.88rem",
                                "color": TEXT_COLOR,
                                "marginBottom": "8px",
                                "display": "block",
                            },
                        ),
                        html.Div(
                            dcc.Dropdown(
                                options=[
                                    {"label": "Patient 1", "value": "patient1"},
                                    {"label": "Patient 2", "value": "patient2"},
                                ],
                                placeholder="Please Select",
                                className="ml-dropdown",
                                clearable=False,
                                searchable=False,
                            ),
                            className="ml-dropdown",
                            style={"maxWidth": "320px"},
                        ),
                    ],
                    style={"marginBottom": "22px"},
                ),
                html.Div(
                    [
                        html.Div(
                            [
                                html.Label(
                                    "Diagnosis",
                                    style={
                                        "fontWeight": "600",
                                        "fontSize": "0.88rem",
                                        "color": TEXT_COLOR,
                                        "marginBottom": "8px",
                                        "display": "block",
                                    },
                                ),
                                html.Div(
                                    dcc.Dropdown(
                                        options=[
                                            {"label": "Diagnosis 1", "value": "diagnosis1"},
                                            {"label": "Diagnosis 2", "value": "diagnosis2"},
                                        ],
                                        placeholder="Please Select",
                                        className="ml-dropdown",
                                        clearable=False,
                                        searchable=False,
                                    ),
                                    className="ml-dropdown",
                                ),
                            ],
                            style={"flex": "1", "minWidth": "260px"},
                        ),
                        html.Div(
                            [
                                html.Label(
                                    "Doctor Assigned",
                                    style={
                                        "fontWeight": "600",
                                        "fontSize": "0.88rem",
                                        "color": TEXT_COLOR,
                                        "marginBottom": "8px",
                                        "display": "block",
                                    },
                                ),
                                html.Div(
                                    dcc.Dropdown(
                                        options=[
                                            {"label": "Doctor 1", "value": "doctor1"},
                                            {"label": "Doctor 2", "value": "doctor2"},
                                        ],
                                        placeholder="Please Select",
                                        className="ml-dropdown",
                                        clearable=False,
                                        searchable=False,
                                    ),
                                    className="ml-dropdown",
                                ),
                            ],
                            style={"flex": "1", "minWidth": "260px"},
                        ),
                    ],
                    style={
                        "display": "grid",
                        "gridTemplateColumns": "repeat(auto-fit, minmax(260px, 1fr))",
                        "gap": "24px",
                        "marginBottom": "28px",
                    },
                ),
                html.Div(
                    [
                        html.Label(
                            "Date of Consultation",
                            style={
                                "fontWeight": "600",
                                "fontSize": "0.88rem",
                                "color": TEXT_COLOR,
                                "marginBottom": "10px",
                                "display": "block",
                            },
                        ),
                        dcc.DatePickerSingle(
                            id="date-picker",
                            display_format="MM/DD/YYYY",
                            placeholder="MM/DD/YYYY",
                            className="ml-date-picker",
                            date=datetime.date(2025, 10, 28),
                        ),
                    ],
                    style={"marginBottom": "32px", "maxWidth": "320px"},
                ),
                html.Div(
                    [
                        html.Div(
                            "Tuesday, October 28, 2025",
                            style={
                                "fontWeight": "600",
                                "fontSize": "0.76rem",
                                "color": MUTED_COLOR,
                                "marginBottom": "14px",
                                "textTransform": "uppercase",
                                "letterSpacing": "0.08rem",
                            },
                        ),
                        html.Div(
                            [
                                html.Button(
                                    slot,
                                    className="ml-timeslot ml-timeslot-active" if slot == "10:00 AM" else "ml-timeslot",
                                    style={"border": "none"},
                                )
                                for slot in timeslots
                            ],
                            style={
                                "display": "flex",
                                "flexWrap": "wrap",
                                "gap": "12px",
                                "maxWidth": "480px",
                            },
                        ),
                    ],
                    style={"marginBottom": "36px"},
                ),
                html.Button(
                    "SAVE",
                    style={
                        "padding": "14px 26px",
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
                "maxWidth": "960px",
                "backgroundColor": "#ffffff",
                "borderRadius": "30px",
                "padding": "44px 48px",
                "boxShadow": CARD_SHADOW,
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
        content,
    ]
)


@app.callback(
    dash.dependencies.Output("page-subtitle", "children"),
    [dash.dependencies.Input("url", "pathname"), dash.dependencies.Input("url", "search")],
)
def update_subtitle(pathname, query):
    mode = "Consultation Scheduling"
    detail = ""
    if pathname:
        segments = [seg for seg in pathname.strip("/").split("/") if seg]
        if len(segments) >= 2 and segments[0] == "scheduling":
            tail = segments[1:]
            if tail[0] in {"consultation", "consultations"}:
                if len(tail) >= 2 and tail[1] in {"add", "new"}:
                    mode = "Consultation Scheduling (Add)"
                    if len(tail) >= 3:
                        detail = tail[2]
                elif len(tail) >= 2 and tail[1] in {"edit", "update"}:
                    mode = "Consultation Scheduling (Edit)"
                    if len(tail) >= 3:
                        detail = tail[2]
    if query:
        params = parse_qs(query.lstrip("?"))
        mode_param = params.get("mode")
        if mode_param:
            mode_value = mode_param[0].lower()
            if mode_value == "add":
                mode = "Consultation Scheduling (Add)"
            elif mode_value == "edit":
                mode = "Consultation Scheduling (Edit)"
        if not detail:
            detail = params.get("id", [""])[0]
    base = mode
    if not mode.startswith("Consultation"):
        base = f"Consultation Scheduling ({mode})"
    if detail:
        return f"Scheduling  >  {base} (ID: {detail})"
    return f"Scheduling  >  {base}"


@app.callback(
    dash.dependencies.Output("mode-redirect", "href"),
    [dash.dependencies.Input("url", "pathname"), dash.dependencies.Input("url", "search")],
    prevent_initial_call=True,
)
def enforce_add_mode(pathname, query):
    if not pathname:
        raise PreventUpdate
    segments = [seg for seg in pathname.strip("/").split("/") if seg]
    if not segments or segments[0] != "scheduling":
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







