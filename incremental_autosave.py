from krita import *
from PyQt5.QtCore import QTimer
import os

class IncrementalAutosave(Extension):

    def __init__(self, parent):
        super().__init__(parent)
        self.timer = QTimer()
        self.timer.timeout.connect(self.autosave)
        self.interval_minutes = 5

    def setup(self):
        pass

    def createActions(self, window):
        self.timer.start(self.interval_minutes * 60 * 1000)
        print("Incremental Autosave Plugin Started")

    def autosave(self):
        app = Krita.instance()
        doc = app.activeDocument()

        if not doc:
            return

        path = doc.fileName()
        if not path:
            return

        folder = os.path.dirname(path)
        base = os.path.splitext(os.path.basename(path))[0]
        ext = os.path.splitext(path)[1]

        # Look for existing autosaves in the same folder
        existing = [f for f in os.listdir(folder) if f.startswith(f"{base}_autosave_") and f.endswith(ext)]
        nums = []

        for f in existing:
            try:
                nums.append(int(f.split("_autosave_")[1].split(".")[0]))
            except:
                pass

        next_num = max(nums) + 1 if nums else 1

        new_file = os.path.join(
            folder,
            f"{base}_autosave_{next_num:03d}{ext}"
        )

        doc.saveAs(new_file)
        print("Autosaved:", new_file)


Krita.instance().addExtension(IncrementalAutosave(Krita.instance()))