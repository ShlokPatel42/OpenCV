import cv2
print(cv2.__version__)
width = 640
height = 360
fps = 30
x1=0
x2=60
y1=0
y2=140
dx=1
dy=2
cam=cv2.VideoCapture(0, cv2.CAP_DSHOW)
cam.set(cv2.CAP_PROP_FRAME_WIDTH, width)
cam.set(cv2.CAP_PROP_FRAME_HEIGHT, height) 
cam.set(cv2.CAP_PROP_FPS, fps)
cam.set(cv2.CAP_PROP_FOURCC, cv2.VideoWriter_fourcc(*'MJPG'))
while True:
    ignore, frame = cam.read()
    frameROI = frame[x1:x2, y1:y2]
    frame1 = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    frame2 = cv2.cvtColor(frame1, cv2.COLOR_GRAY2BGR)
    #frameROI2 = frame2[x1:x2, (y1):(y2)] 

    frame2[x1:x2, y1:y2] = frame[x1:x2,y1:y2]
    x1=x1+dx
    x2=x2+dx
    y1=y1+dy
    y2=y2+dy
    if(x2>=360 or x1<=0):
        dx=dx*-1
    if(y2>=640 or y2<=0):
        dy=dy*-1
    
    #frameROI2 = frame[0:x1, 0,y1]
    #frameROI3 = frame[x2:360, y2:640]
    #frameROIGray2 = cv2.cvtColor(frameROI3,cv2.COLOR_BGR2GRAY)
    #frameROIGRAY1 = cv2.cvtColor(frameROI2, cv2.COLOR_BGR2GRAY)
    #cv2.imshow('my ROI', frameROI)
    #cv2.moveWindow('my ROI', 650, 0)
    #cv2.imshow('my grayroi', frameROIGray)
    #cv2.moveWindow('my grayroi', 650, 90)
    cv2.imshow('mywebcam', frame)
    cv2.moveWindow('mywebcam', 0, 0)
    cv2.imshow('mywebcamG', frame2)
    cv2.moveWindow('mywebcamG', 650, 0)
    #cv2.imshow('my BGR ROI', frameROI2)
    #cv2.moveWindow('my BGR ROI', 1300, 180)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break
cam.release()
