import sys
path = '/home/{username}/anquanyuan-app'
if path not in sys.path:
    sys.path.insert(0, path)

from app import app as application
