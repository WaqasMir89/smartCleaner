[app]
title = Smart Data Cleaner Mobile
package.name = smartcleaner_mobile
package.domain = org.smartcleaner
source.dir = .
source.include_exts = py,kv,csv,xlsx,xls,txt
source.include_patterns = ../core/*.py, ../utils/*.py, ../config.py
version = 1.0
requirements = python3,kivy,pandas,numpy,openpyxl
orientation = portrait
fullscreen = 0

# Android permissions and settings
android.permissions = WRITE_EXTERNAL_STORAGE,READ_EXTERNAL_STORAGE
android.api = 33
android.minapi = 21
android.ndk = 25b
android.arch = armeabi-v7a, arm64-v8a

[buildozer]
log_level = 2
warn_on_root = 1
