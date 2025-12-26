from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse, RedirectResponse
from pathlib import Path
import uvicorn

app = FastAPI()

# Mount static folder (must exist). This will serve files under /static/... 
app.mount("/static", StaticFiles(directory=str(Path(__file__).parent / "static")), name="static")

# --------------------------------------
@app.get("/index")
def index():
    return "OK"

# --------------------------------------
@app.get("/get-users")
def get_users():
    return ["Ahmed", "Mohamed"]

# --------------------------------------
@app.get("/login")
def login_page():
    # Serve the login.html file located next to this script
    html_path = Path(__file__).parent / "login.html"
    return FileResponse(html_path)


@app.get("/")
def root_redirect():
    # Redirect root to the login page
    return RedirectResponse(url="/login")

# --------------------------------------
if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)


