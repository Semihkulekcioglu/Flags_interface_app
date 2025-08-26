import os
from PyQt5.QtWidgets import *
from PyQt5.QtGui import QIcon
from flag_interface_python import Ui_MainWindow

os.environ['QT_QPA_PLATFORM_PLUGIN_PATH'] = r".venv\Lib\site-packages\PyQt5\Qt5\plugins\platforms"
class flags(QMainWindow):

    def __init__(self):
        super().__init__()


        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

        self.ui.action_Almanya.triggered.connect(self.Almanya_selected)
        self.ui.action_ingiltere.triggered.connect(self.ingiltere_selected)
        self.ui.action_ABD.triggered.connect(self.ABD_selected)
        self.ui.action_Fransa.triggered.connect(self.Fransa_selected)

    def Almanya_selected(self):

        self.ui.label_show.setText("Almanya Seçildi")
        self.ui.label_show.setStyleSheet("color:rgb(0,0,255)")
        self.ui.frame_show.setStyleSheet("border-image: url(:/flags/flags/Germany.png)")

    def ingiltere_selected(self):

        self.ui.label_show.setText("İngiltere Seçildi")
        self.ui.label_show.setStyleSheet("color:rgb(0,0,255)")
        self.ui.frame_show.setStyleSheet("border-image: url(:/flags/flags/United_Kingdom.png)")
    def ABD_selected(self):
        self.ui.label_show.setText("ABD Seçildi")
        self.ui.label_show.setStyleSheet("color:rgb(0,0,255)")
        self.ui.frame_show.setStyleSheet("border-image: url(:/flags/flags/United_States.png)")

    def Fransa_selected(self):
        self.ui.label_show.setText("Fransa Seçildi")
        self.ui.label_show.setStyleSheet("color:rgb(0,0,255)")
        self.ui.frame_show.setStyleSheet("border-image: url(:/flags/flags/France.png)")

uygulama = QApplication([])
pencere =  flags()
pencere.show()
uygulama.exec_()


