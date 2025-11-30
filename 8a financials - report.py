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

# Custom CSS for nav styling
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
            .ml-filter-shell {{
                width: 188px;
                border: 1px solid rgba(30, 43, 60, 0.12);
                border-radius: 14px;
                background: #ffffff;
                box-shadow: 0 8px 20px rgba(23, 36, 51, 0.06);
                padding: 4px 12px;
                transition: box-shadow 0.2s ease, border 0.2s ease;
            }}
            .ml-filter-shell:focus-within {{
                box-shadow: 0 16px 32px rgba(255, 149, 89, 0.18);
                border-color: rgba(255, 149, 89, 0.55);
            }}
            .ml-dropdown {{
                width: 100%;
            }}
            .ml-dropdown .Select-control {{
                border: none !important;
                box-shadow: none !important;
                background: transparent !important;
                min-height: 32px;
                padding: 0 !important;
            }}
            .ml-dropdown .Select-placeholder,
            .ml-dropdown .Select-value-label,
            .ml-dropdown .Select-single-value {{
                color: {MUTED_COLOR};
                font-size: 0.8rem;
                letter-spacing: 0.01rem;
                margin-left: 0;
            }}
            .ml-dropdown .Select-menu-outer {{
                border-radius: 12px;
                border: 1px solid rgba(30, 43, 60, 0.12);
                box-shadow: 0 18px 40px rgba(23, 36, 51, 0.08);
            }}
            .ml-dropdown .Select-value {{
                background: transparent !important;
                border: none !important;
                box-shadow: none !important;
                padding-left: 0 !important;
            }}
            .ml-dropdown .Select-value-icon {{
                display: none !important;
            }}
            .ml-dropdown .Select-clear-zone {{
                display: none !important;
            }}
            .ml-dropdown .Select-arrow-zone {{
                padding-right: 2px;
                color: {MUTED_COLOR};
            }}
            .ml-date-shell {{
                width: 256px;
                padding: 0 16px;
            }}
            .ml-date-picker .DateRangePickerInput {{
                border: none !important;
                background: transparent !important;
                display: flex;
                align-items: center;
                justify-content: space-between;
                width: 100%;
            }}
            .ml-date-picker .DateRangePickerInput__withArrow {{
                width: 100%;
            }}
            .ml-date-picker .DateInput {{
                background: transparent;
                width: auto;
                flex: 1;
                margin: 0;
                min-width: 78px;
            }}
            .ml-date-picker .DateInput_input {{
                font-family: {FONT};
                font-size: 0.78rem;
                color: {TEXT_COLOR};
                padding: 6px 0;
                width: 100%;
                text-align: center;
            }}
            .ml-date-picker .DateRangePickerInput_arrow_svg {{
                height: 10px;
                width: 10px;
                color: {MUTED_COLOR};
            }}
            .ml-date-picker .DateRangePickerInput_arrow {{
                display: flex;
                align-items: center;
                padding: 0 4px;
            }}
            .ml-date-picker .DateRangePickerInput_clearDates {{
                display: flex;
                align-items: center;
                justify-content: center;
                padding: 0;
                margin-left: 6px;
            }}
            .ml-date-picker .DateRangePickerInput_clearDates svg {{
                height: 12px;
                width: 12px;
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
                            "Financial Records Report",
                            style={
                                "font-family": "Open Sauce",
                                "letter-spacing": "-0.05rem",
                                "margin": "0 0 12px",
                                "color": TEXT_COLOR,
                                "font-size": "38px",
                            },
                        ),
                        html.Small(
                            "Financials  >  Financial Records Report",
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

# Financial data snapshot
financial_records = [
    {
        "invoice_no": "1125",
        "invoice_date": "10/01/2025",
        "patient_name": "Patient 1",
        "session_no": "1",
        "service": "Consultation",
        "mode": "Cash",
        "status": "Paid",
        "amount": "50.00",
    },
    {
        "invoice_no": "1126",
        "invoice_date": "10/01/2025",
        "patient_name": "Patient 2",
        "session_no": "2",
        "service": "Sports & General Conditioning",
        "mode": "GCash",
        "status": "Paid Partially",
        "amount": "50.00",
    },
    {
        "invoice_no": "1127",
        "invoice_date": "10/01/2025",
        "patient_name": "Patient 3",
        "session_no": "3",
        "service": "Lymphatic Drainage Technique",
        "mode": "Bank Transfer",
        "status": "Unpaid",
        "amount": "20.00",
    },
]

def create_options(values):
    return [{"label": value, "value": value} for value in sorted(values)]


patient_options = create_options({record["patient_name"] for record in financial_records})
service_options = create_options({record["service"] for record in financial_records})
mode_options = create_options({record["mode"] for record in financial_records})
status_options = create_options({record["status"] for record in financial_records})

table_header_cell_style = {
    "padding": "14px 18px",
    "whiteSpace": "nowrap",
    "textAlign": "left",
}

table_cell_style = {
    "padding": "16px 18px",
    "verticalAlign": "middle",
    "fontSize": "0.84rem",
    "color": TEXT_COLOR,
}

# Content
content = html.Div(
    [
        html.Div(
            [
                html.Div(
                    [
                        html.Div(
                            [
                                html.Label(
                                    "Filter by Date",
                                    style={
                                        "fontWeight": "600",
                                        "fontSize": "0.75rem",
                                        "color": MUTED_COLOR,
                                        "marginBottom": "6px",
                                    },
                                ),
                                html.Div(
                                    dcc.DatePickerRange(
                                        start_date="2025-01-12",
                                        end_date="2025-05-15",
                                        display_format="MM/DD/YYYY",
                                        minimum_nights=0,
                                        calendar_orientation="horizontal",
                                        clearable=True,
                                        start_date_placeholder_text="Select start",
                                        end_date_placeholder_text="Select end",
                                        className="ml-date-picker",
                                        style={"width": "100%"},
                                    ),
                                    className="ml-filter-shell ml-date-shell",
                                ),
                            ],
                        ),
                        html.Div(
                            [
                                html.Label(
                                    "Filter by Name",
                                    style={
                                        "fontWeight": "600",
                                        "fontSize": "0.75rem",
                                        "color": MUTED_COLOR,
                                        "marginBottom": "6px",
                                    },
                                ),
                                html.Div(
                                    dcc.Dropdown(
                                        options=patient_options,
                                        placeholder="All patients",
                                        clearable=True,
                                        searchable=False,
                                        className="ml-dropdown",
                                        style={"width": "100%"},
                                    ),
                                    className="ml-filter-shell",
                                ),
                            ]
                        ),
                        html.Div(
                            [
                                html.Label(
                                    "Filter by Service",
                                    style={
                                        "fontWeight": "600",
                                        "fontSize": "0.75rem",
                                        "color": MUTED_COLOR,
                                        "marginBottom": "6px",
                                    },
                                ),
                                html.Div(
                                    dcc.Dropdown(
                                        options=service_options,
                                        placeholder="All services",
                                        clearable=True,
                                        searchable=False,
                                        className="ml-dropdown",
                                        style={"width": "100%"},
                                    ),
                                    className="ml-filter-shell",
                                ),
                            ]
                        ),
                        html.Div(
                            [
                                html.Label(
                                    "Filter by Mode of Payment",
                                    style={
                                        "fontWeight": "600",
                                        "fontSize": "0.75rem",
                                        "color": MUTED_COLOR,
                                        "marginBottom": "6px",
                                    },
                                ),
                                html.Div(
                                    dcc.Dropdown(
                                        options=mode_options,
                                        placeholder="All payment methods",
                                        clearable=True,
                                        searchable=False,
                                        className="ml-dropdown",
                                        style={"width": "100%"},
                                    ),
                                    className="ml-filter-shell",
                                ),
                            ]
                        ),
                        html.Div(
                            [
                                html.Label(
                                    "Filter by Status",
                                    style={
                                        "fontWeight": "600",
                                        "fontSize": "0.75rem",
                                        "color": MUTED_COLOR,
                                        "marginBottom": "6px",
                                    },
                                ),
                                html.Div(
                                    dcc.Dropdown(
                                        options=status_options,
                                        placeholder="All statuses",
                                        clearable=True,
                                        searchable=False,
                                        className="ml-dropdown",
                                        style={"width": "100%"},
                                    ),
                                    className="ml-filter-shell",
                                ),
                            ]
                        ),
                        html.Button(
                            "FILTER",
                            style={
                                "height": "44px",
                                "padding": "0 22px",
                                "border": "none",
                                "borderRadius": "14px",
                                "backgroundColor": ACTIVE_COLOR,
                                "color": "#ffffff",
                                "fontWeight": "700",
                                "letterSpacing": "0.08rem",
                                "boxShadow": "0 14px 30px rgba(255, 149, 89, 0.35)",
                                "marginTop": "18px",
                            },
                        ),
                    ],
                    style={
                        "display": "flex",
                        "alignItems": "flex-end",
                        "gap": "16px",
                        "flexWrap": "wrap",
                    },
                ),
                html.Div(
                    [
                        html.Table(
                            [
                                html.Thead(
                                    html.Tr(
                                        [
                                            html.Th("Invoice No.", style=table_header_cell_style),
                                            html.Th("Invoice Date", style=table_header_cell_style),
                                            html.Th("Patient Name", style=table_header_cell_style),
                                            html.Th("Session No.", style=table_header_cell_style),
                                            html.Th("Services", style=table_header_cell_style),
                                            html.Th("Mode of Payment", style=table_header_cell_style),
                                            html.Th("Status", style=table_header_cell_style),
                                            html.Th(
                                                "Amount",
                                                style={**table_header_cell_style, "textAlign": "right"},
                                            ),
                                        ],
                                        style={
                                            "background": "rgba(30, 43, 60, 0.04)",
                                            "color": TEXT_COLOR,
                                            "fontSize": "0.8rem",
                                            "fontWeight": "700",
                                            "textTransform": "uppercase",
                                            "letterSpacing": "0.04rem",
                                        },
                                    )
                                ),
                                html.Tbody(
                                    [
                                        html.Tr(
                                            [
                                                html.Td(
                                                    record["invoice_no"],
                                                    style={
                                                        **table_cell_style,
                                                        "color": ACTIVE_COLOR,
                                                        "fontWeight": "700",
                                                    },
                                                ),
                                                html.Td(
                                                    record["invoice_date"],
                                                    style=table_cell_style,
                                                ),
                                                html.Td(
                                                    record["patient_name"],
                                                    style=table_cell_style,
                                                ),
                                                html.Td(
                                                    record["session_no"],
                                                    style=table_cell_style,
                                                ),
                                                html.Td(
                                                    record["service"],
                                                    style=table_cell_style,
                                                ),
                                                html.Td(
                                                    record["mode"],
                                                    style=table_cell_style,
                                                ),
                                                html.Td(
                                                    record["status"],
                                                    style={
                                                        **table_cell_style,
                                                        "fontWeight": "600",
                                                        "color": (
                                                            "#3aa272"
                                                            if "Paid" in record["status"]
                                                            else ACTIVE_COLOR
                                                            if record["status"] == "Unpaid"
                                                            else "#f2a65a"
                                                        ),
                                                    },
                                                ),
                                                html.Td(
                                                    record["amount"],
                                                    style={
                                                        **table_cell_style,
                                                        "textAlign": "right",
                                                        "fontVariantNumeric": "tabular-nums",
                                                    },
                                                ),
                                            ],
                                            style={
                                                "borderBottom": f"1px solid {LINE_COLOR}",
                                                "backgroundColor": "#ffffff",
                                                "transition": "background 0.2s ease",
                                            },
                                        )
                                        for record in financial_records
                                    ]
                                ),
                            ],
                            style={
                                "width": "100%",
                                "borderCollapse": "collapse",
                                "marginTop": "32px",
                            },
                        ),
                        html.Div(
                            [
                                html.Div(
                                    [
                                        html.Div(
                                            "Total",
                                            style={"color": MUTED_COLOR, "fontWeight": "600"},
                                        ),
                                        html.Div(
                                            "Paid Amount",
                                            style={"color": MUTED_COLOR, "fontWeight": "600"},
                                        ),
                                        html.Div(
                                            "Outstanding Balance",
                                            style={"color": MUTED_COLOR, "fontWeight": "600"},
                                        ),
                                    ],
                                    style={"display": "flex", "flexDirection": "column", "gap": "6px"},
                                ),
                                html.Div(
                                    [
                                        html.Div(
                                            "120.00",
                                            style={"color": TEXT_COLOR, "fontWeight": "700"},
                                        ),
                                        html.Div(
                                            "75.00",
                                            style={"color": TEXT_COLOR, "fontWeight": "700"},
                                        ),
                                        html.Div(
                                            "45.00",
                                            style={"color": ACTIVE_COLOR, "fontWeight": "700"},
                                        ),
                                    ],
                                    style={
                                        "display": "flex",
                                        "flexDirection": "column",
                                        "gap": "6px",
                                        "textAlign": "right",
                                        "minWidth": "90px",
                                    },
                                ),
                            ],
                            style={
                                "display": "flex",
                                "justifyContent": "flex-end",
                                "gap": "24px",
                                "marginTop": "24px",
                                "paddingTop": "18px",
                                "borderTop": f"1px solid {LINE_COLOR}",
                            },
                        ),
                    ],
                    style={
                        "marginTop": "40px",
                        "overflowX": "auto",
                    },
                ),
                html.Div(
                    [
                        html.Button(
                            "EXPORT REPORT",
                            style={
                                "padding": "14px 26px",
                                "backgroundColor": "#1d2433",
                                "color": "#ffffff",
                                "border": "none",
                                "borderRadius": "14px",
                                "fontWeight": "700",
                                "letterSpacing": "0.08rem",
                                "boxShadow": "0 14px 30px rgba(29, 36, 51, 0.2)",
                            },
                        ),
                        html.Div(
                            [
                                html.Span(
                                    "Previous",
                                    style={
                                        "color": MUTED_COLOR,
                                        "padding": "6px 12px",
                                        "borderRadius": "10px",
                                    },
                                ),
                                html.Span(
                                    "1",
                                    style={
                                        "color": "#ffffff",
                                        "backgroundColor": ACTIVE_COLOR,
                                        "padding": "6px 12px",
                                        "borderRadius": "10px",
                                        "fontWeight": "700",
                                    },
                                ),
                                html.Span(
                                    "2",
                                    style={
                                        "color": MUTED_COLOR,
                                        "padding": "6px 12px",
                                        "borderRadius": "10px",
                                    },
                                ),
                                html.Span(
                                    "3",
                                    style={
                                        "color": MUTED_COLOR,
                                        "padding": "6px 12px",
                                        "borderRadius": "10px",
                                    },
                                ),
                                html.Span("...", style={"color": MUTED_COLOR, "padding": "6px 12px"}),
                                html.Span(
                                    "15",
                                    style={
                                        "color": MUTED_COLOR,
                                        "padding": "6px 12px",
                                        "borderRadius": "10px",
                                    },
                                ),
                                html.Span(
                                    "Next",
                                    style={
                                        "color": MUTED_COLOR,
                                        "padding": "6px 12px",
                                        "borderRadius": "10px",
                                    },
                                ),
                            ],
                            style={
                                "display": "flex",
                                "alignItems": "center",
                                "gap": "8px",
                                "marginTop": "12px",
                            },
                        ),
                    ],
                    style={
                        "display": "flex",
                        "justifyContent": "space-between",
                        "alignItems": "center",
                        "marginTop": "48px",
                        "flexWrap": "wrap",
                        "gap": "18px",
                    },
                ),
            ],
            className="ml-card",
            style={
                "maxWidth": "1100px",
                "padding": "36px 40px 48px",
                "backgroundColor": "#ffffff",
                "borderRadius": "28px",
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







