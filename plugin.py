
from qgis.PyQt.QtWidgets import QAction
from .dialog import LayoutDialog

class SmartLayoutPlugin:

    def __init__(self, iface):
        self.iface = iface
        self.action = None

    def initGui(self):
        self.action = QAction("Smart Layout Generator", self.iface.mainWindow())
        self.action.triggered.connect(self.run)
        self.iface.addPluginToMenu("Smart Layout Generator", self.action)

    def unload(self):
        self.iface.removePluginMenu("Smart Layout Generator", self.action)

    def run(self):
        dlg = LayoutDialog(self.iface)
        dlg.exec_()
