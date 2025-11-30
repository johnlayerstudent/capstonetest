## Overview
This program is a text summarizer web application that provides a summary of text within
a .txt file. 

## Core Functionalities

1. File Upload
- The program allows the user to upload a .txt file via drag and drop or search within the computer directory.

2. Side by side viewing
- Once the file is uploaded, the program will summarize the .txt file and display both the original text and the summarized text on screen. 

3. Modern UI
- The program will have a clean and easy to read UI
- In addition, the program will also have a light and dark mode toggle feature.

4. Extra Features
- When the user is done viewing the summarized text, they can download it to a .txt file. 
- When the user wants to summarize a new document, there will be an option to return to the file upload screen. 

## Technical Stack
Flask (Python)
HTML 5
CSS3
Groq API (API Key required - see setup instructions)

## Project Structure

```
capstonetest/
│
├── app.py                      # Main Flask application file
├── requirements.txt            # Python dependencies
├── .env                        # Environment variables (API key)
├── .gitignore                  # Git ignore file
├── README.md                   # Project documentation
├── instructions.md             # Project instructions
│
├── templates/                  # HTML templates
│   ├── index.html             # Main page with file upload
│   └── result.html            # Results page with side-by-side view
│
├── static/                     # Static files (CSS, JS, images)
│   ├── css/
│   │   ├── style.css          # Main stylesheet
│   │   └── theme.css          # Light/dark mode styles
│   ├── js/
│   │   ├── main.js            # Main JavaScript file
│   │   └── theme.js           # Theme toggle functionality
│   └── uploads/               # Temporary storage for uploaded files
│       └── .gitkeep           # Keep directory in git
│
└── utils/                      # Utility modules
    ├── __init__.py
    └── summarizer.py          # Groq API integration for text summarization
```

### File Descriptions:

**Root Level:**
- `app.py`: Flask application with routes for file upload, summarization, and download
- `requirements.txt`: Lists all Python packages needed (Flask, python-dotenv, groq, etc.)
- `.env`: Contains environment variables (GROQ_API_KEY)
- `.gitignore`: Excludes sensitive files and directories from version control

**templates/:**
- `index.html`: Homepage with drag-and-drop file upload interface
- `result.html`: Displays original and summarized text side-by-side with download option

**static/:**
- `css/style.css`: Main styling for the application
- `css/theme.css`: Theme-specific styles for light/dark mode
- `js/main.js`: Handles file upload, API calls, and UI interactions
- `js/theme.js`: Manages theme toggle functionality
- `uploads/`: Directory for temporarily storing uploaded .txt files

**utils/:**
- `summarizer.py`: Module containing functions to interact with Groq API for text summarization

## Setup Instructions

### Prerequisites

