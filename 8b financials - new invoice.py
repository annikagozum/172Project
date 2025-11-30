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
            }}
            .ml-input:focus {{
                outline: none;
                border-color: rgba(255, 149, 89, 0.6);
                box-shadow: 0 16px 34px rgba(255, 149, 89, 0.18);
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
                            "New Invoice",
                            id="page-title",
                            style={
                                "font-family": "Open Sauce",
                                "letter-spacing": "-0.05rem",
                                "margin": "0 0 12px",
                                "color": TEXT_COLOR,
                                "font-size": "40px",
                            },
                        ),
                        html.Small(
                            "Financials  >  New Invoice",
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

invoice_rows = [
    {"date": "10/01/2025", "session": "1", "service": "Consultation", "amount": "50.00"},
    {"date": "10/01/2025", "session": "2", "service": "Sports & General Conditioning", "amount": "50.00"},
    {"date": "10/01/2025", "session": "3", "service": "Lymphatic Drainage Technique", "amount": "20.00"},
]

totals = {
    "total": "120.00",
    "paid": "75.00",
    "outstanding": "45.00",
}


def labeled_input(label, placeholder="", input_type="text"):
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
        ],
        style={"minWidth": "220px", "flex": "1"},
    )


# Content
content = html.Div(
    [
        html.Div(
            [
                html.Label(
                    "Invoice No.",
                    style={
                        "fontWeight": "600",
                        "fontSize": "0.88rem",
                        "color": TEXT_COLOR,
                        "marginBottom": "8px",
                        "display": "block",
                    },
                ),
                html.Div(
                    html.Div(
                        dcc.Dropdown(
                            options=[{"label": "1125", "value": "1125"}, {"label": "1126", "value": "1126"}],
                            placeholder="Please Select",
                            className="ml-dropdown",
                            clearable=False,
                            searchable=False,
                        ),
                        className="ml-dropdown",
                        style={"maxWidth": "260px", "marginBottom": "26px"},
                    ),
                ),
                html.Div(
                    [
                        labeled_input("Date of Payment", "MM/DD/YYYY"),
                        html.Div(
                            [
                                html.Label(
                                    "Payment Method",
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
                                            {"label": "Cash", "value": "cash"},
                                            {"label": "GCash", "value": "gcash"},
                                            {"label": "Bank Transfer", "value": "bank_transfer"},
                                        ],
                                        placeholder="Please Select",
                                        className="ml-dropdown",
                                        clearable=False,
                                        searchable=False,
                                    ),
                                    className="ml-dropdown",
                                    style={"width": "100%"},
                                ),
                            ],
                            style={"minWidth": "220px", "flex": "1"},
                        ),
                        labeled_input("Payment Amount", "ex. 100.00"),
                    ],
                    style={
                        "display": "grid",
                        "gridTemplateColumns": "repeat(auto-fit, minmax(220px, 1fr))",
                        "gap": "24px",
                        "marginBottom": "32px",
                    },
                ),
                html.Div(
                    [
                        html.Div(
                            [
                                html.Span("Patient Name: ", style={"fontWeight": "600", "color": TEXT_COLOR}),
                                html.Span("Patient Name 1", style={"color": TEXT_COLOR}),
                            ],
                            style={"fontSize": "0.95rem", "marginBottom": "16px"},
                        ),
                        html.Table(
                            [
                                html.Thead(
                                    html.Tr(
                                        [
                                            html.Th("Date", style={"padding": "16px 18px", "textAlign": "left"}),
                                            html.Th("Session No.", style={"padding": "16px 18px", "textAlign": "left"}),
                                            html.Th("Service", style={"padding": "16px 18px", "textAlign": "left"}),
                                            html.Th(
                                                "Amount",
                                                style={"textAlign": "right", "padding": "16px 18px"},
                                            ),
                                        ],
                                        style={
                                            "background": "rgba(30, 43, 60, 0.05)",
                                            "textTransform": "uppercase",
                                            "letterSpacing": "0.05rem",
                                            "fontSize": "0.78rem",
                                            "color": TEXT_COLOR,
                                        },
                                    )
                                ),
                                html.Tbody(
                                    [
                                        html.Tr(
                                            [
                                                html.Td(row["date"], style={"padding": "16px 18px"}),
                                                html.Td(row["session"], style={"padding": "16px 18px"}),
                                                html.Td(row["service"], style={"padding": "16px 18px"}),
                                                html.Td(
                                                    row["amount"],
                                                    style={"textAlign": "right", "padding": "16px 18px"},
                                                ),
                                            ],
                                            style={
                                                "borderBottom": f"1px solid {LINE_COLOR}",
                                                "color": TEXT_COLOR,
                                            },
                                        )
                                        for row in invoice_rows
                                    ]
                                ),
                            ],
                            style={
                                "width": "100%",
                                "borderCollapse": "collapse",
                                "backgroundColor": "#ffffff",
                                "boxShadow": CARD_SHADOW,
                                "borderRadius": "24px",
                                "overflow": "hidden",
                            },
                        ),
                        html.Div(
                            [
                                html.Div(
                                    [
                                        html.Div("Total", style={"color": MUTED_COLOR, "fontWeight": "600"}),
                                        html.Div("Paid Amount", style={"color": MUTED_COLOR, "fontWeight": "600"}),
                                        html.Div("Outstanding Balance", style={"color": MUTED_COLOR, "fontWeight": "600"}),
                                    ],
                                ),
                                html.Div(
                                    [
                                        html.Div(totals["total"], style={"fontWeight": "700", "textAlign": "right"}),
                                        html.Div(totals["paid"], style={"fontWeight": "700", "textAlign": "right"}),
                                        html.Div(
                                            totals["outstanding"],
                                            style={"fontWeight": "700", "textAlign": "right", "color": ACTIVE_COLOR},
                                        ),
                                    ],
                                ),
                            ],
                            style={
                                "display": "flex",
                                "justifyContent": "space-between",
                                "marginTop": "22px",
                                "padding": "0 4px",
                                "gap": "48px",
                            },
                        ),
                    ],
                    style={"marginBottom": "40px"},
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
    [
        dash.dependencies.Output("page-title", "children"),
        dash.dependencies.Output("page-subtitle", "children"),
    ],
    [dash.dependencies.Input("url", "pathname"), dash.dependencies.Input("url", "search")],
)
def update_header(pathname, query):
    mode = "New"
    record_id = ""
    if pathname:
        segments = [seg for seg in pathname.strip("/").split("/") if seg]
        if segments and segments[0] == "financials":
            rest = segments[1:]
            if rest:
                head = rest[0]
                tail = rest[1:]
                if head in {"invoices", "invoice"} and tail:
                    action = tail[0]
                    tail = tail[1:]
                else:
                    action = head
                if action in {"new-invoice", "add-invoice", "new", "add"}:
                    mode = "New"
                    if tail:
                        record_id = tail[0]
                elif action in {"edit-invoice", "update-invoice", "edit", "update"}:
                    mode = "Edit"
                    if tail:
                        record_id = tail[0]
    if query:
        params = parse_qs(query.lstrip("?"))
        if not record_id:
            record_id = params.get("id", [""])[0]
        if "mode" in params:
            mode = params["mode"][0].capitalize()
    title = f"{mode} Invoice"
    subtitle = f"Financials  >  {mode} Invoice"
    if record_id:
        subtitle = f"{subtitle} (ID: {record_id})"
    return title, subtitle


@app.callback(
    dash.dependencies.Output("mode-redirect", "href"),
    [dash.dependencies.Input("url", "pathname"), dash.dependencies.Input("url", "search")],
    prevent_initial_call=True,
)
def enforce_add_mode(pathname, query):
    if not pathname:
        raise PreventUpdate
    segments = [seg for seg in pathname.strip("/").split("/") if seg]
    if not segments or segments[0] != "financials":
        raise PreventUpdate
    query_dict = parse_qs(query.lstrip("?")) if query else {}
    current_mode = query_dict.get("mode", [""])[0].lower()
    if current_mode == "add":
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







