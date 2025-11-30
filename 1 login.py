import dash
from dash import html, dcc
import dash_bootstrap_components as dbc
import webbrowser, threading

# Initialize app
app = dash.Dash(__name__, external_stylesheets=[dbc.themes.BOOTSTRAP])
app.title = "Motion-Line | Login"

# Theme tokens
TEXT_COLOR = "#1d2433"
MUTED_COLOR = "#8996a8"
ACTIVE_COLOR = "#ff9559"
CARD_SHADOW = "0 24px 60px rgba(23, 36, 51, 0.16)"
FONT = "Canva Sans"

# Layout
app.layout = html.Div(
    [
        html.Div(
            [
                html.Img(
                    src=app.get_asset_url("motionlinne-logo.jpg"),
                    alt="Motion-Line Physical Therapy",
                    style={
                        "width": "120px",
                        "height": "120px",
                        "objectFit": "cover",
                        "borderRadius": "60px",
                        "boxShadow": "0 16px 40px rgba(23, 36, 51, 0.18)",
                        "marginBottom": "28px",
                    },
                ),
                dcc.Input(
                    type="text",
                    placeholder="Username",
                    style={
                        "width": "100%",
                        "marginBottom": "18px",
                    },
                ),
                dcc.Input(
                    type="password",
                    placeholder="Password",
                    style={
                        "width": "100%",
                        "marginBottom": "28px",
                    },
                ),
                html.Button(
                    "LOGIN TO ACCOUNT",
                    className="ml-save-btn",
                    style={
                        "width": "100%",
                        "padding": "14px 32px",
                        "fontSize": "0.95rem",
                        "marginBottom": "22px",
                    },
                ),
                html.Div(
                    [
                        html.Span("Forgot password? ", style={"color": MUTED_COLOR}),
                        html.A(
                            "Click HERE",
                            href="#",
                            style={
                                "color": ACTIVE_COLOR,
                                "fontWeight": "600",
                                "textDecoration": "none",
                            },
                        ),
                    ],
                    style={"fontSize": "0.9rem"},
                ),
            ],
            className="ml-login-card",
            style={
                "width": "360px",
                "padding": "48px 52px",
                "background": "#ffffff",
                "borderRadius": "28px",
                "boxShadow": CARD_SHADOW,
                "display": "flex",
                "flexDirection": "column",
                "alignItems": "center",
                "textAlign": "center",
            },
        ),
    ],
    style={
        "minHeight": "100vh",
        "display": "flex",
        "alignItems": "center",
        "justifyContent": "center",
        "background": "linear-gradient(180deg, #f7fbf2 0%, #fdf2e6 100%)",
        "fontFamily": FONT,
        "color": TEXT_COLOR,
        "padding": "40px",
    },
)


# Run app
if __name__ == "__main__":
    port = 8050
    url = f"http://127.0.0.1:{port}"

    def open_browser():
        webbrowser.open_new_tab(url)

    threading.Timer(1, open_browser).start()
    app.run(debug=False, port=port, use_reloader=False)







