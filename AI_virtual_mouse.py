import time
import autopy
import cv2 as cv
import numpy as np
import hand_tracking_module as htm 

w_cam , h_cam = 640, 480
p_time = 0
frame_reduction = 100
smoothning = 20
detector = htm.HandDetector(maxHands=1)
w_scr, h_scr = autopy.screen.size()
print(w_scr,h_scr)

p_loc_x, p_loc_y = 0,0
c_loc_x, c_loc_y = 0,0

cap = cv.VideoCapture(0)
cap.set(3, w_cam)
cap.set(4, h_cam)
while True:

    isTrue, img = cap.read()
    img = cv.flip(img, 1)
    img = detector.findHands(img)
    lm_list, b_box, hand_label = detector.find_position(img, draw=True)

    if len(lm_list)!=0:
        x1,y1 = lm_list[8][1:]
        x2,y2 = lm_list[12][1:]

        fingers = detector.fingers_up()
        # print(fingers)
        cv.rectangle(img,(frame_reduction,frame_reduction),(w_cam-frame_reduction,h_cam-frame_reduction),(255,0,255),2)
        
        if fingers[1]==1 and  fingers[2]==0: # Moving cursor
            x3 = np.interp(x1,(frame_reduction,w_cam-frame_reduction),(0,w_scr))
            y3 = np.interp(y1,(frame_reduction,h_cam-frame_reduction),(0,h_scr))
            c_loc_x = p_loc_x + (x3- p_loc_x)/smoothning
            c_loc_y = p_loc_y + (y3- p_loc_y)/smoothning

            autopy.mouse.move(c_loc_x,c_loc_y)
            cv.circle(img,(x1,y1),15,(255,0,255),cv.FILLED)
            p_loc_x, p_loc_y = c_loc_x,c_loc_y

        if fingers[1]==1 and  fingers[2]==1: # Click mode
            length,img,line_info = detector.find_distance(8,12,img)
            if length<40:
                cv.circle(img,(line_info[4],line_info[5]),15,(0,255,0),cv.FILLED)
                autopy.mouse.click()
    c_time = time.time()
    fps = 1/(c_time-p_time)
    p_time = c_time
    cv.putText(img,'FPS: '+str(int(fps)),(40,70),cv.FONT_HERSHEY_PLAIN,3,(255,0,0),3)

    cv.imshow("Image", img)
    if cv.waitKey(20) & 0xFF==ord('d'):
        break
cap.release()
cv.destroyAllWindows()