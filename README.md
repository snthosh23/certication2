# Certificate Verification System

A complete web application for issuing and verifying digital certificates with QR code integration. Built with Python (Flask) and SQLite.

## Features

- **Admin Dashboard**: Secure login for administrators to issue certificates.
- **Certificate Generation**: 
  - Auto-generates unique Certificate IDs.
  - Generates QR Codes linking to the verification page.
  - Stores student details, course info, and skills.
- **Public Verification**: 
  - Verify by entering the Certificate ID.
  - Verify by scanning the QR Code.
  - Displays "Valid" or "Invalid" status with visual cues.
- **Print-Ready Certificates**: High-quality HTML/CSS layout optimized for printing to PDF.

## Tech Stack

- **Backend**: Python 3, Flask
- **Database**: SQLite
- **Frontend**: HTML5, CSS3, JavaScript
- **Utilities**: `qrcode` (Python library)

## Installation & Setup

1.  **Install Python**: Ensure Python 3.x is installed on your system.
2.  **Install Dependencies**:
    ```bash
    pip install -r requirements.txt
    ```
3.  **Initialize Database**:
    The application automatically initializes `certificates.db` on the first run.

## How to Run

1.  **Start the Server**:
    ```bash
    python app.py
    ```
2.  **Access the Application**:
    - **Public Verification**: [http://127.0.0.1:5000/](http://127.0.0.1:5000/)
    - **Admin Login**: [http://127.0.0.1:5000/login](http://127.0.0.1:5000/login)

## Default Admin Credentials

- **Username**: `admin`
- **Password**: `admin123`

## Directory Structure

- `app.py`: Main application entry point and routes.
- `database.py`: Database initialization and connection logic.
- `static/`: CSS styles and generated QR code images.
- `templates/`: HTML templates (Jinja2).
- `certificates.db`: SQLite database file (created after running).

## Usage

1.  Log in as Admin.
2.  Fill out the "Issue New Certificate" form.
3.  The certificate is generated and appears in the table below.
4.  Click "View" to see the print-ready certificate.
5.  Click "Verify" or use the Search page to test verification.
