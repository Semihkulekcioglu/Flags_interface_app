# -*- coding: utf-8 -*-

# Form implementation generated from reading ui file 'D:/QtÇalışmaları/QtBeginner/flag_interface.ui'
#
# Created by: PyQt5 UI code generator 5.6
#
# WARNING! All changes made in this file will be lost!

from PyQt5 import QtCore, QtGui, QtWidgets

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        MainWindow.setObjectName("MainWindow")
        MainWindow.resize(800, 600)
        self.centralwidget = QtWidgets.QWidget(MainWindow)
        self.centralwidget.setObjectName("centralwidget")
        self.label_show = QtWidgets.QLabel(self.centralwidget)
        self.label_show.setGeometry(QtCore.QRect(40, 430, 301, 31))
        font = QtGui.QFont()
        font.setPointSize(10)
        font.setBold(True)
        font.setWeight(75)
        self.label_show.setFont(font)
        self.label_show.setText("")
        self.label_show.setObjectName("label_show")
        self.frame_show = QtWidgets.QFrame(self.centralwidget)
        self.frame_show.setGeometry(QtCore.QRect(130, 40, 541, 311))
        self.frame_show.setStyleSheet("border-image: url(:/flags/flags/Germany.png);")
        self.frame_show.setFrameShape(QtWidgets.QFrame.StyledPanel)
        self.frame_show.setFrameShadow(QtWidgets.QFrame.Raised)
        self.frame_show.setObjectName("frame_show")
        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QtWidgets.QMenuBar(MainWindow)
        self.menubar.setGeometry(QtCore.QRect(0, 0, 800, 26))
        self.menubar.setObjectName("menubar")
        self.menuBayraklar = QtWidgets.QMenu(self.menubar)
        self.menuBayraklar.setObjectName("menuBayraklar")
        MainWindow.setMenuBar(self.menubar)
        self.toolBar = QtWidgets.QToolBar(MainWindow)
        self.toolBar.setIconSize(QtCore.QSize(36, 36))
        self.toolBar.setToolButtonStyle(QtCore.Qt.ToolButtonTextUnderIcon)
        self.toolBar.setObjectName("toolBar")
        MainWindow.addToolBar(QtCore.Qt.TopToolBarArea, self.toolBar)
        self.action_Almanya = QtWidgets.QAction(MainWindow)
        icon = QtGui.QIcon()
        icon.addPixmap(QtGui.QPixmap(":/flags/flags/Germany.png"), QtGui.QIcon.Normal, QtGui.QIcon.Off)
        self.action_Almanya.setIcon(icon)
        self.action_Almanya.setObjectName("action_Almanya")
        self.action_ingiltere = QtWidgets.QAction(MainWindow)
        icon1 = QtGui.QIcon()
        icon1.addPixmap(QtGui.QPixmap(":/flags/flags/United_Kingdom.png"), QtGui.QIcon.Normal, QtGui.QIcon.Off)
        self.action_ingiltere.setIcon(icon1)
        self.action_ingiltere.setObjectName("action_ingiltere")
        self.action_ABD = QtWidgets.QAction(MainWindow)
        icon2 = QtGui.QIcon()
        icon2.addPixmap(QtGui.QPixmap(":/flags/flags/United_States.png"), QtGui.QIcon.Normal, QtGui.QIcon.Off)
        self.action_ABD.setIcon(icon2)
        self.action_ABD.setObjectName("action_ABD")
        self.action_Fransa = QtWidgets.QAction(MainWindow)
        icon3 = QtGui.QIcon()
        icon3.addPixmap(QtGui.QPixmap(":/flags/flags/France.png"), QtGui.QIcon.Normal, QtGui.QIcon.Off)
        self.action_Fransa.setIcon(icon3)
        self.action_Fransa.setObjectName("action_Fransa")
        self.menuBayraklar.addAction(self.action_Almanya)
        self.menuBayraklar.addAction(self.action_ingiltere)
        self.menuBayraklar.addSeparator()
        self.menuBayraklar.addAction(self.action_ABD)
        self.menubar.addAction(self.menuBayraklar.menuAction())
        self.toolBar.addAction(self.action_Almanya)
        self.toolBar.addAction(self.action_ingiltere)
        self.toolBar.addAction(self.action_ABD)
        self.toolBar.addAction(self.action_Fransa)
        self.toolBar.addSeparator()

        self.retranslateUi(MainWindow)
        QtCore.QMetaObject.connectSlotsByName(MainWindow)

    def retranslateUi(self, MainWindow):
        _translate = QtCore.QCoreApplication.translate
        MainWindow.setWindowTitle(_translate("MainWindow", "MainWindow"))
        self.menuBayraklar.setTitle(_translate("MainWindow", "Bayraklar"))
        self.toolBar.setWindowTitle(_translate("MainWindow", "toolBar"))
        self.action_Almanya.setText(_translate("MainWindow", "Almanya"))
        self.action_Almanya.setShortcut(_translate("MainWindow", "Shift+B"))
        self.action_ingiltere.setText(_translate("MainWindow", "İngiltere"))
        self.action_ABD.setText(_translate("MainWindow", "ABD"))
        self.action_Fransa.setText(_translate("MainWindow", "Fransa"))
        self.action_Fransa.setToolTip(_translate("MainWindow", "Fransa Seçildi"))

import flags_rc
import icons_rc