Before setting up the application, ensure you have the following installed:
- **Python 3.8 or higher** - Download from [python.org](https://www.python.org/downloads/)
- **pip** - Python package manager (usually comes with Python)
- **Internet connection** - Required for API calls to Groq

### Step 1: Clone or Navigate to Project Directory

If you're using git, clone the repository:
```bash
git clone <repository-url>
cd capstonetest
```

Or navigate to the project directory if you already have it:
```bash
cd capstonetest
```

### Step 2: Create Virtual Environment (Recommended)

It's recommended to use a virtual environment to isolate project dependencies:

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies

**IMPORTANT:** You must complete this step before running the application!

Install all required Python packages using pip:
```bash
pip install -r requirements.txt
```

This will install:
- Flask (web framework)
- groq (Groq API client)
- python-dotenv (environment variable management)
- Werkzeug (Flask utilities)

**Verify Installation:**
After installation, verify that Flask is installed correctly:
```bash
pip list | findstr Flask
```

You should see Flask listed. If you don't see it, try installing Flask directly:
```bash
pip install Flask
```

### Step 4: Configure Environment Variables

**IMPORTANT:** This step is required for the application to work. The `.env` file stores your API key.

Create a `.env` file in the root directory of the project (same folder as `app.py`):

**Windows (PowerShell):**
```powershell
New-Item -Path .env -ItemType File
```

**Windows (Command Prompt):**
```cmd
type nul > .env
```

**Windows (Alternative - using echo):**
```cmd
echo GROQ_API_KEY=YOUR_API_KEY_HERE > .env
```

**macOS/Linux:**
```bash
touch .env
```

**Then open the `.env` file** in a text editor (Notepad, VS Code, etc.) and add this line:
```
GROQ_API_KEY=YOUR_API_KEY_HERE
```

Replace `YOUR_API_KEY_HERE` with your actual Groq API key. You can get a free API key from [Groq's website](https://console.groq.com/).

**Important Notes:**
- Make sure the `.env` file is in the root directory (same level as `app.py`)
- Do NOT include quotes around the API key value
- Do NOT add any spaces around the `=` sign
- The file should contain exactly: `GROQ_API_KEY=your_actual_api_key_here`
- After creating/editing the `.env` file, restart the Flask application
- **Never commit the `.env` file to git** - it's already in `.gitignore`

### Step 5: Run the Application

**IMPORTANT:** Make sure you have completed Step 3 (Install Dependencies) before running the application. If you see a "ModuleNotFoundError: No module named 'flask'" error, you need to install the dependencies first.

Start the Flask development server:
```bash
python app.py
```

**Note for Windows users:** If `python` doesn't work, try `python3` or `py`:
```bash
python3 app.py
```
or
```bash
py app.py
```

You should see output similar to:
```
 * Running on http://0.0.0.0:5000
 * Debug mode: on
```

If you see an error about missing modules, go back to Step 3 and ensure all dependencies are installed.

### Step 6: Access the Web Application

Open your web browser and navigate to:
```
http://localhost:5000
```

or

```
http://127.0.0.1:5000
```

The application should now be running and ready to use!

---

## Usage Instructions

### Uploading a File

1. **Drag and Drop Method:**
   - Open the application in your browser
   - Drag a `.txt` file from your computer and drop it onto the upload area
   - The file will automatically start processing

2. **Browse Method:**
   - Click the "Browse Files" button
   - Navigate to your `.txt` file using the file dialog
   - Select the file and click "Open"
   - The file will automatically start processing

**Note:** Only `.txt` files are supported. Maximum file size is 16MB.

### Viewing Results

After uploading a file:
1. The application will process your file and generate a summary
2. You'll be automatically redirected to the results page
3. The results page displays:
   - **Left Panel:** Original text from your uploaded file
   - **Right Panel:** Summarized text generated by the AI

### Using Theme Toggle

- Click the moon/sun icon (🌙/☀️) in the top-right corner to switch between light and dark modes
- Your theme preference is saved in your browser and will persist across sessions

### Downloading the Summary

1. On the results page, click the "Download Summary" button
2. The summarized text will be downloaded as a `.txt` file
3. The file will be named `summary_[original_filename].txt`

### Uploading a New File

1. Click the "Upload New File" button on the results page
2. You'll be redirected back to the upload page
3. Upload another file to summarize

### Troubleshooting

**ModuleNotFoundError: No module named 'flask' (or other modules):**
- This error usually means packages were installed to a different Python interpreter than the one being used
- **Solution 1 (Recommended):** Use `python -m pip` to ensure packages install to the correct Python:
  ```bash
  python -m pip install -r requirements.txt
  ```
- **Solution 2:** Verify which Python you're using and install directly:
  ```bash
  python --version  # Check Python version
  python -m pip list | findstr Flask  # Check if Flask is installed for this Python
  ```
- **Solution 3:** If Flask shows as installed but still not found, reinstall using the same Python:
  ```bash
  python -m pip install --upgrade Flask groq python-dotenv Werkzeug
  ```
- **Solution 4:** Use a virtual environment to avoid conflicts (see Step 2)
- Make sure you're in the project directory when running these commands
- If using a virtual environment, ensure it's activated before installing and running

**GROQ_API_KEY not found in environment variables:**
- This error means the `.env` file is missing or not being read correctly
- **Solution 1:** Verify the `.env` file exists in the root directory (same folder as `app.py`):
  ```bash
  dir .env  # Windows
  ls .env   # macOS/Linux
  ```
- **Solution 2:** Check the file contents. Open `.env` and ensure it contains exactly:
  ```
  GROQ_API_KEY=your_actual_api_key_here
  ```
  (No quotes, no spaces around the = sign, replace with your actual API key)
- **Solution 3:** If the file doesn't exist, create it using one of the methods in Step 4
- **Solution 4:** After creating or editing `.env`, restart the Flask application (stop with Ctrl+C and run `python app.py` again)
- **Solution 5:** Make sure you're running the app from the project root directory

**Application won't start:**
- Ensure Python 3.8+ is installed: `python --version`
- Check that all dependencies are installed: `pip list`
- Verify the `.env` file exists and contains the API key
- Make sure you've completed Step 3 (Install Dependencies) before running the app

**File upload fails:**
- Ensure the file is a `.txt` file
- Check that the file size is under 16MB
- Verify your internet connection (required for API calls)

**Summary generation fails:**
- Check that the `.env` file contains a valid Groq API key
- Verify your internet connection
- Check the terminal/console for error messages

**Error: "Client.__init__() got an unexpected keyword argument 'proxies'":**
- This is a version compatibility issue with the `httpx` library
- **Solution:** Reinstall dependencies with the updated requirements:
  ```bash
  python -m pip install --upgrade -r requirements.txt
  ```
- If the error persists, manually install the compatible httpx version:
  ```bash
  python -m pip install httpx==0.27.2
  ```
- Then restart your Flask application

**Port already in use:**
- If port 5000 is already in use, you can modify `app.py` to use a different port:
  ```python
  app.run(debug=True, host='0.0.0.0', port=5001)  # Change 5000 to another port
  ```

### Stopping the Application

To stop the Flask server:
- Press `Ctrl + C` in the terminal/command prompt where the server is running

---

## Additional Notes

- The application runs in debug mode by default, which provides detailed error messages
- Uploaded files are temporarily stored in `static/uploads/` directory
- The theme preference is stored in your browser's local storage
- For production use, disable debug mode and use a production WSGI server (e.g., Gunicorn)
