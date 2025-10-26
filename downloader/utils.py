import mimetypes
import re

def get_mime_type(path):
    mt, _ = mimetypes.guess_type(path)
    return mt or "application/octet-stream"

def sanitize_filename(filename):
    # Remove illegal characters
    return re.sub(r'[\\/*?:"<>|]', "_", filename)
