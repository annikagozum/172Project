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
                            "Invoice",
                            style={
                                "font-family": "Open Sauce",
                                "letter-spacing": "-0.05rem",
                                "margin": "0 0 12px",
                                "color": TEXT_COLOR,
                                "font-size": "40px",
                            },
                        ),
                        html.Small(
                            "Financials  >  Invoice",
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

# Invoice data
invoice_details = {
    "invoice_no": "1126",
    "patient_name": "Patient Name 1",
    "invoice_date": "10/01/2025",
    "due_date": "10/15/2025",
}

clinic_details = {
    "phone": "09988562231",
    "hours": "9 AM - 9 PM",
    "address": "99 Maginhawa St, Teacher's Village East, QC",
    "email": "motionlineph@gmail.com",
}

invoice_items = [
    {
        "date": "10/01/2025",
        "session": "1",
        "service": "Consultation",
        "amount": "50.00",
    },
    {
        "date": "10/01/2025",
        "session": "2",
        "service": "Sports & General Conditioning",
        "amount": "50.00",
    },
    {
        "date": "10/01/2025",
        "session": "3",
        "service": "Lymphatic Drainage Technique",
        "amount": "20.00",
    },
]

invoice_total = sum(float(item["amount"]) for item in invoice_items)

table_header_style = {
    "padding": "14px 20px",
    "textAlign": "left",
    "fontSize": "0.78rem",
    "letterSpacing": "0.04rem",
    "textTransform": "uppercase",
    "color": TEXT_COLOR,
}

table_cell_style = {
    "padding": "16px 20px",
    "fontSize": "0.86rem",
    "borderBottom": f"1px solid {LINE_COLOR}",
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
                                html.Div(
                                    [
                                        html.H2(
                                            "Invoice",
                                            style={
                                                "fontSize": "28px",
                                                "fontWeight": "700",
                                                "color": TEXT_COLOR,
                                                "letterSpacing": "-0.03rem",
                                                "marginBottom": "18px",
                                            },
                                        ),
                                        html.Div(
                                            [
                                                html.Div(
                                                    [
                                                        html.Span(
                                                            "Invoice No.: ",
                                                            style={
                                                                "fontWeight": "600",
                                                                "color": MUTED_COLOR,
                                                            },
                                                        ),
                                                        html.Span(
                                                            invoice_details["invoice_no"],
                                                            style={"fontWeight": "700"},
                                                        ),
                                                    ],
                                                    style={"marginBottom": "6px"},
                                                ),
                                                html.Div(
                                                    [
                                                        html.Span(
                                                            "Patient Name: ",
                                                            style={
                                                                "fontWeight": "600",
                                                                "color": MUTED_COLOR,
                                                            },
                                                        ),
                                                        html.Span(
                                                            invoice_details["patient_name"],
                                                            style={"fontWeight": "700"},
                                                        ),
                                                    ],
                                                ),
                                            ],
                                            style={
                                                "display": "grid",
                                                "gap": "4px",
                                                "fontSize": "0.9rem",
                                            },
                                        ),
                                        html.Div(
                                            [
                                                html.Div(
                                                    [
                                                        html.Span(
                                                            "Invoice Date",
                                                            style={
                                                                "fontWeight": "600",
                                                                "color": MUTED_COLOR,
                                                            },
                                                        ),
                                                        html.Div(invoice_details["invoice_date"]),
                                                    ],
                                                ),
                                                html.Div(
                                                    [
                                                        html.Span(
                                                            "Due Date",
                                                            style={
                                                                "fontWeight": "600",
                                                                "color": MUTED_COLOR,
                                                            },
                                                        ),
                                                        html.Div(invoice_details["due_date"]),
                                                    ],
                                                ),
                                            ],
                                            style={
                                                "display": "flex",
                                                "gap": "24px",
                                                "marginTop": "16px",
                                                "fontSize": "0.85rem",
                                            },
                                        ),
                                    ],
                                    style={"flex": "1"},
                                ),
                                html.Div(
                                    [
                                        html.Div(
                                            [
                                                html.Img(
                                                    src=app.get_asset_url("motionlinne-logo.jpg"),
                                                    style={
                                                        "height": "62px",
                                                        "width": "62px",
                                                        "objectFit": "cover",
                                                        "borderRadius": "50%",
                                                        "boxShadow": "0 12px 30px rgba(23, 36, 51, 0.15)",
                                                    },
                                                ),
                                            ],
                                            style={
                                                "display": "flex",
                                                "justifyContent": "center",
                                                "alignItems": "center",
                                                "marginBottom": "12px",
                                            },
                                        ),
                                        html.Div(
                                            [
                                                html.Div(
                                                    [
                                                        html.Span("Phone: ", style={"fontWeight": "600"}),
                                                        html.Span(clinic_details["phone"]),
                                                    ]
                                                ),
                                                html.Div(
                                                    [
                                                        html.Span("Office Hours: ", style={"fontWeight": "600"}),
                                                        html.Span(clinic_details["hours"]),
                                                    ]
                                                ),
                                                html.Div(
                                                    [
                                                        html.Span("Address: ", style={"fontWeight": "600"}),
                                                        html.Span(clinic_details["address"]),
                                                    ],
                                                    style={"maxWidth": "260px"},
                                                ),
                                                html.Div(
                                                    [
                                                        html.Span("Email: ", style={"fontWeight": "600"}),
                                                        html.Span(clinic_details["email"]),
                                                    ]
                                                ),
                                            ],
                                            style={
                                                "display": "grid",
                                                "gap": "6px",
                                                "fontSize": "0.82rem",
                                                "color": TEXT_COLOR,
                                                "textAlign": "right",
                                            },
                                        ),
                                    ],
                                    style={
                                        "display": "flex",
                                        "flexDirection": "column",
                                        "alignItems": "flex-end",
                                        "gap": "8px",
                                        "minWidth": "220px",
                                    },
                                ),
                            ],
                            style={
                                "display": "flex",
                                "justifyContent": "space-between",
                                "gap": "40px",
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
                                                    html.Th("Date", style=table_header_style),
                                                    html.Th("Session No.", style=table_header_style),
                                                    html.Th("Service", style=table_header_style),
                                                    html.Th(
                                                        "Amount",
                                                        style={**table_header_style, "textAlign": "right"},
                                                    ),
                                                ],
                                                style={
                                                    "background": "rgba(30, 43, 60, 0.04)",
                                                    "borderBottom": f"1px solid {LINE_COLOR}",
                                                },
                                            )
                                        ),
                                        html.Tbody(
                                            [
                                                html.Tr(
                                                    [
                                                        html.Td(item["date"], style=table_cell_style),
                                                        html.Td(item["session"], style=table_cell_style),
                                                        html.Td(item["service"], style=table_cell_style),
                                                        html.Td(
                                                            item["amount"],
                                                            style={
                                                                **table_cell_style,
                                                                "textAlign": "right",
                                                                "fontVariantNumeric": "tabular-nums",
                                                            },
                                                        ),
                                                    ],
                                                )
                                                for item in invoice_items
                                            ]
                                            + [
                                                html.Tr(
                                                    [
                                                        html.Td(
                                                            "Total",
                                                            style={
                                                                **table_cell_style,
                                                                "fontWeight": "700",
                                                                "textAlign": "right",
                                                            },
                                                            colSpan=3,
                                                        ),
                                                        html.Td(
                                                            f"{invoice_total:.2f}",
                                                            style={
                                                                **table_cell_style,
                                                                "textAlign": "right",
                                                                "fontWeight": "700",
                                                            },
                                                        ),
                                                    ],
                                                    style={
                                                        "background": "rgba(30, 43, 60, 0.04)",
                                                    },
                                                )
                                            ]
                                        ),
                                    ],
                                    style={
                                        "width": "100%",
                                        "borderCollapse": "collapse",
                                        "marginTop": "36px",
                                        "backgroundColor": "#ffffff",
                                    },
                                ),
                            ],
                            style={"marginTop": "12px"},
                        ),
                        html.Div(
                            [
                                html.Div(
                                    [
                                        html.Div(
                                            "Payment is due within 14 days.",
                                            style={
                                                "fontSize": "0.82rem",
                                                "color": MUTED_COLOR,
                                            },
                                        ),
                                        html.Div(
                                            "Thank you for choosing Motion-Line!",
                                            style={
                                                "fontSize": "0.85rem",
                                                "fontWeight": "600",
                                                "color": TEXT_COLOR,
                                            },
                                        ),
                                    ],
                                    style={"display": "grid", "gap": "4px"},
                                ),
                                html.Button(
                                    "EXPORT INVOICE",
                                    style={
                                        "padding": "14px 28px",
                                        "backgroundColor": ACTIVE_COLOR,
                                        "color": "#ffffff",
                                        "border": "none",
                                        "borderRadius": "16px",
                                        "fontWeight": "700",
                                        "letterSpacing": "0.08rem",
                                        "boxShadow": "0 18px 34px rgba(255, 149, 89, 0.35)",
                                    },
                                ),
                            ],
                            style={
                                "display": "flex",
                                "justifyContent": "space-between",
                                "alignItems": "center",
                                "gap": "24px",
                                "marginTop": "48px",
                                "flexWrap": "wrap",
                            },
                        ),
                    ],
                    className="ml-card",
                    style={
                        "backgroundColor": "#ffffff",
                        "borderRadius": "28px",
                        "padding": "40px",
                        "boxShadow": CARD_SHADOW,
                    },
                ),
            ],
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







