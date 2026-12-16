import cv2
import os
import moviepy.editor import VideoFileClip
import subprocess
import shutil
# from ultralytics import YOLO
@@ -38,18 +37,6 @@
def processVideo(username, name):
   try:
      total, used, free = shutil.disk_usage("/")


      total_gb = total / (2**30)
         used_gb = used / (2**30)
         free_gb = free / (2**30)

  print("Total Space: {:.2f} GB".format(total_gb))
        print("Used Space: {:.2f} GB".format(used_gb))
        print("Free Space: {:.2f} GB".format(free_gb))
        path1 = os.path.join(os.getcwd(), 'static')
        path = os.path.join(path1, username + "/")
        print('Curr Dir : ',os.getcwd())
@@ -61,15 +48,7 @@
        result = subprocess.run(['python', 'detect.py', '--source', './data/images/bus.jpg', '--device','CPU'], capture_output=True, text=True)
        print(os.listdir(os.getcwd()))
        print(os.listdir(os.path.join(os.getcwd(), 'runs')))
        # Convert bytes to GB for better readability
        total_gb = total / (2**30)
        used_gb = used / (2**30)
        free_gb = free / (2**30)

        # Print disk usage information
        print("Total Space: {:.2f} GB".format(total_gb))
        print("Used Space: {:.2f} GB".format(used_gb))
        print("Free Space: {:.2f} GB".format(free_gb))
        print(os.listdir(os.path.join(os.getcwd(), 'runs/detect')))

        if result.returncode != 0:
            # YOLO command failed, print error and command output
