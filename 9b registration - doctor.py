import dash
from dash import html, dcc
import dash_bootstrap_components as dbc
from dash.dependencies import Input, Output
import webbrowser, threading, datetime

# Initialize
app = dash.Dash(__name__, external_stylesheets=[dbc.themes.BOOTSTRAP])
app.title = "Motion-Line"

# Colors & Font
TEXT_COLOR = "#1d2433"
MUTED_COLOR = "#8996a8"
PLACEHOLDER_COLOR = "#b7c1cf"
LINE_COLOR = "rgba(23, 36, 51, 0.08)"
ACTIVE_COLOR = "#ff9559"
FONT = "Canva Sans"
USER_NAME = "User Name"
USER_ROLE = "Administrator"
HERO_GRADIENT = "radial-gradient(140% 140% at 20% 0%, #fdeaca 0%, #e6f7e8 100%)"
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
                            "Registration",
                            style={
                                "font-family": "Open Sauce",
                                "letter-spacing": "-0.06rem",
                                "margin": "0",
                                "color": TEXT_COLOR,
                                "font-size": "38px",
                            },
                        ),
                        html.Small(
                            "Registration     >     Doctor",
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
                # Row 1: Full Name (First, Middle, Last)
                html.Div(
                    [
                        html.Div([
                            html.Label("Full Name"),
                            html.Div(
                                [
                                    dcc.Input(type="text", placeholder="First Name",
                                              style={"width": "100%", "padding": "8px", "border": "1px solid #ccc",
                                                     "border-radius": "4px"}),
                                    dcc.Input(type="text", placeholder="Middle Name",
                                              style={"width": "100%", "padding": "8px", "border": "1px solid #ccc",
                                                     "border-radius": "4px"}),
                                    dcc.Input(type="text", placeholder="Last Name",
                                              style={"width": "100%", "padding": "8px", "border": "1px solid #ccc",
                                                     "border-radius": "4px"}),
                                ],
                                style={"display": "flex", "gap": "20px", "margin-bottom": "30px"},
                            ),
                        ])
                    ],
                ),
                
                # Row 2: Username
                html.Div(
                    [
                        html.Div([
                            html.Label("Username", style={"margin-bottom": "5px"}),
                            dcc.Input(type="text", placeholder="jsdelacruz",
                                      style={"width": "100%", "padding": "8px", "border": "1px solid #ccc",
                                             "border-radius": "4px", "maxWidth": "273px"}),
                        ], style={"flex": "1"})
                    ],
                    style={"display": "flex", "gap": "20px"},
                ),

                # Row 2.1: Note
                html.Div(
                    [
                        html.Small("1st letter of First Name, 1st letter of Middle Name, Last Name",
                                       style={"color": LINE_COLOR, "font-size": "10px"}),
                    ],
                    style={"margin-top": "4px", "margin-bottom": "30px"},
                ),
                
                # Row 3: Date of Birth and Specialization
                html.Div(
                    [
                        # Date of Birth
                        html.Div(
                            [
                                html.Label("Date of Birth"),
                                dcc.Input(
                                    id="date-input",
                                    type="date",
                                    value=datetime.date.today().strftime("%Y-%m-%d"),
                                    style={
                                        "width": "273px",
                                        "padding": "8px",
                                        "border": f"1px solid {PLACEHOLDER_COLOR}",
                                        "border-radius": "4px",
                                        "color": TEXT_COLOR,
                                    },
                                ),
                            ],
                            style={"flex": "1"},
                        ),

                        # Specialization
                        html.Div(
                            [
                                html.Label("Specialization", style={"margin-bottom": "5px"}),
                                dcc.Input(
                                    type="text",
                                    placeholder="Enter Specialization",
                                    style={
                                        "width": "273px",
                                        "padding": "8px",
                                        "border": "1px solid #ccc",
                                        "border-radius": "4px",
                                    },
                                ),
                            ],
                            style={"flex": "1"},
                        ),
                    ],
                    style={"display": "flex", "margin-bottom": "30px", "width": "620px"},
                ),

                # Row 4: Phone No & Email
                html.Div(
                    [
                        # Phone No
                        html.Div(
                            [
                                html.Label("Phone Number"),
                                dcc.Input(
                                    type="text",
                                    placeholder="09** *** ****",
                                    style={
                                        "width": "273px",
                                        "padding": "8px",
                                        "border": f"1px solid {PLACEHOLDER_COLOR}",
                                        "border-radius": "4px",
                                        "color": TEXT_COLOR,
                                    },
                                ),
                            ],
                            style={"flex": "1"},
                        ),

                        # Email
                        html.Div(
                            [
                                html.Label("Email", style={"margin-bottom": "5px"}),
                                dcc.Input(
                                    type="text",
                                    placeholder="ex: jsdelacruz@gmail.com",
                                    style={
                                        "width": "273px",
                                        "padding": "8px",
                                        "border": "1px solid #ccc",
                                        "border-radius": "4px",
                                    },
                                ),
                            ],
                            style={"flex": "1"},
                        ),
                    ],
                    style={"display": "flex", "margin-bottom": "30px", "width": "620px"},
                ),
                
                
                # Row 5: Consultation & Session Fee Percentage
                html.Div(
                    [
                        # Consultation Fee %
                        html.Div(
                            [
                                html.Label("Consultation Fee Percentage"),
                                dcc.Input(
                                    type="number",
                                    placeholder="**%",
                                    style={
                                        "width": "273px",
                                        "padding": "8px",
                                        "border": f"1px solid {PLACEHOLDER_COLOR}",
                                        "border-radius": "4px",
                                        "color": TEXT_COLOR,
                                    },
                                ),
                            ],
                            style={"flex": "1"},
                        ),

                        # Session Fee %
                        html.Div(
                            [
                                html.Label("Session Fee Percentage", style={"margin-bottom": "5px"}),
                                dcc.Input(
                                    type="text",
                                    placeholder="**%",
                                    style={
                                        "width": "273px",
                                        "padding": "8px",
                                        "border": "1px solid #ccc",
                                        "border-radius": "4px",
                                    },
                                ),
                            ],
                            style={"flex": "1"},
                        ),
                    ],
                    style={"display": "flex", "margin-bottom": "50px", "width": "620px"},
                ),

                # Save button
                html.Button(
                    "SAVE",
                    className="ml-save-btn",
                    style={"marginTop": "12px"},
                ),
            ],
            className="ml-card",
            style={"maxWidth": "960px", "padding": "36px 40px"},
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


