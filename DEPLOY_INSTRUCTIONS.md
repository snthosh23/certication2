# Deploying Your Certificate App

Since your app uses a **SQLite Database** (a local file) and **Local File Uploads** (QR codes/signatures in `static/`), you have specific deployment needs. Standard cloud platforms (Heroku, Render, Vercel) often use "ephemeral" filesystems, meaning your database and uploaded images will vanish every time the app restarts.

## Option 1: PythonAnywhere (Recommended for this App)
This is the easiest free option for apps that need to save files (SQLite + Images) without complex setup.

1.  **Sign up** at [PythonAnywhere.com](https://www.pythonanywhere.com/).
2.  **Upload your code**:
    *   Go to "Files" tab and upload your project files (or use Bash console to `git clone` if you have it on GitHub).
3.  **Install Dependencies**:
    *   Open a Bash console.
    *   Run: `pip3 install -r requirements.txt`
4.  **Configure Web App**:
    *   Go to "Web" tab -> Add a new web app -> Select "Flask" -> Select Python 3.10 (or latest).
    *   Edit the **WSGI configuration file** (link on the Web tab).
    *   Update the path to your project.
    *   Import your app: `from app import app as application`
5.  **Reload**:
    *   Click the big green **Reload** button.
    *   Your app will be live at `yourusername.pythonanywhere.com`.

## Option 2: Render.com (Modern, Git-based)
If you want to use Render, you lose the database persistence on the free tier unless you pay for a disk.

1.  Push your code to **GitHub**.
2.  Login to **Render.com**.
3.  Click **New +** -> **Web Service**.
4.  Connect your GitHub repo.
5.  Settings:
    *   **Runtime**: Python 3
    *   **Build Command**: `pip install -r requirements.txt`
    *   **Start Command**: `gunicorn app:app`
6.  **Environment Variables**:
    *   Add `SECRET_KEY` = (generate a random strong string)
    *   Add `PYTHON_VERSION` = `3.10`

*Warning: On Render's free tier, your database and uploaded signatures will disappear if the app restarts/sleeps.*

## Option 3: VPS (DigitalOcean / Linode / AWS EC2)
Full control, persistent storage.
1.  Rent a small Linux server.
2.  Install Python, Nginx, and Gunicorn.
3.  Upload code and run.
