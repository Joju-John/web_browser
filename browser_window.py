
from PyQt6.QtWidgets import (QMainWindow, QToolBar, QTabWidget, 
                            QLineEdit, QStatusBar, QWidget, QVBoxLayout)
from PyQt6.QtCore import QUrl, QSize
from PyQt6.QtGui import QAction, QIcon

from web_engine import WebEngine
from history_manager import HistoryManager, HistoryWindow

class BrowserWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Gemini Browser")
        self.setMinimumSize(1024, 768)
        
        # Tabs
        self.tabs = QTabWidget()
        self.tabs.setDocumentMode(True)
        self.tabs.setTabsClosable(True)
        self.tabs.tabCloseRequested.connect(self.close_tab)
        self.tabs.currentChanged.connect(self.current_tab_changed)
        self.setCentralWidget(self.tabs)
        
        # Toolbar
        self.create_toolbar()
        
        # Status Bar
        self.setStatusBar(QStatusBar())
        
        # Add initial tab
        self.add_new_tab(QUrl("https://www.google.com"), "New Tab")

        # History
        self.history_manager = HistoryManager()
        self.history_window = None

    def show_history(self):
        self.history_window = HistoryWindow(self.history_manager)
        self.history_window.show()

    def create_toolbar(self):
        nav_toolbar = QToolBar("Navigation")
        nav_toolbar.setIconSize(QSize(24, 24))
        self.addToolBar(nav_toolbar)
        
        # Back
        self.back_btn = QAction("Back", self)
        self.back_btn.triggered.connect(lambda: self.tabs.currentWidget().back())
        nav_toolbar.addAction(self.back_btn)
        
        # Forward
        self.forward_btn = QAction("Forward", self)
        self.forward_btn.triggered.connect(lambda: self.tabs.currentWidget().forward())
        nav_toolbar.addAction(self.forward_btn)
        
        # Reload
        self.reload_btn = QAction("Reload", self)
        self.reload_btn.triggered.connect(lambda: self.tabs.currentWidget().reload())
        nav_toolbar.addAction(self.reload_btn)
        
        # URL Bar
        self.url_bar = QLineEdit()
        self.url_bar.returnPressed.connect(self.navigate_to_url)
        nav_toolbar.addWidget(self.url_bar)

        # History Button
        self.history_btn = QAction("History", self)
        self.history_btn.triggered.connect(self.show_history)
        nav_toolbar.addAction(self.history_btn)
        
        # New Tab Button (optional, sticking to requested features for now but good for UX)
        # self.add_tab_btn = QAction("+", self)
        # self.add_tab_btn.triggered.connect(lambda: self.add_new_tab())
        # nav_toolbar.addAction(self.add_tab_btn)

    def add_new_tab(self, qurl=None, label="Blank", browser=None):
        if browser is None:
            browser = WebEngine()
            if qurl is None:
                qurl = QUrl("https://www.google.com")
            browser.setUrl(qurl)
        
        # Connect signals
        browser.urlChanged.connect(self.update_urlbar)
        browser.loadFinished.connect(lambda ok, b=browser: self.on_load_finished(ok, b))
        browser.new_tab_requested.connect(lambda new_view: self.add_new_tab(label="New Tab", browser=new_view))
        
        i = self.tabs.addTab(browser, label)
        self.tabs.setCurrentIndex(i)

    def close_tab(self, i):
        if self.tabs.count() < 2:
            return
        
        self.tabs.removeTab(i)

    def current_tab_changed(self, i):
        qurl = self.tabs.currentWidget().url()
        self.update_urlbar(qurl, self.tabs.currentWidget())
        self.update_title(self.tabs.currentWidget())

    def update_urlbar(self, q, browser=None):
        if browser != self.tabs.currentWidget():
            return
        self.url_bar.setText(q.toString())
        self.url_bar.setCursorPosition(0)

    def update_title(self, browser=None):
        # In a real app we'd parse the title from the page, 
        # but for now we'll just update when load finishes or tab changes
        if browser != self.tabs.currentWidget():
            return
        
        title = self.tabs.currentWidget().title()
        self.setWindowTitle(f"{title} - Gemini Browser")
        
        # also update tab text
        idx = self.tabs.indexOf(self.tabs.currentWidget())
        if idx >= 0:
            if len(title) > 20: 
                title = title[:20] + "..."
            self.tabs.setTabText(idx, title)

    def navigate_to_url(self):
        q = QUrl(self.url_bar.text())
        if q.scheme() == "":
            q.setScheme("http")
        
        self.tabs.currentWidget().setUrl(q)

    def on_load_finished(self, ok, browser):
        if not ok:
            return
        
        self.update_title(browser)
        
        # Log to history
        if browser.url().scheme() in ["http", "https"]:
            self.history_manager.add_visit(browser.url().toString(), browser.title())
