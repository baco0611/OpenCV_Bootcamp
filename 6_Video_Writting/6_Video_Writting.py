import cv2
import os

source = "race_car.mp4"

video = cv2.VideoCapture(source)

fps = video.get(cv2.CAP_PROP_FPS)
width = int(video.get(cv2.CAP_PROP_FRAME_WIDTH)/2)
height = int(video.get(cv2.CAP_PROP_FRAME_HEIGHT)/2)
out_mp4 = cv2.VideoWriter("race_mp4.mp4", cv2.VideoWriter_fourcc(*"mp4v"), 2, (width, height))

while True:
    ret, frame = video.read()

    if ret:
        cv2.imshow("video", frame)
        out_mp4.write(cv2.resize(frame, None, fx=0.5, fy=0.5, interpolation=cv2.INTER_AREA))
    else:
        break

    if cv2.waitKey(int(1000/fps)) & 0xFF == 27:
        break

video.release()
out_mp4.release()

video_2 = cv2.VideoCapture("race_mp4.mp4")
print(video_2.get(5))
while True:
    ret, frame = video_2.read()

    if ret:
        cv2.imshow("video_2", frame)
    else:
        break

    if cv2.waitKey(int(1000/video_2.get(5))) & 0xFF == 27:
        break

cv2.destroyAllWindows()