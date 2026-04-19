import os
import sys
from pathlib import Path

from kivy.app import App
from kivy.core.window import Window
from kivy.lang import Builder
from kivy.properties import (
    BooleanProperty,
    ListProperty,
    StringProperty,
)
from kivy.uix.boxlayout import BoxLayout
from kivy.utils import platform

# Ensure root modules are importable when running from the android directory
ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
if ROOT_DIR not in sys.path:
    sys.path.append(ROOT_DIR)

from core.cleaner import smart_clean
from core.transformer import detect_types
from core.analyzer import generate_summary, create_report
from file_handler import merge_files_from_paths, save_df_to_csv

KV_FILE = os.path.join(os.path.dirname(__file__), 'smartcleaner.kv')


class AndroidCleanerRoot(BoxLayout):
    status_text = StringProperty("Select one or more data files and tap Load")
    selected_paths = ListProperty([])
    preview_text = StringProperty("No preview available.")
    stats_text = StringProperty("")
    report_text = StringProperty("")
    clean = BooleanProperty(False)
    detect_types = BooleanProperty(False)
    generate_report = BooleanProperty(False)
    missing_strategy = StringProperty("drop_rows")
    default_path = StringProperty("/")
    processed_df_available = BooleanProperty(False)

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.df = None
        self.processed_df = None
        self.default_path = self.get_default_download_folder()

    def set_selected_paths(self, paths):
        self.selected_paths = paths
        count = len(paths)
        self.status_text = f"{count} file(s) selected" if count else "No file selected"
        self.report_text = ""

    def load_files(self):
        if not self.selected_paths:
            self.status_text = "Please select one or more file(s) before loading."
            return

        try:
            self.df = merge_files_from_paths(self.selected_paths)
            self.processed_df = self.df.copy()
            self.processed_df_available = True
            self.update_preview(self.processed_df)
            self.status_text = f"Loaded {len(self.selected_paths)} file(s) successfully."
        except Exception as exc:
            self.df = None
            self.processed_df = None
            self.processed_df_available = False
            self.status_text = f"Load error: {exc}"
            self.preview_text = "No preview available."
            self.stats_text = ""
            self.report_text = ""

    def update_preview(self, df):
        self.stats_text = self.build_stats(df)
        self.preview_text = self.build_preview(df)

    def build_stats(self, df):
        missing = int(df.isnull().sum().sum())
        duplicates = int(df.duplicated().sum())
        return (
            f"Rows: {len(df)}\n"
            f"Columns: {len(df.columns)}\n"
            f"Missing values: {missing}\n"
            f"Duplicates: {duplicates}"
        )

    def build_preview(self, df):
        try:
            preview_df = df.head(10).astype(str)
            return preview_df.to_string(index=False)
        except Exception:
            return "Unable to render data preview."

    def apply_processing(self):
        if self.df is None:
            self.status_text = "Load a dataset before applying processing."
            return

        self.processed_df = self.df.copy()

        try:
            if self.clean:
                self.processed_df = smart_clean(
                    self.processed_df,
                    handle_missing=self.missing_strategy,
                )

            if self.detect_types:
                self.processed_df = detect_types(self.processed_df)

            self.processed_df_available = True
            self.update_preview(self.processed_df)

            if self.generate_report:
                summary = generate_summary(self.processed_df)
                self.report_text = create_report(summary)
            else:
                self.report_text = ""

            self.status_text = "Processing completed."
        except Exception as exc:
            self.status_text = f"Processing error: {exc}"
            self.report_text = ""

    def save_processed_data(self):
        if self.processed_df is None:
            self.status_text = "No processed data available for saving."
            return

        storage_dir = self.get_app_storage_dir()
        target_path = os.path.join(storage_dir, 'cleaned_data.csv')

        try:
            saved_path = save_df_to_csv(self.processed_df, target_path)
            self.status_text = f"Saved cleaned data to: {saved_path}"
        except Exception as exc:
            self.status_text = f"Save error: {exc}"

    def get_default_download_folder(self):
        if platform == 'android':
            # Common Android downloads path for Buildozer apps
            candidate = '/sdcard/Download'
            if os.path.isdir(candidate):
                return candidate
            return '/storage/emulated/0/Download'

        # Desktop fallback
        return os.path.expanduser('~/Downloads') or '/'

    def reset_to_download_folder(self):
        self.default_path = self.get_default_download_folder()
        self.status_text = f"File chooser reset to {self.default_path}"

    def get_app_storage_dir(self):
        app = App.get_running_app()
        root_dir = app.user_data_dir if hasattr(app, 'user_data_dir') else os.path.join(ROOT_DIR, 'outputs')
        Path(root_dir).mkdir(parents=True, exist_ok=True)
        return root_dir


class SmartCleanerMobileApp(App):
    def build(self):
        Window.clearcolor = (1, 1, 1, 1)
        Builder.load_file(KV_FILE)
        return AndroidCleanerRoot()


if __name__ == '__main__':
    SmartCleanerMobileApp().run()
