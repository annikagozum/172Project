import dash
from dash import html, dcc
import dash_bootstrap_components as dbc
import webbrowser
import threading
import calendar
import datetime

# Initialize
app = dash.Dash(__name__, external_stylesheets=[dbc.themes.BOOTSTRAP])
app.title = "Motion-Line"

# Theme tokens
TEXT_COLOR = "#1d2433"
MUTED_COLOR = "#8996a8"
LINE_COLOR = "rgba(23, 36, 51, 0.12)"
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
            .ml-calendar {{
                display: grid;
                grid-template-columns: repeat(7, minmax(0, 1fr));
                border-radius: 24px;
                overflow: hidden;
                box-shadow: {CARD_SHADOW};
                background: #ffffff;
            }}
            .ml-calendar-header {{
                background: rgba(23, 36, 51, 0.04);
                text-transform: uppercase;
                letter-spacing: 0.06rem;
                font-weight: 700;
                font-size: 0.75rem;
                color: {TEXT_COLOR};
                padding: 18px 16px;
                text-align: center;
            }}
            .ml-calendar-cell {{
                border: 1px solid rgba(23, 36, 51, 0.08);
                min-height: 120px;
                padding: 12px 14px;
                display: flex;
                flex-direction: column;
                gap: 10px;
                font-size: 0.88rem;
                color: {TEXT_COLOR};
                background: #ffffff;
            }}
            .ml-calendar-day {{
                font-weight: 600;
                color: {TEXT_COLOR};
            }}
            .ml-event {{
                display: grid;
                grid-template-columns: 14px 1fr;
                align-items: start;
                gap: 8px;
                font-size: 0.76rem;
                color: {TEXT_COLOR};
            }}
            .ml-event-bullet-green {{
                width: 8px;
                height: 8px;
                background: #4caf50;
                border-radius: 999px;
                margin-top: 4px;
            }}
            .ml-event-bullet-orange {{
                width: 8px;
                height: 8px;
                background: {ACTIVE_COLOR};
                border-radius: 999px;
                margin-top: 4px;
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
                            "Scheduling  >  Calendar",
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

# Calendar data
current_date = datetime.date(2025, 9, 17)
month = current_date.month
year = current_date.year
calendar_matrix = calendar.Calendar(firstweekday=0).monthdayscalendar(year, month)

events = {
    (3, "Session 1 - Santos", "Dr. Martin"): {"time": "4:00 PM", "color": "green"},
    (1, "Session 3 - Mendoza", "PT: Erin"): {"time": "11:30 AM", "color": "orange"},
}


def render_cell(day):
    if day == 0:
        return html.Div(className="ml-calendar-cell")
    day_events = [
        html.Div(
            [
                html.Div(className="ml-event-bullet-green" if data["color"] == "green" else "ml-event-bullet-orange"),
                html.Div(
                    [
                        html.Div(f"{data['time']}: {title}", style={"fontWeight": "600"}),
                        html.Div(detail, style={"color": MUTED_COLOR}),
                    ],
                    style={"display": "grid", "gap": "2px"},
                ),
            ],
            className="ml-event",
        )
        for (event_day, title, detail), data in events.items()
        if event_day == day
    ]
    return html.Div(
        [
            html.Div(f"{day:02}", className="ml-calendar-day"),
            *day_events,
        ],
        className="ml-calendar-cell",
    )


# Content
content = html.Div(
    [
        html.Div(
            [
                html.Div(
                    f"Today is {current_date.strftime('%B %d, %Y')}",
                    style={
                        "fontSize": "1.4rem",
                        "fontWeight": "600",
                        "color": TEXT_COLOR,
                        "marginBottom": "22px",
                    },
                ),
                html.Div(style={"height": "1px", "background": LINE_COLOR, "marginBottom": "26px"}),
                html.Div(
                    [
                        html.Div(day, className="ml-calendar-header")
                        for day in ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
                    ],
                    className="ml-calendar",
                ),
                html.Div(
                    [render_cell(day) for week in calendar_matrix for day in week],
                    className="ml-calendar",
                ),
            ],
            className="ml-card-section",
            style={
                "maxWidth": "1060px",
                "backgroundColor": "#ffffff",
                "borderRadius": "30px",
                "padding": "38px 40px 44px",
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
app.layout = html.Div([dcc.Location(id="url"), sidebar, header, content])

# Run App
if __name__ == "__main__":
    port = 8050
    url = f"http://127.0.0.1:{port}"

    def open_browser():
        webbrowser.open_new_tab(url)

    threading.Timer(1, open_browser).start()
    app.run(debug=False, port=port, use_reloader=False)







