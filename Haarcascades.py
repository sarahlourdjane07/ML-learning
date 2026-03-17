import cv2

cap=cv2.VideoCapture(0)
cap2=cv2.VideoCapture(1)

face_cascade=cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")

eye_cascade=cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_eye.xml")

while True:
    ret, frame=cap.read()
    #just filming but not showing
    grey = cv2.cvtColor(frame,cv2.COLOR_BGR2GRAY)
    #cvt convert
    #in cv2 it is not RGB it is instead BGR

    #command: detect multiscale
    #if found data in the file haarcascade it will think it's a face
    #for AI use Canny and for detector haarcascade

    faces=face_cascade.detectMultiScale(grey,minNeighbors=5, scaleFactor=1.4)
    print(faces) #gives coordinates where the face is located
    #находит 5 знакомых значений minNeighbors=5

    for (x,y, w, h) in faces:
        cv2.rectangle(frame, (x,y), (x+w, y+h), (255,0,0),2)

    eyes = eye_cascade.detectMultiScale(grey, minNeighbors=5, scaleFactor=1.4)

    for (ix,iy,iw,ih) in eyes:
        cv2.rectangle(frame, (ix, iy), (ix+iw, iy+ih), (0,255,0),2)


    edges=cv2.Canny(grey, 30, 60) #every 10 pixels it will look for edges and changes in colour
    edges2=cv2.Canny(grey, 100, 200)

    cv2.imshow("LAPTOP camera", edges)
    cv2.imshow("LAPTOPTWO camera", frame)

    if cv2.waitKey(1)==113:
        break

#camera is still used so need to stop using it
cap.release()
cv2.destroyAllWindows()
