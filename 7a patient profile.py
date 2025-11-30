import dash
from dash import html, dcc
import dash_bootstrap_components as dbc
import webbrowser
import threading
from urllib.parse import parse_qs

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
            .ml-avatar {{
                width: 72px;
                height: 72px;
                border-radius: 50%;
                background: #7fc977;
                display: inline-flex;
                align-items: center;
                justify-content: center;
                color: #ffffff;
                font-size: 1.6rem;
                font-weight: 700;
                box-shadow: 0 16px 30px rgba(23, 36, 51, 0.15);
            }}
            .ml-card-section {{
                background-color: #ffffff;
                border-radius: 26px;
                padding: 32px 36px;
                box-shadow: {CARD_SHADOW};
                margin-bottom: 28px;
            }}
            .ml-chip {{
                display: inline-flex;
                align-items: center;
                padding: 6px 18px;
                border-radius: 999px;
                font-weight: 600;
                font-size: 0.78rem;
                letter-spacing: 0.04rem;
            }}
            .ml-chip-active {{
                background: rgba(99, 176, 113, 0.16);
                color: #2e7d32;
            }}
            .ml-diagnosis-pill {{
                background: #f5f7fb;
                border-radius: 18px;
                padding: 18px 22px;
                display: flex;
                align-items: center;
                gap: 18px;
                box-shadow: inset 0 0 0 1px rgba(23, 36, 51, 0.06);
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
                            "Patient List Page  >  Patient Profile",
                            id="profile-subtitle",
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

patient_info = {
    "name": "Juan dela Cruz",
    "status": "Active",
    "birthday": "Jan 1, 2000",
    "contact": "09123456789",
    "email": "juandelacruz@gmail.com",
    "emergency_contact": "Juana dela Cruz",
    "emergency_phone": "09234567891",
    "emergency_email": "juanadelacruz@gmail.com",
}

diagnoses = [
    {"title": "Rotator Cuff Tear", "date": "Date of Injury: 11/12/2025"},
    {"title": "Wrist Fracture", "date": "Date of Injury: 8/24/2024"},
]

treatment_plan = [
    {
        "date": "September 9, 2025",
        "treatments": "Treatment 1, Treatment 2",
        "file": "https://drive.google.com/file/d/1uqHFFGKpNp-4uq1MexjKPHy78XRDZPb0/view?usp=drive_link",
    }
]

sessions = {
    "total": 4,
    "remaining": 2,
}

progress_report = [
    {
        "session": 2,
        "date": "September 19, 2025",
        "assigned": "Physical Therapist 1",
        "file": "https://drive.google.com/file/d/1uqHFFGKpNp-4uq1MexjKPHy78XRDZPb0/view?usp=drive_link",
    },
    {
        "session": 1,
        "date": "September 12, 2025",
        "assigned": "Physical Therapist 3",
        "file": "https://docs.google.com/document/d/1Y_cyymtpdtXPbyZJKGZlKhITxeiIGDY/edit?usp=drive_link&ouid=108848490703492557058&r",
    },
]

patient_files = [
    {
        "type": "X-Ray Results",
        "date": "September 9, 2025",
        "file": "https://drive.google.com/file/d/1uqHFFGKpNp-4uq1MexjKPHy78XRDZPb0/view?usp=drive_link",
    },
    {
        "type": "Medical Certificate",
        "date": "September 10, 2025",
        "file": "https://docs.google.com/document/d/1Y_cyymtpdtXPbyZJKGZlKhITxeiIGDY/edit?usp=drive_link&ouid=108848490703492557058&r",
    },
]

# Content
content = html.Div(
    [
        html.Div(
            [
                # Patient overview
                html.Div(
                    [
                        html.Div(
                            [
                                html.Div(
                                    [
                                        html.Div(patient_info["name"][0], className="ml-avatar"),
                                        html.Div(
                                            [
                                                html.H2(
                                                    patient_info["name"],
                                                    style={
                                                        "margin": "0",
                                                        "color": TEXT_COLOR,
                                                        "fontSize": "1.6rem",
                                                    },
                                                ),
                                                html.Div(
                                                    f"Status: {patient_info['status']}",
                                                    style={
                                                        "color": MUTED_COLOR,
                                                        "fontSize": "0.9rem",
                                                    },
                                                ),
                                            ],
                                            style={"display": "flex", "flexDirection": "column", "gap": "6px"},
                                        ),
                                    ],
                                    style={"display": "flex", "alignItems": "center", "gap": "22px"},
                                ),
                                html.Button(
                                    "Tag as Inactive",
                                    style={
                                        "padding": "12px 22px",
                                        "backgroundColor": "rgba(23, 36, 51, 0.08)",
                                        "color": TEXT_COLOR,
                                        "border": "none",
                                        "borderRadius": "14px",
                                        "fontWeight": "600",
                                        "letterSpacing": "0.02rem",
                                    },
                                ),
                            ],
                            style={
                                "display": "flex",
                                "justifyContent": "space-between",
                                "alignItems": "center",
                                "gap": "32px",
                                "flexWrap": "wrap",
                            },
                        ),
                        html.Div(
                            style={"height": "1px", "background": LINE_COLOR, "margin": "24px 0"},
                        ),
                        html.Div(
                            [
                                html.Div(
                                    [
                                        html.Div(
                                            [
                                                html.Div("Birthday", style={"color": MUTED_COLOR, "fontWeight": "600"}),
                                                html.Div(patient_info["birthday"]),
                                            ],
                                            style={"display": "grid", "gap": "4px"},
                                        ),
                                        html.Div(
                                            [
                                                html.Div("Contact No.", style={"color": MUTED_COLOR, "fontWeight": "600"}),
                                                html.Div(patient_info["contact"]),
                                            ],
                                            style={"display": "grid", "gap": "4px"},
                                        ),
                                        html.Div(
                                            [
                                                html.Div("Email", style={"color": MUTED_COLOR, "fontWeight": "600"}),
                                                html.Div(patient_info["email"]),
                                            ],
                                            style={"display": "grid", "gap": "4px"},
                                        ),
                                    ],
                                    style={"display": "grid", "gap": "12px"},
                                ),
                                html.Div(
                                    [
                                        html.Div(
                                            [
                                                html.Div("Emergency Contact", style={"color": MUTED_COLOR, "fontWeight": "600"}),
                                                html.Div(patient_info["emergency_contact"]),
                                            ],
                                            style={"display": "grid", "gap": "4px"},
                                        ),
                                        html.Div(
                                            [
                                                html.Div("Emergency Contact No.", style={"color": MUTED_COLOR, "fontWeight": "600"}),
                                                html.Div(patient_info["emergency_phone"]),
                                            ],
                                            style={"display": "grid", "gap": "4px"},
                                        ),
                                        html.Div(
                                            [
                                                html.Div("Emergency Contact Email", style={"color": MUTED_COLOR, "fontWeight": "600"}),
                                                html.Div(patient_info["emergency_email"]),
                                            ],
                                            style={"display": "grid", "gap": "4px"},
                                        ),
                                    ],
                                    style={"display": "grid", "gap": "12px"},
                                ),
                                html.Button(
                                    "Edit Details",
                                    style={
                                        "padding": "12px 24px",
                                        "backgroundColor": "rgba(23, 36, 51, 0.08)",
                                        "color": TEXT_COLOR,
                                        "border": "none",
                                        "borderRadius": "14px",
                                        "fontWeight": "600",
                                        "letterSpacing": "0.02rem",
                                        "height": "fit-content",
                                    },
                                ),
                            ],
                            style={
                                "display": "grid",
                                "gridTemplateColumns": "repeat(auto-fit, minmax(220px, 1fr))",
                                "gap": "32px",
                                "alignItems": "flex-start",
                            },
                        ),
                    ],
                    className="ml-card-section",
                ),
                # Diagnoses
                html.Div(
                    [
                        html.Div(
                            [
                                html.H3(
                                    "Patient Diagnosis",
                                    style={"margin": "0", "color": TEXT_COLOR, "fontSize": "1.3rem"},
                                ),
                                html.Button(
                                    "Add Diagnosis",
                                    style={
                                        "padding": "12px 24px",
                                        "backgroundColor": "rgba(23, 36, 51, 0.08)",
                                        "color": TEXT_COLOR,
                                        "border": "none",
                                        "borderRadius": "14px",
                                        "fontWeight": "600",
                                        "letterSpacing": "0.02rem",
                                    },
                                ),
                            ],
                            style={
                                "display": "flex",
                                "justifyContent": "space-between",
                                "alignItems": "center",
                                "marginBottom": "24px",
                                "gap": "24px",
                                "flexWrap": "wrap",
                            },
                        ),
                        html.Div(
                            [
                                html.Div(
                                    [
                                        html.Div(
                                            style={
                                                "width": "42px",
                                                "height": "42px",
                                                "background": "rgba(23, 36, 51, 0.12)",
                                                "borderRadius": "50%",
                                            }
                                        ),
                                        html.Div(
                                            [
                                                html.Div(d["title"], style={"fontWeight": "600", "color": TEXT_COLOR}),
                                                html.Div(d["date"], style={"color": MUTED_COLOR}),
                                            ],
                                        ),
                                    ],
                                    className="ml-diagnosis-pill",
                                )
                                for d in diagnoses
                            ],
                            style={
                                "display": "grid",
                                "gridTemplateColumns": "repeat(auto-fit, minmax(260px, 1fr))",
                                "gap": "18px",
                            },
                        ),
                    ],
                    className="ml-card-section",
                ),
                # Treatment plan
                html.Div(
                    [
                        html.Div(
                            [
                                html.H3(
                                    "Treatment Plan",
                                    style={"margin": "0", "color": TEXT_COLOR, "fontSize": "1.3rem"},
                                ),
                                html.Div(
                                    [
                                        html.Button(
                                            "Add Files",
                                            style={
                                                "padding": "12px 20px",
                                                "backgroundColor": "rgba(23, 36, 51, 0.08)",
                                                "color": TEXT_COLOR,
                                                "border": "none",
                                                "borderRadius": "14px",
                                                "fontWeight": "600",
                                                "letterSpacing": "0.02rem",
                                            },
                                        ),
                                        html.Button(
                                            "See More",
                                            style={
                                                "padding": "12px 20px",
                                                "backgroundColor": "rgba(23, 36, 51, 0.12)",
                                                "color": TEXT_COLOR,
                                                "border": "none",
                                                "borderRadius": "14px",
                                                "fontWeight": "600",
                                                "letterSpacing": "0.02rem",
                                            },
                                        ),
                                    ],
                                    style={"display": "flex", "gap": "12px"},
                                ),
                            ],
                            style={
                                "display": "flex",
                                "justifyContent": "space-between",
                                "alignItems": "center",
                                "marginBottom": "22px",
                                "flexWrap": "wrap",
                                "gap": "18px",
                            },
                        ),
                        html.Table(
                            [
                                html.Thead(
                                    html.Tr(
                                        [
                                            html.Th("Date", style={"padding": "12px 16px", "textAlign": "left"}),
                                            html.Th("Treatments", style={"padding": "12px 16px", "textAlign": "left"}),
                                            html.Th("File Link", style={"padding": "12px 16px", "textAlign": "left"}),
                                        ],
                                        style={
                                            "background": ACTIVE_COLOR,
                                            "color": "#ffffff",
                                            "textTransform": "uppercase",
                                            "fontSize": "0.78rem",
                                            "letterSpacing": "0.04rem",
                                        },
                                    )
                                ),
                                html.Tbody(
                                    [
                                        html.Tr(
                                            [
                                                html.Td(
                                                    item["date"],
                                                    style={
                                                        "padding": "14px 16px",
                                                        "borderBottom": f"1px solid {LINE_COLOR}",
                                                    },
                                                ),
                                                html.Td(
                                                    item["treatments"],
                                                    style={
                                                        "padding": "14px 16px",
                                                        "borderBottom": f"1px solid {LINE_COLOR}",
                                                    },
                                                ),
                                                html.Td(
                                                    html.A(item["file"], href=item["file"], target="_blank"),
                                                    style={
                                                        "padding": "14px 16px",
                                                        "borderBottom": f"1px solid {LINE_COLOR}",
                                                        "color": ACTIVE_COLOR,
                                                    },
                                                ),
                                            ],
                                            style={"background": "#ffffff"},
                                        )
                                        for item in treatment_plan
                                    ]
                                ),
                            ],
                            style={
                                "width": "100%",
                                "borderCollapse": "collapse",
                                "borderRadius": "18px",
                                "overflow": "hidden",
                                "boxShadow": CARD_SHADOW,
                                "backgroundColor": "#ffffff",
                            },
                        ),
                    ],
                    className="ml-card-section",
                ),
                # Sessions summary
                html.Div(
                    [
                        html.H3(
                            "Sessions",
                            style={"margin": "0 0 18px", "color": TEXT_COLOR, "fontSize": "1.3rem"},
                        ),
                        html.Div(
                            [
                                html.Div(
                                    [
                                        html.Div("Total No. of Sessions", style={"color": MUTED_COLOR, "fontWeight": "600"}),
                                        html.Div(
                                            str(sessions["total"]),
                                            style={
                                                "fontWeight": "700",
                                                "fontSize": "1.2rem",
                                                "color": TEXT_COLOR,
                                            },
                                        ),
                                    ],
                                ),
                                html.Div(
                                    [
                                        html.Div("Sessions Remaining", style={"color": MUTED_COLOR, "fontWeight": "600"}),
                                        html.Div(
                                            str(sessions["remaining"]),
                                            style={
                                                "fontWeight": "700",
                                                "fontSize": "1.2rem",
                                                "color": ACTIVE_COLOR,
                                            },
                                        ),
                                    ],
                                ),
                            ],
                            style={
                                "display": "grid",
                                "gridTemplateColumns": "repeat(auto-fit, minmax(200px, 1fr))",
                                "gap": "26px",
                            },
                        ),
                    ],
                    className="ml-card-section",
                ),
                # Progress report
                html.Div(
                    [
                        html.Div(
                            [
                                html.H3(
                                    "Progress Report",
                                    style={"margin": "0", "color": TEXT_COLOR, "fontSize": "1.3rem"},
                                ),
                                html.Div(
                                    [
                                        html.Button(
                                            "Add Files",
                                            style={
                                                "padding": "12px 20px",
                                                "backgroundColor": "rgba(23, 36, 51, 0.08)",
                                                "color": TEXT_COLOR,
                                                "border": "none",
                                                "borderRadius": "14px",
                                                "fontWeight": "600",
                                                "letterSpacing": "0.02rem",
                                            },
                                        ),
                                        html.Button(
                                            "See More",
                                            style={
                                                "padding": "12px 20px",
                                                "backgroundColor": "rgba(23, 36, 51, 0.12)",
                                                "color": TEXT_COLOR,
                                                "border": "none",
                                                "borderRadius": "14px",
                                                "fontWeight": "600",
                                                "letterSpacing": "0.02rem",
                                            },
                                        ),
                                    ],
                                    style={"display": "flex", "gap": "12px"},
                                ),
                            ],
                            style={
                                "display": "flex",
                                "justifyContent": "space-between",
                                "alignItems": "center",
                                "marginBottom": "22px",
                                "flexWrap": "wrap",
                                "gap": "18px",
                            },
                        ),
                        html.Table(
                            [
                                html.Thead(
                                    html.Tr(
                                        [
                                            html.Th("Session", style={"padding": "12px 16px", "textAlign": "left"}),
                                            html.Th("Date", style={"padding": "12px 16px", "textAlign": "left"}),
                                            html.Th("Assigned To", style={"padding": "12px 16px", "textAlign": "left"}),
                                            html.Th("File Link", style={"padding": "12px 16px", "textAlign": "left"}),
                                        ],
                                        style={
                                            "background": ACTIVE_COLOR,
                                            "color": "#ffffff",
                                            "textTransform": "uppercase",
                                            "fontSize": "0.78rem",
                                            "letterSpacing": "0.04rem",
                                        },
                                    )
                                ),
                                html.Tbody(
                                    [
                                        html.Tr(
                                            [
                                                html.Td(
                                                    item["session"],
                                                    style={
                                                        "padding": "14px 16px",
                                                        "borderBottom": f"1px solid {LINE_COLOR}",
                                                    },
                                                ),
                                                html.Td(
                                                    item["date"],
                                                    style={
                                                        "padding": "14px 16px",
                                                        "borderBottom": f"1px solid {LINE_COLOR}",
                                                    },
                                                ),
                                                html.Td(
                                                    item["assigned"],
                                                    style={
                                                        "padding": "14px 16px",
                                                        "borderBottom": f"1px solid {LINE_COLOR}",
                                                    },
                                                ),
                                                html.Td(
                                                    html.A(item["file"], href=item["file"], target="_blank"),
                                                    style={
                                                        "padding": "14px 16px",
                                                        "borderBottom": f"1px solid {LINE_COLOR}",
                                                        "color": ACTIVE_COLOR,
                                                    },
                                                ),
                                            ],
                                            style={"background": "#ffffff"},
                                        )
                                        for item in progress_report
                                    ]
                                ),
                            ],
                            style={
                                "width": "100%",
                                "borderCollapse": "collapse",
                                "borderRadius": "18px",
                                "overflow": "hidden",
                                "boxShadow": CARD_SHADOW,
                                "backgroundColor": "#ffffff",
                            },
                        ),
                    ],
                    className="ml-card-section",
                ),
                # Patient files
                html.Div(
                    [
                        html.Div(
                            [
                                html.H3(
                                    "Patient Files",
                                    style={"margin": "0", "color": TEXT_COLOR, "fontSize": "1.3rem"},
                                ),
                                html.Div(
                                    [
                                        html.Button(
                                            "Add Files",
                                            style={
                                                "padding": "12px 20px",
                                                "backgroundColor": "rgba(23, 36, 51, 0.08)",
                                                "color": TEXT_COLOR,
                                                "border": "none",
                                                "borderRadius": "14px",
                                                "fontWeight": "600",
                                                "letterSpacing": "0.02rem",
                                            },
                                        ),
                                        html.Button(
                                            "See More",
                                            style={
                                                "padding": "12px 20px",
                                                "backgroundColor": "rgba(23, 36, 51, 0.12)",
                                                "color": TEXT_COLOR,
                                                "border": "none",
                                                "borderRadius": "14px",
                                                "fontWeight": "600",
                                                "letterSpacing": "0.02rem",
                                            },
                                        ),
                                    ],
                                    style={"display": "flex", "gap": "12px"},
                                ),
                            ],
                            style={
                                "display": "flex",
                                "justifyContent": "space-between",
                                "alignItems": "center",
                                "marginBottom": "22px",
                                "flexWrap": "wrap",
                                "gap": "18px",
                            },
                        ),
                        html.Table(
                            [
                                html.Thead(
                                    html.Tr(
                                        [
                                            html.Th("Type", style={"padding": "12px 16px", "textAlign": "left"}),
                                            html.Th("Date", style={"padding": "12px 16px", "textAlign": "left"}),
                                            html.Th("File Link", style={"padding": "12px 16px", "textAlign": "left"}),
                                        ],
                                        style={
                                            "background": ACTIVE_COLOR,
                                            "color": "#ffffff",
                                            "textTransform": "uppercase",
                                            "fontSize": "0.78rem",
                                            "letterSpacing": "0.04rem",
                                        },
                                    )
                                ),
                                html.Tbody(
                                    [
                                        html.Tr(
                                            [
                                                html.Td(
                                                    item["type"],
                                                    style={
                                                        "padding": "14px 16px",
                                                        "borderBottom": f"1px solid {LINE_COLOR}",
                                                    },
                                                ),
                                                html.Td(
                                                    item["date"],
                                                    style={
                                                        "padding": "14px 16px",
                                                        "borderBottom": f"1px solid {LINE_COLOR}",
                                                        "color": MUTED_COLOR,
                                                    },
                                                ),
                                                html.Td(
                                                    html.A(item["file"], href=item["file"], target="_blank"),
                                                    style={
                                                        "padding": "14px 16px",
                                                        "borderBottom": f"1px solid {LINE_COLOR}",
                                                        "color": ACTIVE_COLOR,
                                                    },
                                                ),
                                            ],
                                            style={"background": "#ffffff"},
                                        )
                                        for item in patient_files
                                    ]
                                ),
                            ],
                            style={
                                "width": "100%",
                                "borderCollapse": "collapse",
                                "borderRadius": "18px",
                                "overflow": "hidden",
                                "boxShadow": CARD_SHADOW,
                                "backgroundColor": "#ffffff",
                            },
                        ),
                    ],
                    className="ml-card-section",
                ),
            ],
            style={"maxWidth": "1080px", "width": "100%"},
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


@app.callback(
    dash.dependencies.Output("profile-subtitle", "children"),
    [dash.dependencies.Input("url", "pathname"), dash.dependencies.Input("url", "search")],
)
def update_profile_subtitle(pathname, query):
    subtitle = "Patient List Page  >  Patient Profile"
    detail = ""
    if pathname:
        segments = [seg for seg in pathname.strip("/").split("/") if seg]
        if len(segments) >= 2 and segments[0] == "patients":
            tail = segments[1:]
            if tail[0] in {"profile", "profiles"}:
                if len(tail) >= 2:
                    if tail[1] in {"view", "details"}:
                        if len(tail) >= 3:
                            detail = tail[2]
                    else:
                        detail = tail[1]
    if query and not detail:
        params = parse_qs(query.lstrip("?"))
        detail = params.get("id", [""])[0]
    if detail:
        return f"{subtitle} (ID: {detail})"
    return subtitle

# Run App
if __name__ == "__main__":
    port = 8050
    url = f"http://127.0.0.1:{port}"

    def open_browser():
        webbrowser.open_new_tab(url)

    threading.Timer(1, open_browser).start()
    app.run(debug=False, port=port, use_reloader=False)







