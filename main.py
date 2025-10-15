import cv2 as cv
import numpy as np
import os
import face_recognition
import glob

from attendance_system import *

img_path=r"images"
def load_encoding_images(img_path):
    known_face_encodings=[]
    known_face_names=[]
    img_paths=glob.glob(os.path.join(img_path, "*"))
    for img_path in img_paths:
        img=cv.imread(img_path)
        rgb_img=cv.cvtColor(img,cv.COLOR_BGR2RGB)
        base_name=os.path.basename(img_path)
        (name, ext)=os.path.splitext(base_name)
        face_encoding=face_recognition.face_encodings(rgb_img)
        if len(face_encoding)>0:
            face_encoding=face_encoding[0]
            known_face_encodings.append(face_encoding)
            known_face_names.append(name)
    return known_face_encodings, known_face_names
def detect_known_faces(frame,known_face_encodings,known_face_names):
    resizing=.25
    small_frame=cv.resize(frame,(0,0),fx=resizing,fy=resizing)
    rgb_frame=cv.cvtColor(small_frame,cv.COLOR_BGR2RGB)
    face_locations=face_recognition.face_locations(rgb_frame)
    face_encodings=face_recognition.face_encodings(rgb_frame,face_locations)
    face_names = []
    for face_encoding in face_encodings:
        matches=face_recognition.compare_faces(known_face_encodings,face_encoding)

        if True in matches:
            first_match_index=matches.index(True)
            name=known_face_names[first_match_index]
            create_table()
            mark_attendance(name)
            face_names.append(name)
        else:
            name="Unknown"
            face_names.append(name)
    face_locations=np.array(face_locations)
    face_locations=face_locations/resizing
    return face_locations.astype("int"), face_names
print("enter 1 if you want to mark attendance")
print("enter 2 if you want to display attendance")
x=int(input("enter choices : "))
if x==1:
    know_face,know_name=load_encoding_images(img_path)
    cap=cv.VideoCapture(0)
    while True:
        ret,frame=cap.read()
        if not ret:
            break
        face_locations,face_names=detect_known_faces(frame,know_face,know_name)
        for loc,name in zip(face_locations,face_names):
            x1,y1,x2,y2=loc
            cv.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 2)
            cv.rectangle(frame, (x1, y2 - 35), (x2, y2), (0, 255, 0), -1)
            cv.putText(frame, name, (x1 + 6, y2 - 6), cv.FONT_HERSHEY_COMPLEX, 1, (255, 255, 255), 2)
        cv.imshow("frame",frame)
        if cv.waitKey(1) ==27:
            break
    cap.release()
    cv.destroyAllWindows()
elif x==2:
    create_table()
    show_attendance()
else:
    print("enter vaild choice")
