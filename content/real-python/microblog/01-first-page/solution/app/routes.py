from app import app


@app.route("/")
@app.route("/index")
def index():
    return "Hello, World!"


@app.route("/health")
def health():
    # Flask turns a dictionary into JSON.
    return {"status": "ok"}
