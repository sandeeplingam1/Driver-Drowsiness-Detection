Driver Drowsiness Detection System
==================================

[![Continuous Integration](https://github.com/sandeeplingam1/Driver-Drowsiness-Detection/actions/workflows/ci.yml/badge.svg)](https://github.com/sandeeplingam1/Driver-Drowsiness-Detection/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](https://opensource.org/licenses/MIT)
[![Python 3.11](https://img.shields.io/badge/python-3.11-blue.svg)](https://www.python.org/downloads/)

A computer-vision prototype for detecting indicators of driver fatigue using **MediaPipe** and **Streamlit**. Intended for research and demonstration, not as a safety-critical driving aid.

Features
--------
- **Facial Landmark Tracking**: Uses MediaPipe Face Mesh for ocular and oral landmark estimation.
- **Robust Metrics**:
    - **EAR (Eye Aspect Ratio)**: For optimized blink and sustained closure detection.
    - **MAR (Mouth Aspect Ratio)**: For early-onset fatigue detection via yawning analysis.
    - **Head Pitch Estimation**: Estimates forward head tilt, a possible fatigue indicator.
- **Modular Architecture**: Modular Python structure with comprehensive docstrings.
- **Real-time Dashboard**: Streamlit interface with live telemetry and historical trend analysis.
- **Containerized**: Full Docker support for platform-agnostic deployment.
- **Validation**: Includes a unit test suite for algorithmic checks; real-world detection accuracy has not been established here.

Tech Stack
----------
- **Core**: Python 3.11 (CI target)
- **Vision**: MediaPipe, OpenCV
- **UI**: Streamlit, Plotly
- **Math**: NumPy, SciPy
- **Audio**: Pygame
- **Testing**: Unittest
- **Deployment**: Docker

Installation and Deployment
---------------------------

Standard Installation
~~~~~~~~~~~~~~~~~~~~~
1. Clone the repository:
   ```bash
   git clone https://github.com/sandeeplingam1/Driver-Drowsiness-Detection
   cd Driver-Drowsiness-Detection
   ```
2. Install dependencies in a Python 3.11 environment:
   ```bash
   pip install -r requirements.txt
   ```
3. (Recommended) Install pre-commit hooks:
   ```bash
   pip install pre-commit
   pre-commit install
   ```

Docker Deployment (Recommended for Portability)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
To run the system in a containerized environment:
```bash
docker build -t drowsiness-detection .
docker run -p 8501:8501 --device /dev/video0:/dev/video0 drowsiness-detection
```

Usage and Operation Guide
-------------------------

Running the System
~~~~~~~~~~~~~~~~~~
To initiate the detection dashboard, execute:
```bash
streamlit run app.py
```

System Configuration
~~~~~~~~~~~~~~~~~~~~
Parameters accessible via the sidebar telemetry control:
1. **EAR Threshold**: Sensitivity for ocular closure.
2. **MAR Threshold**: Sensitivity for yawning analysis.
3. **Pitch Threshold**: Sensitivity for head-slump detection.

Automated Validation
--------------------
To run the internal logic tests:
```bash
python3 -m unittest discover tests
```

How it Works
------------
The system orchestrates three primary volumetric metrics:
- **EAR**: Measures eye aperture.
- **MAR**: Measures oral expansion.
- **Pitch**: Measures vertical head orientation.

A temporal scoring system monitors these metrics; if thresholds are breached for a configurable duration, the system dispatches visual and audible alerts to the operator.

License
-------
MIT
