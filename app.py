@@ -1,7 +1,7 @@
# Imports
from flask import Flask, request
from flask_cors import CORS
from modules.setup_module import setup
from modules.setup_module import setup, create_folder
from modules.processing_module import process
import os

@@ -22,13 +22,21 @@ def processController():
    if request.method == "GET":
        print("Process GET Request")
        return {"status": True, "message": "Process GET Request"}
    
    elif request.method == "POST":
        print("Process POST Request")
        print(request.files)
        video = request.files['video']
        video.save(os.path.join("static/videos", video.filename))
        process(video.filename)
        return {"status": True, "message": "Process POST Request"}
        # try:
            print("Process POST Request")
            print(request.files)
            username = request.args.get("username")
            print(username)
            video = request.files['video']
            create_folder(username)
            video.save(os.path.join("static/"+username, video.filename))
            process(video.filename, username)
            return {"status": True, "message": "Process POST Requesttttt"}
        # except Err:

    

if __name__ == "__main__":
    app.run(debug=True)
