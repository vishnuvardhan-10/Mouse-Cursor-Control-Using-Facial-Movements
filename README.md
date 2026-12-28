<div align="center">

# Mouse Cursor Control Using Facial Movements

### A Computer Vision-Based Hands-Free Human–Computer Interaction System

![Python](https://img.shields.io/badge/Python-3.10-3776AB?style=for-the-badge&logo=python&logoColor=white)
![OpenCV](https://img.shields.io/badge/OpenCV-5C3EE8?style=for-the-badge&logo=opencv&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-013243?style=for-the-badge&logo=numpy&logoColor=white)
![Dlib](https://img.shields.io/badge/Dlib-008080?style=for-the-badge&logoColor=white)
![PyAutoGUI](https://img.shields.io/badge/PyAutoGUI-FF6F00?style=for-the-badge&logoColor=white)

![Computer Vision](https://img.shields.io/badge/Computer_Vision-0078D4?style=flat-square)
![Artificial Intelligence](https://img.shields.io/badge/Artificial_Intelligence-6A1B9A?style=flat-square)
![Accessibility](https://img.shields.io/badge/Assistive_Technology-009688?style=flat-square)
![Real Time](https://img.shields.io/badge/Real_Time_Processing-E65100?style=flat-square)

**Face Detection • Facial Landmark Detection • Gesture Recognition • Hands-Free Mouse Control**

[Overview](#overview) •
[Features](#key-features) •
[Architecture](#system-architecture) •
[Algorithms](#algorithms-and-methodology) •
[Installation](#installation) •
[Controls](#facial-gesture-controls)

</div>

---

## Overview

**Mouse Cursor Control Using Facial Movements** is a computer vision-based assistive technology project that enables users to operate a computer mouse through facial gestures, eye movements and head movements using a standard webcam.

The primary objective of this project is to improve computer accessibility for individuals with upper-limb disabilities, limited hand mobility or difficulties operating conventional input devices.

The system uses OpenCV and Dlib to detect facial landmarks in real time and translates recognized facial gestures into mouse operations using PyAutoGUI.

The application supports cursor movement, left-click, right-click, scrolling, activation, deactivation and application termination through facial gestures.

Once the application is launched, users can perform these operations without requiring a physical mouse or keyboard.

---

## Problem Statement

Traditional computer interaction relies heavily on physical input devices such as a mouse and keyboard. Individuals with upper-limb disabilities, movement disorders or limited motor control may experience difficulties using these devices independently.

Existing specialized assistive technologies may require dedicated hardware, additional sensors or expensive equipment.

The major challenges include:

- Limited accessibility of conventional input devices.
- Dependency on physical hand movements.
- High cost of specialized assistive hardware.
- Difficulty performing precise cursor operations.
- Unintentional mouse clicks caused by natural blinking.
- Variations in facial characteristics among users.
- Dependency on keyboard shortcuts for application control.

This project addresses these challenges through webcam-based facial landmark detection, personalized calibration and gesture recognition.

---

## Project Objectives

- Develop a hands-free mouse control system using computer vision.
- Improve computer accessibility for individuals with physical disabilities.
- Detect facial landmarks in real time.
- Control cursor movement using head and nose movements.
- Perform mouse clicks through intentional eye winks.
- Enable hands-free activation and deactivation.
- Implement automatic eye calibration.
- Reduce unintended mouse clicks.
- Enable hands-free scrolling and application termination.
- Support computer interaction using a standard webcam.

---

## Key Features

| Feature | Description |
|---|---|
| 📷 Real-Time Face Detection | Detects the user's face through a webcam |
| 🧠 Facial Landmark Detection | Identifies 68 facial landmark points |
| 🎯 Automatic Calibration | Establishes personalized eye-opening thresholds |
| 🖱️ Cursor Movement | Controls cursor position through head movements |
| 👁️ Left Click | Performs a left-click using a left-eye wink |
| 👁️ Right Click | Performs a right-click using a right-eye wink |
| ↕️ Hands-Free Scrolling | Enables vertical scrolling through facial gestures |
| 👄 Mouth Gesture Control | Activates and pauses mouse operations |
| 🛑 Automatic Pause | Suspends control when facial tracking is lost |
| 🔄 Gesture Recalibration | Recalibrates after facial tracking is interrupted |
| ⚡ Adaptive Cursor Speed | Adjusts pointer movement according to nose displacement |
| 🛡️ Accidental Click Prevention | Uses gesture duration and eye reopening conditions |
| 📊 Live Visual Feedback | Displays operating mode and recognized gestures |
| ♿ Accessibility Support | Enables hands-free interaction after application startup |
| 🔒 Local Processing | Processes webcam frames locally without uploading video |

---

## System Architecture

```mermaid
flowchart TD

    A[Webcam Input] --> B[Real-Time Frame Capture]

    B --> C[Image Preprocessing]
    C --> D[Grayscale Conversion]

    D --> E[Face Detection Using Dlib]

    E --> F{Exactly One Face Detected?}

    F -->|No| G[Pause and Reset Calibration]
    G --> B

    F -->|Yes| H[68 Facial Landmark Detection]

    H --> I[Eye Landmark Extraction]
    H --> J[Mouth Landmark Extraction]
    H --> K[Nose Position Tracking]

    I --> L[Eye Aspect Ratio]
    J --> M[Mouth Aspect Ratio]
    K --> N[Head Movement Analysis]

    L --> O[Gesture Recognition]
    M --> O
    N --> O

    O --> P[Gesture Validation]

    P --> Q[Mouse Action Controller]

    Q --> R[Cursor Movement]
    Q --> S[Left and Right Click]
    Q --> T[Scrolling]
    Q --> U[Activation and Pause]
    Q --> V[Application Exit]

    style A fill:#1565C0,color:#fff
    style E fill:#6A1B9A,color:#fff
    style H fill:#00897B,color:#fff
    style O fill:#EF6C00,color:#fff
    style P fill:#283593,color:#fff
    style Q fill:#2E7D32,color:#fff
```

---

## Technology Stack

| Category | Technology |
|---|---|
| Programming Language | Python |
| Computer Vision | OpenCV |
| Face Detection | Dlib |
| Facial Landmark Detection | Dlib 68-Point Shape Predictor |
| Numerical Computation | NumPy |
| Mouse Automation | PyAutoGUI |
| Gesture Recognition | EAR, MAR and Temporal Thresholding |
| Face Detection Algorithm | HOG + Linear SVM |
| Landmark Prediction | Ensemble of Regression Trees |
| Development Environment | Visual Studio Code |
| Input Device | Webcam |
| Operating Environment | Windows |

---

## Algorithms and Methodology

The system combines computer vision, facial landmark localization, mathematical feature extraction and rule-based gesture recognition to control mouse operations.

### 1. Image Acquisition and Preprocessing

Real-time video frames are captured using OpenCV through the system webcam.

The following preprocessing operations are performed:

- Webcam frame acquisition
- Horizontal frame flipping
- Frame resizing
- Grayscale conversion
- Image data type normalization
- Facial region detection

These operations prepare each video frame for facial landmark detection.

---

### 2. Histogram of Oriented Gradients (HOG)

Histogram of Oriented Gradients is a feature extraction technique used to represent the appearance and structure of an object through local intensity gradients.

The Dlib frontal face detector uses HOG features with a linear Support Vector Machine classifier.

Gradient calculations:

$$
G_x = I(x+1,y)-I(x-1,y)
$$

$$
G_y = I(x,y+1)-I(x,y-1)
$$

Gradient magnitude:

$$
G=\sqrt{G_x^2+G_y^2}
$$

Gradient orientation:

$$
\theta=\operatorname{atan2}(G_y,G_x)
$$

These gradients help identify facial structures within an image.

---

### 3. Support Vector Machine (SVM)

A pretrained linear Support Vector Machine is used within Dlib's HOG-based face detector to distinguish facial regions from background regions.

The decision function can be represented as:

$$
f(x)=w^Tx+b
$$

Where:

- **x** represents the extracted feature vector.
- **w** represents the learned weight vector.
- **b** represents the bias term.

The detected facial region is passed to the facial landmark predictor.

---

### 4. Facial Landmark Detection

The system uses Dlib's pretrained 68-point facial landmark predictor to identify important facial features.

The predictor uses an ensemble of regression trees to estimate facial landmark coordinates.

| Facial Region | Landmark Indices | Number of Points |
|---|---|---:|
| Jawline | 0–16 | 17 |
| Right Eyebrow | 17–21 | 5 |
| Left Eyebrow | 22–26 | 5 |
| Nose | 27–35 | 9 |
| Right Eye | 36–41 | 6 |
| Left Eye | 42–47 | 6 |
| Outer Mouth | 48–59 | 12 |
| Inner Mouth | 60–67 | 8 |
| **Total** | **0–67** | **68** |

The application uses eye, mouth and nose landmarks to recognize user gestures.

---

### 5. Eye Aspect Ratio (EAR)

The Eye Aspect Ratio is used to determine whether an eye is open or closed.

It is calculated using six facial landmark points surrounding each eye.

$$
EAR=\frac{\|P_2-P_6\|+\|P_3-P_5\|}{2\|P_1-P_4\|}
$$

Where:

- Vertical distances represent eye-opening height.
- Horizontal distance represents eye width.
- A decrease in EAR indicates eye closure.

#### Eye Gesture Recognition

| Eye Condition | Mouse Operation |
|---|---|
| Both eyes open | Normal cursor operation |
| Left eye closed intentionally | Left click |
| Right eye closed intentionally | Right click |
| Both eyes closed for a defined duration | Toggle scrolling mode |

The system uses duration-based validation to distinguish intentional gestures from ordinary blinking.

---

### 6. Mouth Aspect Ratio (MAR)

The Mouth Aspect Ratio determines the opening and closing state of the mouth.

The system calculates MAR using selected inner-mouth landmark distances.

$$
MAR=\frac{A+B+C}{2D}
$$

Where:

- **A** represents the first vertical mouth distance.
- **B** represents the middle vertical mouth distance.
- **C** represents the third vertical mouth distance.
- **D** represents the horizontal mouth width.

The calculated MAR is combined with the duration of mouth opening to recognize control gestures.

| Mouth Gesture | Operation |
|---|---|
| Open for approximately 1 second and close | Activate mouse |
| Repeat the gesture | Pause mouse |
| Keep open for 4 seconds | Exit application |

---

### 7. Nose Position Tracking

The system tracks the nose tip using facial landmark index 30.

An initial reference position is established when mouse control is activated.

Horizontal displacement:

$$
\Delta X=X_{current}-X_{reference}
$$

Vertical displacement:

$$
\Delta Y=Y_{current}-Y_{reference}
$$

The displacement determines the direction and speed of cursor movement.

| Nose Movement | Cursor Direction |
|---|---|
| Negative horizontal displacement beyond threshold | Left |
| Positive horizontal displacement beyond threshold | Right |
| Negative vertical displacement beyond threshold | Up |
| Positive vertical displacement beyond threshold | Down |
| Within the reference region | Stationary |

A central reference region prevents small involuntary movements from continuously moving the cursor.

---

## Automatic Eye Calibration

Individual users may have different eye sizes, facial structures and natural eye-opening characteristics.

To accommodate these variations, the system performs automatic calibration before enabling mouse control.

### Calibration Process

1. Capture facial landmarks.
2. Calculate left and right Eye Aspect Ratios.
3. Collect 24 accepted eye samples.
4. Calculate the median EAR for each eye.
5. Establish personalized eye-opening baselines.
6. Normalize incoming EAR values.
7. Enable gesture recognition.

Normalized Eye Aspect Ratio:

$$
EAR_{normalized}=\frac{EAR_{current}}{EAR_{baseline}}
$$

This approach allows gesture thresholds to adapt to individual eye-opening measurements.

---

## Facial Gesture Controls

<div align="center">

### Hands-Free Mouse Operations

</div>

| Facial Gesture | Action | Function |
|---|---|---|
| 👀 Look straight with eyes open | Calibration | Establish eye baseline |
| 👄 Open mouth for 1 second and close | Activate | Start mouse control |
| ⬅️ Move head left | Move Left | Move cursor left |
| ➡️ Move head right | Move Right | Move cursor right |
| ⬆️ Move head upward | Move Up | Move cursor upward |
| ⬇️ Move head downward | Move Down | Move cursor downward |
| 😉 Left-eye wink | Left Click | Select an item |
| 😉 Right-eye wink | Right Click | Open context menu |
| 😑 Close both eyes for approximately 0.85 seconds | Scroll Mode | Toggle scrolling |
| ⬆️ Move head upward in scroll mode | Scroll Up | Navigate upward |
| ⬇️ Move head downward in scroll mode | Scroll Down | Navigate downward |
| 👄 Repeat mouth gesture | Pause | Suspend mouse operations |
| 🚫 Face tracking lost | Automatic Pause | Prevent unintended movement |
| 🛑 Keep mouth open for 4 seconds | Exit | Terminate application |

---

## Application Workflow

```mermaid
stateDiagram-v2
    [*] --> Calibration

    Calibration --> Paused: Calibration completed

    Paused --> Active: Mouth gesture

    Active --> CursorControl: Head movement
    CursorControl --> Active: Return to center

    Active --> MouseClick: Intentional wink
    MouseClick --> Active: Reopen eyes

    Active --> ScrollMode: Close both eyes
    ScrollMode --> Active: Close both eyes again

    Active --> Paused: Mouth gesture
    ScrollMode --> Paused: Mouth gesture

    Active --> Calibration: Face tracking lost
    ScrollMode --> Calibration: Face tracking lost
    Paused --> Calibration: Face tracking lost

    Paused --> Exit: Mouth open for 4 seconds
    Active --> Exit: Mouth open for 4 seconds
    ScrollMode --> Exit: Mouth open for 4 seconds

    Exit --> [*]
```

---

## Gesture Recognition Parameters

The following parameters are used in the default hands-free implementation.

| Parameter | Value |
|---|---:|
| Facial Landmarks | 68 |
| Calibration Samples | 24 |
| Normalized Eye Closure Threshold | 0.72 |
| Eye Reopening Threshold | 0.84 |
| Wink Duration | 0.25 seconds |
| Scroll Activation Duration | 0.85 seconds |
| Gesture Cooldown | 0.60 seconds |
| Mouth Opening Threshold | 0.50 |
| Mouth Closing Threshold | 0.38 |
| Mouse Activation Duration | 1 second |
| Application Exit Duration | 4 seconds |
| Horizontal Movement Threshold | 35 pixels |
| Vertical Movement Threshold | 25 pixels |
| Maximum Cursor Step per Axis | 17 pixels |

These parameters can be adjusted based on individual requirements, camera placement and user comfort.

---

## Accessibility and Safety Features

### Hands-Free Operation

Users can activate, pause, control and terminate mouse operations through facial gestures after application startup.

### Personalized Calibration

Automatic calibration adjusts eye detection according to individual facial characteristics.

### Accidental Click Prevention

The system uses:

- Minimum wink duration
- Eye reopening validation
- Gesture cooldown periods
- Independent left and right eye measurements
- Continuous gesture verification

### Automatic Pause

Mouse operations are suspended when:

- No face is detected.
- Multiple faces are detected.
- Facial tracking is interrupted for an extended period.

### Adjustable Movement Sensitivity

Movement thresholds can be modified to accommodate users with limited head mobility.

### Privacy Protection

The application processes webcam frames locally and does not record or transmit video to external servers.

---

## Project Structure

```text
Mouse-Cursor-Control-Using-Facial-Movements/
│
├── hands_free.py
├── utils.py
├── .gitignore
└── README.md
```

The pretrained facial landmark model must be downloaded separately and placed inside the project directory.

### Module Description

| File | Responsibility |
|---|---|
| `hands_free.py` | Main application, calibration, gesture recognition and mouse control |
| `utils.py` | Eye Aspect Ratio and Mouth Aspect Ratio calculations |
| `shape_predictor_68_face_landmarks.dat` | External pretrained facial landmark model |
| `.gitignore` | Excludes virtual environments, cache files and external model files |
| `README.md` | Project documentation |

---

## Installation

### Prerequisites

- Python 3.10 (64-bit recommended)
- Visual Studio Code
- Webcam
- Git
- pip
- Windows 10 or Windows 11

### Step 1 — Clone the Repository

```bash
git clone https://github.com/vishnuvardhan-10/Mouse-Cursor-Control-Using-Facial-Movements.git
```

```bash
cd Mouse-Cursor-Control-Using-Facial-Movements
```

### Step 2 — Create a Virtual Environment

```powershell
py -3.10 -m venv venv
```

### Step 3 — Activate the Virtual Environment

```powershell
.\venv\Scripts\Activate.ps1
```

### Step 4 — Upgrade pip

```powershell
python -m pip install --upgrade pip
```

### Step 5 — Install Required Dependencies

```powershell
pip install numpy==1.26.4 opencv-python==4.10.0.84 pyautogui
```

### Step 6 — Install Dlib

```powershell
pip install dlib==19.24.2
```

Alternatively, if a compatible and trusted Dlib wheel is available locally for Python 3.10 on 64-bit Windows, install it using:

```powershell
pip install .\dlib-19.22.99-cp310-cp310-win_amd64.whl
```

Building Dlib from source may require CMake and Microsoft C++ Build Tools.

### Step 7 — Download the Facial Landmark Model

Download the pretrained facial landmark predictor from the official Dlib website.

**[Download 68-Point Facial Landmark Predictor](https://dlib.net/files/shape_predictor_68_face_landmarks.dat.bz2)**

Extract the downloaded file using 7-Zip or WinRAR.

Place the extracted model inside the project directory.

```text
shape_predictor_68_face_landmarks.dat
```

The pretrained model is distributed separately and is subject to its applicable usage restrictions.

### Step 8 — Run the Application

```powershell
python hands_free.py
```

Alternatively, run directly using the virtual environment:

```powershell
.\venv\Scripts\python.exe hands_free.py
```

---

## How to Use

1. Launch the application.
2. Position yourself comfortably in front of the webcam.
3. Ensure adequate lighting.
4. Look straight ahead with both eyes open.
5. Wait for automatic calibration to complete.
6. Open your mouth for approximately one second and close it.
7. Move your head to control the cursor.
8. Perform intentional eye winks to execute mouse clicks.
9. Close both eyes briefly for approximately 0.85 seconds to toggle scrolling.
10. Repeat the mouth gesture to pause mouse control.
11. Keep your mouth open for four seconds to exit the application.

---

## System Requirements

| Component | Recommended Configuration |
|---|---|
| Operating System | Windows 10 / 11 |
| Python | 3.10 (64-bit) |
| Processor | Multi-core CPU |
| RAM | 4 GB or higher |
| Camera | Integrated or external webcam |
| GPU | Dedicated GPU not required |
| Internet | Required for initial dependency and model downloads |
| Input Hardware | Standard webcam |

Actual performance depends on processor speed, camera quality, lighting conditions and facial tracking accuracy.

---

## Testing and Evaluation

The following test scenarios can be used to evaluate the system.

| Test Case | Expected Result |
|---|---|
| Face detection | Detect a single visible face |
| Eye calibration | Establish individual eye baselines |
| Left-eye wink | Perform one left-click |
| Right-eye wink | Perform one right-click |
| Natural blinking | Avoid unintended mouse clicks |
| Head movement | Move the cursor in the corresponding direction |
| Mouth opening | Activate or pause mouse control |
| Both eyes closed | Toggle scrolling mode |
| Face disappearance | Automatically pause the system |
| Multiple faces | Suspend control and reset calibration |
| Prolonged mouth opening | Terminate the application |

### Evaluation Metrics

- Face Detection Rate
- Gesture Recognition Accuracy
- False Click Rate
- Cursor Movement Precision
- Response Latency
- Frames Per Second (FPS)
- CPU Utilization
- User Task Completion Time

Physical webcam testing and user-based accessibility evaluation are required to establish measured performance.

---

## Project Highlights

- **Assistive Technology** — Designed to improve digital accessibility for individuals with limited hand mobility.
- **Hands-Free Interaction** — Supports mouse operations without physical keyboard or mouse input after launch.
- **Personalized Calibration** — Adapts eye detection to individual facial measurements.
- **Real-Time Computer Vision** — Processes continuous webcam frames and translates gestures into mouse commands.
- **Gesture Validation** — Uses temporal thresholds to reduce accidental actions.
- **Cost-Effective Design** — Uses a standard webcam without requiring specialized tracking hardware.
- **CPU-Based Processing** — Operates without a dedicated GPU.
- **Offline Execution** — Supports local operation after dependency and model installation.
- **Privacy-Conscious Design** — Processes facial information locally.

---

## Applications

- Assistive technology for individuals with physical disabilities
- Hands-free computer interaction
- Accessible digital education
- Human–Computer Interaction (HCI)
- Touchless computer navigation
- Accessibility research
- Rehabilitation technology research
- Alternative input systems

---

## Current Limitations

- Performance may vary under poor lighting conditions.
- Facial occlusion may affect landmark detection.
- Users must remain within the webcam's visible area.
- Independent eye winking may be difficult for some individuals.
- Prolonged facial gestures may cause discomfort or fatigue.
- Cursor precision depends on camera placement and movement sensitivity.
- Application startup requires a separate launch mechanism.
- Double-click and drag-and-drop gestures are not explicitly implemented.
- Real-world accessibility performance requires further user evaluation.

---

## Future Enhancements

- [ ] Implement hands-free application startup.
- [ ] Introduce voice-assisted commands.
- [ ] Integrate gaze-based cursor tracking.
- [ ] Implement dwell-based clicking for users unable to wink.
- [ ] Add double-click functionality.
- [ ] Enable drag-and-drop operations.
- [ ] Integrate a virtual on-screen keyboard.
- [ ] Develop customizable gesture profiles.
- [ ] Implement automatic cursor sensitivity adjustment.
- [ ] Introduce cursor smoothing using Kalman filtering.
- [ ] Improve performance under low-light conditions.
- [ ] Add audio feedback for recognized gestures.
- [ ] Integrate MediaPipe Face Mesh.
- [ ] Develop a standalone Windows executable.
- [ ] Conduct accessibility testing with intended users.

---

## Skills Demonstrated

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![OpenCV](https://img.shields.io/badge/OpenCV-5C3EE8?style=flat-square&logo=opencv&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-013243?style=flat-square&logo=numpy&logoColor=white)

- Artificial Intelligence
- Computer Vision
- Digital Image Processing
- Facial Landmark Detection
- Feature Extraction
- Gesture Recognition
- Machine Learning
- Real-Time Video Processing
- Human–Computer Interaction
- Python Programming
- Desktop Automation
- Assistive Technology Development
- Accessibility-Oriented Software Design

---

## References

- [OpenCV Documentation](https://docs.opencv.org/)
- [Dlib Documentation](https://dlib.net/)
- [Dlib Facial Landmark Detection](https://dlib.net/face_landmark_detection.py.html)
- [PyAutoGUI Documentation](https://pyautogui.readthedocs.io/)
- [NumPy Documentation](https://numpy.org/doc/)

### Research Foundations

- Dalal, N. and Triggs, B. (2005). *Histograms of Oriented Gradients for Human Detection*. IEEE CVPR.
- Kazemi, V. and Sullivan, J. (2014). *One Millisecond Face Alignment with an Ensemble of Regression Trees*. IEEE CVPR.
- Soukupová, T. and Čech, J. (2016). *Real-Time Eye Blink Detection Using Facial Landmarks*. Computer Vision Winter Workshop.

---

## Responsible Use

This project is developed for educational, accessibility and research purposes.

Users should test gesture recognition in a controlled environment before performing tasks involving sensitive information or irreversible operations.

The application is an experimental assistive technology prototype and has not undergone clinical validation.

The pretrained Dlib facial landmark model uses the iBUG 300-W dataset, which carries restrictions on commercial use. Review the applicable model and dataset terms before commercial deployment.

---

## Author

### Gidugupati Vishnu Vardhan

**M.Tech — Artificial Intelligence and Machine Learning**  
Osmania University, Hyderabad

**B.Tech — Information Technology**  
Gokaraju Rangaraju Institute of Engineering and Technology

[![GitHub](https://img.shields.io/badge/GitHub-vishnuvardhan--10-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/vishnuvardhan-10)

**Areas of Interest**

- Machine Learning
- Computer Vision
- Data Science


---

<div align="center">

### Built with Python, Computer Vision and Artificial Intelligence

**Making computer interaction more accessible through facial gestures.**

If you find this project useful, consider giving it a ⭐ on GitHub.

</div>