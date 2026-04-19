# Smart Data Cleaner Mobile

This folder contains an Android-ready version of the Smart Data Cleaner app built with Kivy.

## What is included

- `main.py` — Kivy application entrypoint and mobile UI.
- `file_handler.py` — Android-compatible file loading and saving utilities.
- `smartcleaner.kv` — Kivy UI layout.
- `buildozer.spec` — Buildozer configuration for Android packaging.
- `requirements.txt` — Python dependencies for local development.

## Running locally

1. Install dependencies in a Python environment:

```bash
pip install kivy pandas numpy openpyxl
```

2. Run the mobile app locally:

```bash
python android/run_android.py
```

## Android packaging

1. Install Buildozer on Linux:

```bash
pip install buildozer
sudo apt install -y zip unzip openjdk-17-jdk python3-pip python3-venv
```

2. Change directory to the android folder:

```bash
cd android
```

3. Build and deploy to an Android device:

```bash
buildozer android debug deploy run
```

## Notes

- The Android app uses the same core cleaning and transformation modules found in the root `core/` directory.
- Selected files must be CSV, XLSX, XLS, or TXT.
- Cleaned CSV output is saved to the app's local storage directory on the device.
