import os
from flask import Flask, render_template, request, redirect, url_for, send_from_directory

# --- Configuration ---
# Create a folder named 'uploads' in the same directory as this script
UPLOAD_FOLDER = 'uploads'
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif'}

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

# Create the upload folder if it doesn't exist
if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

# --- Helper Functions ---
def allowed_file(filename):
    """Checks if the file extension is allowed."""
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

# --- Routes ---

@app.route('/')
def index():
    """Renders the main page and lists all uploaded files."""
    files = os.listdir(app.config['UPLOAD_FOLDER'])
    # Filter only image files for display
    image_files = [f for f in files if allowed_file(f)]
    return render_template('index.html', files=image_files)

@app.route('/upload', methods=['POST'])
def upload_file():
    """Handles the file upload process."""
    if 'file' not in request.files:
        return redirect(request.url) # Redirect back if no file part in the request

    file = request.files['file']

    if file.filename == '':
        return redirect(url_for('index')) # Redirect back if no file selected

    if file and allowed_file(file.filename):
        filename = file.filename
        file.save(os.path.join(app.config['UPLOAD_FOLDER'], filename))
        return redirect(url_for('index'))

    return "File type not allowed.", 400

@app.route('/uploads/<filename>')
def uploaded_file(filename):
    """Serves the uploaded files for viewing/downloading."""
    return send_from_directory(app.config['UPLOAD_FOLDER'], filename)

@app.route('/download/<filename>')
def download_file(filename):
    """Initiates a download for the specified file."""
    # The as_attachment=True parameter forces the browser to download the file
    return send_from_directory(app.config['UPLOAD_FOLDER'], filename, as_attachment=True)

if __name__ == '__main__':
    # Running in debug mode for development
    app.run(debug=True)