# Callbacks
@app.callback(
    [
        Output("date-input", "style"),
        Output("time-start-input", "style"),
        Output("time-end-input", "style"),
        Output("doctor-dropdown", "style"),
        Output("pt-dropdown", "style"),
        Output("patient-dropdown", "style"),
        Output("treatment-dropdown", "style"),
    ],
    [
        Input("date-input", "value"),
        Input("time-start-input", "value"),
        Input("time-end-input", "value"),
        Input("doctor-dropdown", "value"),
        Input("pt-dropdown", "value"),
        Input("patient-dropdown", "value"),
        Input("treatment-dropdown", "value"),
    ],
)
def update_field_colors(date, start, end, doctor, pt, patient, treatment):
    base_border = "rgba(30, 43, 60, 0.12)"
    active_border = "rgba(255, 149, 89, 0.7)"

    def style_for(value):
        return {
            "width": "100%",
            "padding": "12px 16px",
            "border": f"1px solid {active_border if value else base_border}",
            "border-radius": "14px",
            "backgroundColor": "#ffffff",
            "boxShadow": "0 12px 30px rgba(23, 36, 51, 0.05)",
            "color": TEXT_COLOR if value else PLACEHOLDER_COLOR,
            "transition": "border 0.2s ease, box-shadow 0.2s ease",
        }

    return [
        style_for(date),
        style_for(start),
        style_for(end),
        style_for(doctor),
        style_for(pt),
        style_for(patient),
        style_for(treatment),
    ]

# Run App
if __name__ == "__main__":
    port = 8050
    url = f"http://127.0.0.1:{port}"

    def open_browser():
        webbrowser.open_new_tab(url)

    threading.Timer(1, open_browser).start()
    app.run(debug=False, port=port, use_reloader=False)







