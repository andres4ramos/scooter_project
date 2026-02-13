import cv2
import os
import webbrowser

def frame_by_frame():
    video_path = '\\Users\\andre\\OneDrive\\Desktop\\s_project\\demo_vide.mov'
    video_path = os.path.realpath(video_path) 

    webbrowser.open(video_path)

    while(video_path.isOpened()):
        if not video_path.isOpened():
            print('Could not open the video')
            return # ends the program immediately
         
        paused = False # default state

        if not paused:
            ret, frame = video_path.read() # saying return whatever we have and frame is the actual image (frame) we have if not paused
            video_path.read() # prints the current frame in a new window
            video_path.imshow(frame)



