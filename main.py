
import sys
import os
from PyQt6.QtWidgets import QApplication
from PyQt6.QtCore import QStandardPaths
from PyQt6.QtWebEngineCore import QWebEngineProfile
from browser_window import BrowserWindow

def main():
    app = QApplication(sys.argv)
    app.setApplicationName("Gemini Browser")
    
    # Persistent Storage
    storage_path = QStandardPaths.writableLocation(QStandardPaths.StandardLocation.AppLocalDataLocation)
    if not os.path.exists(storage_path):
        os.makedirs(storage_path)
        
    profile = QWebEngineProfile.defaultProfile()
    profile.setPersistentStoragePath(storage_path)
    profile.setPersistentCookiesPolicy(QWebEngineProfile.PersistentCookiesPolicy.ForcePersistentCookies)

    window = BrowserWindow()
    window.show()
    
    sys.exit(app.exec())

if __name__ == "__main__":
    main()
