# Driver Drowsiness Safety (prototype)

A Streamlit and OpenCV prototype that monitors a webcam feed, displays a basic eye-detection status, plays an alert, and records locally generated alert events.

> **Safety notice:** This is an educational prototype, not a certified driver-monitoring or automotive safety system. Do not rely on it to decide whether it is safe to drive. Camera placement, lighting, glasses, face orientation, and Haar-cascade detection can all affect the output.

## What is implemented

- Streamlit dashboard with a camera control and basic event history.
- OpenCV face and eye Haar-cascade detection in the main application.
- Alert playback using a bundled WAV file.
- CSV-based local event logging.
- A separate six-landmark eye-aspect-ratio helper in `eye_detector.py`, with unit tests. The current `main.py` webcam loop uses Haar-cascade detection and does **not** use this EAR helper.

## Requirements

- Python 3.10 or 3.11 recommended.
- A webcam accessible to OpenCV.
- Audio output for the alert.

## Setup

```bash
python -m venv .venv
```

Activate the environment:

```bash
# Linux / macOS
source .venv/bin/activate

# Windows PowerShell
.venv\\Scripts\\Activate.ps1
```

Install dependencies and run:

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
streamlit run main.py
```

Open the local Streamlit URL printed in the terminal. Grant camera access where prompted by the browser/runtime.

## Tests

The eye-aspect-ratio helper has dependency-light unit tests (requires SciPy from `requirements.txt`):

```bash
python -m unittest discover -s tests -v
```

The tests cover open-eye geometry, closed-eye geometry, invalid landmark counts, and degenerate coordinates. They do not validate webcam detection accuracy or the full Streamlit application.

## Runtime data and privacy

The app writes `drowsiness_log.csv` in its working directory. Treat this as local activity data; do not commit personal recordings or logs. Camera frames are processed by the local application and are not intentionally uploaded by this project. Review any hosting or third-party environment before using a camera.

## Known limitations

- Haar-cascade eye detection is a coarse signal; failure to detect an eye is not proof that an eye is closed.
- Camera loss, poor lighting, occlusion, head pose, and eyewear can produce false alerts or missed alerts.
- The current camera loop is a prototype and has not been validated for continuous, production use.
- The included `shape_predictor_68_face_landmarks.dat` was an empty placeholder and is not required by the current Haar-cascade path; it has been removed from the repository.

## License

No explicit license is currently declared. Contact the repository owner before reusing this code in another project.
