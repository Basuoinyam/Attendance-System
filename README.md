# 🎓 Face Recognition Attendance System

This project integrates a real-time **Face Recognition** system using the `face_recognition` and `OpenCV` libraries with a **PostgreSQL** database to create an automated student attendance tracker.

## 🌟 Key Features

* **Real-time Automatic Attendance:** Uses a webcam to automatically detect and identify students instantly.
* **Secure Data Storage:** Attendance records are securely stored in a PostgreSQL database.
* **Duplicate Prevention:** Students are marked present only once per day, enforced by the `UNIQUE (student_id, date)` constraint in the database.
* **Automated ID Assignment:** A unique identifier (`student_id`) is automatically assigned to a student upon their first attendance entry.

***

## 🛠️ Prerequisites

Before running the system, ensure you have the following installed and configured:

1.  **Python 3.9**
2.  **PostgreSQL Database Server**
3.  A **Webcam**
4.  **Required Python Libraries:**

```bash
pip install opencv-python numpy face-recognition psycopg2-binary
