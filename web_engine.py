
from PyQt6.QtWebEngineWidgets import QWebEngineView
from PyQt6.QtWebEngineCore import QWebEnginePage
from PyQt6.QtCore import pyqtSignal

class WebEngine(QWebEngineView):
    new_tab_requested = pyqtSignal(QWebEngineView)

    def __init__(self):
        super().__init__()
        # Future security/popup logic will go here
        
    def createWindow(self, type_):
        # type_ is QWebEnginePage.WebWindowType
        
        # Block popups (WebDialog is typically a popup)
        if type_ == QWebEnginePage.WebWindowType.WebDialog:
            return None
        
        # Requests for new tabs/windows (e.g. target="_blank")
        # specific handling: create a new view, signal main window to add it, and return it.
        if type_ in [QWebEnginePage.WebWindowType.WebBrowserTab, 
                     QWebEnginePage.WebWindowType.WebBrowserWindow]:
            new_view = WebEngine()
            self.new_tab_requested.emit(new_view)
            return new_view
            
        return None
