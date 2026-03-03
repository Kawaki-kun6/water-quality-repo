# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'form.ui'
##
## Created by: Qt User Interface Compiler version 6.10.2
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QAbstractScrollArea, QApplication, QFrame, QLabel,
    QLineEdit, QMainWindow, QProgressBar, QPushButton,
    QSizePolicy, QStackedWidget, QTabWidget, QTextBrowser,
    QToolButton, QWidget)

from circular_progressBar import CircularProgress
from half_moon_conductiveness import HalfMoonProgressCon
from half_moon_ph import HalfMoonProgressPh
from half_moon_progress import HalfMoonProgress
import rc_assets

class Ui_WaterQualityReader(object):
    def setupUi(self, WaterQualityReader):
        if not WaterQualityReader.objectName():
            WaterQualityReader.setObjectName(u"WaterQualityReader")
        WaterQualityReader.resize(1024, 600)
        self.centralwidget = QWidget(WaterQualityReader)
        self.centralwidget.setObjectName(u"centralwidget")
        self.centralwidget.setStyleSheet(u"")
        self.stackedWidget = QStackedWidget(self.centralwidget)
        self.stackedWidget.setObjectName(u"stackedWidget")
        self.stackedWidget.setGeometry(QRect(0, 0, 1024, 600))
        self.stackedWidget.setStyleSheet(u"QTextBrowser#maintext,#textBrowser,#loadingLabel{\n"
"	background-color: transparent;\n"
"	border: none;\n"
"}\n"
"\n"
"QProgressBar#progressBar {\n"
"    background-color: #00aaff;\n"
"	border: 1px;\n"
"    border-radius: 8px;  \n"
"	text-align: center;\n"
"}\n"
"\n"
"QProgressBar::chunk {\n"
"    background-color: #0000ff; \n"
"	border-radius: 8px; \n"
"}\n"
"\n"
"QProgressBar::item {\n"
"    background-color: #00aaff;\n"
"    padding: 2px; \n"
"	margin: 1px;\n"
"}\n"
"\n"
"")
        self.stackedWidget.setFrameShadow(QFrame.Shadow.Sunken)
        self.main = QWidget()
        self.main.setObjectName(u"main")
        self.main.setStyleSheet(u"QWidget#main{\n"
"	background-image: url(:/programs/assets/img/ocean-cover.jpg);\n"
"}")
        self.maintext = QTextBrowser(self.main)
        self.maintext.setObjectName(u"maintext")
        self.maintext.setGeometry(QRect(140, 40, 741, 281))
        self.maintext.setAutoFillBackground(False)
        self.maintext.setStyleSheet(u"")
        self.maintext.setFrameShape(QFrame.Shape.NoFrame)
        self.maintext.setFrameShadow(QFrame.Shadow.Raised)
        self.textBrowser = QTextBrowser(self.main)
        self.textBrowser.setObjectName(u"textBrowser")
        self.textBrowser.setGeometry(QRect(260, 320, 511, 241))
        self.textBrowser.setStyleSheet(u"")
        self.textBrowser.setFrameShape(QFrame.Shape.NoFrame)
        self.progressBar = QProgressBar(self.main)
        self.progressBar.setObjectName(u"progressBar")
        self.progressBar.setGeometry(QRect(60, 540, 901, 31))
        font = QFont()
        font.setPointSize(16)
        font.setBold(True)
        font.setKerning(False)
        self.progressBar.setFont(font)
        self.progressBar.setFocusPolicy(Qt.FocusPolicy.StrongFocus)
        self.progressBar.setContextMenuPolicy(Qt.ContextMenuPolicy.DefaultContextMenu)
        self.progressBar.setAutoFillBackground(False)
        self.progressBar.setStyleSheet(u"")
        self.progressBar.setMinimum(0)
        self.progressBar.setValue(0)
        self.progressBar.setTextVisible(True)
        self.progressBar.setOrientation(Qt.Orientation.Horizontal)
        self.progressBar.setInvertedAppearance(False)
        self.progressBar.setTextDirection(QProgressBar.Direction.BottomToTop)
        self.loadingLabel = QTextBrowser(self.main)
        self.loadingLabel.setObjectName(u"loadingLabel")
        self.loadingLabel.setGeometry(QRect(305, 500, 411, 31))
        font1 = QFont()
        font1.setFamilies([u"Nunito Sans"])
        font1.setPointSize(16)
        font1.setWeight(QFont.Light)
        font1.setItalic(False)
        font1.setKerning(False)
        self.loadingLabel.setFont(font1)
        self.loadingLabel.setStyleSheet(u"")
        self.loadingLabel.setFrameShape(QFrame.Shape.NoFrame)
        self.loadingLabel.setVerticalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        self.loadingLabel.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        self.loadingLabel.setSizeAdjustPolicy(QAbstractScrollArea.SizeAdjustPolicy.AdjustToContents)
        self.loadingLabel.setMarkdown(u"Raspberry Pi\n"
"\n"
"")
        self.stackedWidget.addWidget(self.main)
        self.secondary = QWidget()
        self.secondary.setObjectName(u"secondary")
        self.secondary.setStyleSheet(u"QWidget#secondary{\n"
"	background-color: rgb(0, 88, 132);\n"
"}")
        self.tabWidget = QTabWidget(self.secondary)
        self.tabWidget.setObjectName(u"tabWidget")
        self.tabWidget.setGeometry(QRect(10, 49, 1001, 541))
        font2 = QFont()
        font2.setPointSize(20)
        self.tabWidget.setFont(font2)
        self.tabWidget.setStyleSheet(u"QTabBar {\n"
"    border: none;\n"
"    background: transparent;\n"
"	font: 700 22pt \"Cantarell\";\n"
"}\n"
"\n"
"QWidget#menu, QWidget#settings, QWidget#cloud {\n"
"    background-color: rgb(0, 144, 216);\n"
"}\n"
"\n"
"QWidget#menu{\n"
"	border-top-left-radius: 8px;\n"
"	border-top-right-radius: 8px;\n"
"	border-bottom-right-radius: 8px;\n"
"}\n"
"\n"
"QWidget#settings{\n"
"	border-top-left-radius: 8px;\n"
"	border-top-right-radius: 8px;\n"
"	border-bottom-right-radius: 8px;\n"
"	border-bottom-left-radius: 8px;\n"
"}\n"
"\n"
"QTabBar::base {\n"
"    border: none;\n"
"    background: transparent;\n"
"}\n"
"\n"
"QTabBar::tab {\n"
"	background-color: rgb(0, 99, 148);\n"
"    color: black;\n"
"    padding: 8px 14px;\n"
"	border-bottom-left-radius: 8px;\n"
"	border-bottom-right-radius: 8px;\n"
"    margin-top: 2px;\n"
"	color: rgb(255, 255, 255);\n"
"}\n"
"\n"
"QTabBar::tab:selected {\n"
"	background-color: rgb(0, 144, 216);\n"
"    border-color: #444;\n"
"    margin-top: 0px;              \n"
"}\n"
"\n"
"")
        self.tabWidget.setTabPosition(QTabWidget.TabPosition.South)
        self.tabWidget.setTabShape(QTabWidget.TabShape.Rounded)
        self.tabWidget.setIconSize(QSize(25, 25))
        self.tabWidget.setElideMode(Qt.TextElideMode.ElideLeft)
        self.tabWidget.setDocumentMode(True)
        self.tabWidget.setTabsClosable(False)
        self.tabWidget.setMovable(False)
        self.tabWidget.setTabBarAutoHide(False)
        self.menu = QWidget()
        self.menu.setObjectName(u"menu")
        self.menu.setStyleSheet(u"")
        self.widget_1 = QWidget(self.menu)
        self.widget_1.setObjectName(u"widget_1")
        self.widget_1.setGeometry(QRect(370, 20, 191, 451))
        self.widget_1.setStyleSheet(u"QWidget#widget_1{\n"
"	background-color: rgb(0, 94, 141);\n"
"	border-radius: 8px;\n"
"}\n"
"\n"
"QTextBrowser#sensorLabel1,#resultLabel2{\n"
"	background-color: transparent;\n"
"}")
        self.phLevel = HalfMoonProgressPh(self.widget_1)
        self.phLevel.setObjectName(u"phLevel")
        self.phLevel.setGeometry(QRect(20, 100, 151, 151))
        self.phLevel.setStyleSheet(u"")
        self.timer1 = CircularProgress(self.phLevel)
        self.timer1.setObjectName(u"timer1")
        self.timer1.setGeometry(QRect(20, 19, 111, 111))
        self.timer1.setStyleSheet(u"")
        self.sensorLabel1 = QTextBrowser(self.widget_1)
        self.sensorLabel1.setObjectName(u"sensorLabel1")
        self.sensorLabel1.setGeometry(QRect(10, 10, 171, 91))
        self.sensorLabel1.setStyleSheet(u"color: rgb(255, 255, 255);")
        self.resultLabel2 = QTextBrowser(self.widget_1)
        self.resultLabel2.setObjectName(u"resultLabel2")
        self.resultLabel2.setGeometry(QRect(20, 340, 151, 91))
        self.resultLabel2.setStyleSheet(u"color: rgb(255, 255, 255);")
        self.timestamp1 = QLabel(self.widget_1)
        self.timestamp1.setObjectName(u"timestamp1")
        self.timestamp1.setGeometry(QRect(60, 240, 70, 31))
        self.timestamp1.setStyleSheet(u"font: 500 14pt \"Cantarell\";\n"
"color: rgb(0, 200, 83);")
        self.label_8 = QLabel(self.widget_1)
        self.label_8.setObjectName(u"label_8")
        self.label_8.setGeometry(QRect(40, 310, 111, 22))
        self.label_8.setStyleSheet(u"font: 700 18pt \"Noto Sans Mono\";\n"
"color: rgb(255, 255, 255);")
        self.widget_2 = QWidget(self.menu)
        self.widget_2.setObjectName(u"widget_2")
        self.widget_2.setGeometry(QRect(580, 20, 191, 451))
        self.widget_2.setStyleSheet(u"QWidget#widget_2{\n"
"	border-radius: 8px;\n"
"	background-color: rgb(0, 94, 141);\n"
"}\n"
"\n"
"QTextBrowser#sensorLabel2,#resultLabel3{\n"
"	background-color: transparent;\n"
"}")
        self.salinityLevel = HalfMoonProgressCon(self.widget_2)
        self.salinityLevel.setObjectName(u"salinityLevel")
        self.salinityLevel.setGeometry(QRect(20, 100, 151, 151))
        self.salinityLevel.setStyleSheet(u"")
        self.timer2 = CircularProgress(self.salinityLevel)
        self.timer2.setObjectName(u"timer2")
        self.timer2.setGeometry(QRect(20, 20, 111, 111))
        self.sensorLabel2 = QTextBrowser(self.widget_2)
        self.sensorLabel2.setObjectName(u"sensorLabel2")
        self.sensorLabel2.setGeometry(QRect(10, 10, 171, 91))
        self.sensorLabel2.setStyleSheet(u"color: rgb(255, 255, 255);")
        self.resultLabel3 = QTextBrowser(self.widget_2)
        self.resultLabel3.setObjectName(u"resultLabel3")
        self.resultLabel3.setGeometry(QRect(20, 340, 151, 91))
        self.resultLabel3.setStyleSheet(u"color: rgb(255, 255, 255);")
        self.timestamp2 = QLabel(self.widget_2)
        self.timestamp2.setObjectName(u"timestamp2")
        self.timestamp2.setGeometry(QRect(60, 240, 70, 31))
        self.timestamp2.setStyleSheet(u"font: 500 14pt \"Cantarell\";\n"
"color: rgb(0, 200, 83);")
        self.label_9 = QLabel(self.widget_2)
        self.label_9.setObjectName(u"label_9")
        self.label_9.setGeometry(QRect(40, 310, 111, 22))
        self.label_9.setStyleSheet(u"font: 700 18pt \"Noto Sans Mono\";\n"
"color: rgb(255, 255, 255);")
        self.widget_3 = QWidget(self.menu)
        self.widget_3.setObjectName(u"widget_3")
        self.widget_3.setGeometry(QRect(790, 20, 191, 451))
        self.widget_3.setStyleSheet(u"QWidget#widget_3{\n"
"	border-radius: 8px;\n"
"	background-color: rgb(0, 94, 141);\n"
"}\n"
"\n"
"QTextBrowser#sensorLabel3,#resultLabel4{\n"
"	background-color: transparent;\n"
"}")
        self.temperatureLevel = HalfMoonProgress(self.widget_3)
        self.temperatureLevel.setObjectName(u"temperatureLevel")
        self.temperatureLevel.setGeometry(QRect(20, 100, 151, 151))
        self.temperatureLevel.setStyleSheet(u"")
        self.timer3 = CircularProgress(self.temperatureLevel)
        self.timer3.setObjectName(u"timer3")
        self.timer3.setGeometry(QRect(20, 20, 111, 111))
        self.sensorLabel3 = QTextBrowser(self.widget_3)
        self.sensorLabel3.setObjectName(u"sensorLabel3")
        self.sensorLabel3.setGeometry(QRect(10, 10, 171, 91))
        self.sensorLabel3.setStyleSheet(u"color: rgb(255, 255, 255);")
        self.resultLabel4 = QTextBrowser(self.widget_3)
        self.resultLabel4.setObjectName(u"resultLabel4")
        self.resultLabel4.setGeometry(QRect(20, 340, 151, 91))
        self.resultLabel4.setStyleSheet(u"color: rgb(255, 255, 255);")
        self.timestamp3 = QLabel(self.widget_3)
        self.timestamp3.setObjectName(u"timestamp3")
        self.timestamp3.setGeometry(QRect(60, 240, 70, 31))
        self.timestamp3.setStyleSheet(u"font: 500 14pt \"Cantarell\";\n"
"color: rgb(0, 200, 83);")
        self.label_14 = QLabel(self.widget_3)
        self.label_14.setObjectName(u"label_14")
        self.label_14.setGeometry(QRect(40, 310, 111, 22))
        self.label_14.setStyleSheet(u"font: 700 18pt \"Noto Sans Mono\";\n"
"color: rgb(255, 255, 255);")
        self.startReading = QPushButton(self.menu)
        self.startReading.setObjectName(u"startReading")
        self.startReading.setGeometry(QRect(100, 390, 161, 51))
        font3 = QFont()
        font3.setFamilies([u"Cantarell"])
        font3.setPointSize(16)
        font3.setBold(True)
        font3.setItalic(False)
        self.startReading.setFont(font3)
        self.startReading.setStyleSheet(u"QPushButton{\n"
"	font: 700 16pt \"Cantarell\";\n"
"	background-color: rgb(0, 85, 255);\n"
"	border-radius: 15px;\n"
"	color: rgb(255, 255, 255);\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"	background-color: rgb(85, 0, 127);\n"
"}")
        self.startReading.setCheckable(False)
        self.startReading.setAutoRepeat(True)
        self.startReading.setAutoDefault(True)
        self.startReading.setFlat(False)
        self.label = QLabel(self.menu)
        self.label.setObjectName(u"label")
        self.label.setGeometry(QRect(120, 100, 121, 211))
        self.label.setStyleSheet(u"background-color: rgb(255, 255, 255);\n"
"border-radius: 18px;")
        self.animatedMenu = QLabel(self.menu)
        self.animatedMenu.setObjectName(u"animatedMenu")
        self.animatedMenu.setGeometry(QRect(0, -30, 371, 421))
        self.animatedMenu.setStyleSheet(u"QLabel#label{\n"
"	background-color: transparent;\n"
"}")
        icon = QIcon()
        icon.addFile(u":/programs/assets/icons/quality.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.tabWidget.addTab(self.menu, icon, "")
        self.settings = QWidget()
        self.settings.setObjectName(u"settings")
        self.settings.setStyleSheet(u"")
        self.materialsStack = QStackedWidget(self.settings)
        self.materialsStack.setObjectName(u"materialsStack")
        self.materialsStack.setGeometry(QRect(160, 0, 841, 491))
        self.sensors_page = QWidget()
        self.sensors_page.setObjectName(u"sensors_page")
        self.sensors_page.setStyleSheet(u"background-color: rgb(0, 127, 190);")
        self.materialsStack.addWidget(self.sensors_page)
        self.network_page = QWidget()
        self.network_page.setObjectName(u"network_page")
        self.network_page.setStyleSheet(u"background-color: rgb(0, 127, 190);")
        self.label_2 = QLabel(self.network_page)
        self.label_2.setObjectName(u"label_2")
        self.label_2.setGeometry(QRect(10, 10, 421, 71))
        self.label_2.setStyleSheet(u"font: 700 25pt \"Source Code Pro\";")
        self.lineEdit = QLineEdit(self.network_page)
        self.lineEdit.setObjectName(u"lineEdit")
        self.lineEdit.setGeometry(QRect(20, 120, 521, 71))
        font4 = QFont()
        font4.setPointSize(22)
        self.lineEdit.setFont(font4)
        self.lineEdit.setStyleSheet(u"background-color: rgb(158, 158, 158);\n"
"border-radius: 20px;\n"
"padding-left: 10px;")
        self.reconnectButton = QPushButton(self.network_page)
        self.reconnectButton.setObjectName(u"reconnectButton")
        self.reconnectButton.setGeometry(QRect(560, 120, 171, 71))
        self.reconnectButton.setStyleSheet(u"QPushButton{\n"
"	font: 18pt \"GFS Didot Classic\";\n"
"	border-radius: 12px;\n"
"	background-color: rgb(0, 101, 152);\n"
"	color: rgb(255, 255, 255);\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"	background-color: rgb(85, 0, 127);\n"
"}")
        self.label_3 = QLabel(self.network_page)
        self.label_3.setObjectName(u"label_3")
        self.label_3.setGeometry(QRect(50, 200, 161, 41))
        font5 = QFont()
        font5.setPointSize(16)
        self.label_3.setFont(font5)
        self.label_3.setStyleSheet(u"")
        self.label_4 = QLabel(self.network_page)
        self.label_4.setObjectName(u"label_4")
        self.label_4.setGeometry(QRect(10, 270, 471, 71))
        self.label_4.setStyleSheet(u"font: 700 25pt \"Source Code Pro\";")
        self.netSelectButton = QPushButton(self.network_page)
        self.netSelectButton.setObjectName(u"netSelectButton")
        self.netSelectButton.setGeometry(QRect(40, 360, 151, 51))
        self.netSelectButton.setStyleSheet(u"QPushButton{\n"
"	font: 12pt \"GFS Didot Classic\";\n"
"	border-radius: 12px;\n"
"	background-color: rgb(0, 101, 152);\n"
"	color: rgb(255, 255, 255);\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"	background-color: rgb(85, 0, 127);\n"
"}")
        self.materialsStack.addWidget(self.network_page)
        self.battery_page = QWidget()
        self.battery_page.setObjectName(u"battery_page")
        self.battery_page.setStyleSheet(u"background-color: rgb(0, 127, 190);")
        self.Battery = QProgressBar(self.battery_page)
        self.Battery.setObjectName(u"Battery")
        self.Battery.setGeometry(QRect(560, 90, 191, 301))
        self.Battery.setStyleSheet(u"QProgressBar {\n"
"    border-radius: 15px;         \n"
"	background-color: rgb(255, 255, 255);\n"
"    text-align: center;\n"
"}\n"
"\n"
"QProgressBar::chunk {\n"
"    background-color: #4CAF50; \n"
"	border-top-left-radius: 0px;\n"
"	border-top-right-radius: 0px; \n"
"	border-bottom-left-radius: 15px;\n"
"	border-bottom-right-radius: 15px;       \n"
"}")
        self.Battery.setValue(24)
        self.Battery.setTextVisible(False)
        self.Battery.setOrientation(Qt.Orientation.Vertical)
        self.Battery.setTextDirection(QProgressBar.Direction.BottomToTop)
        self.label_5 = QLabel(self.battery_page)
        self.label_5.setObjectName(u"label_5")
        self.label_5.setGeometry(QRect(80, 120, 251, 31))
        self.label_5.setStyleSheet(u"QLabel{\n"
"	font: 700 20pt \"Liberation Mono\";\n"
"	color: rgb(255, 255, 255);\n"
"}")
        self.label_10 = QLabel(self.battery_page)
        self.label_10.setObjectName(u"label_10")
        self.label_10.setGeometry(QRect(110, 190, 221, 31))
        self.label_10.setStyleSheet(u"QLabel{\n"
"	font: 700 20pt \"Liberation Mono\";\n"
"	color: rgb(255, 255, 255);\n"
"}")
        self.label_11 = QLabel(self.battery_page)
        self.label_11.setObjectName(u"label_11")
        self.label_11.setGeometry(QRect(80, 260, 251, 31))
        self.label_11.setStyleSheet(u"QLabel{\n"
"	font: 700 20pt \"Liberation Mono\";\n"
"	color: rgb(255, 255, 255);\n"
"}")
        self.label_12 = QLabel(self.battery_page)
        self.label_12.setObjectName(u"label_12")
        self.label_12.setGeometry(QRect(140, 330, 191, 31))
        self.label_12.setStyleSheet(u"QLabel{\n"
"	font: 700 20pt \"Liberation Mono\";\n"
"	color: rgb(255, 255, 255);\n"
"}")
        self.voltage = QLabel(self.battery_page)
        self.voltage.setObjectName(u"voltage")
        self.voltage.setGeometry(QRect(360, 120, 181, 31))
        self.voltage.setStyleSheet(u"QLabel{\n"
"	font: 700 20pt \"Liberation Mono\";\n"
"	color: rgb(255, 255, 255);\n"
"}")
        self.shunt = QLabel(self.battery_page)
        self.shunt.setObjectName(u"shunt")
        self.shunt.setGeometry(QRect(360, 190, 181, 31))
        self.shunt.setStyleSheet(u"QLabel{\n"
"	font: 700 20pt \"Liberation Mono\";\n"
"	color: rgb(255, 255, 255);\n"
"}")
        self.current = QLabel(self.battery_page)
        self.current.setObjectName(u"current")
        self.current.setGeometry(QRect(360, 260, 181, 31))
        self.current.setStyleSheet(u"QLabel{\n"
"	font: 700 20pt \"Liberation Mono\";\n"
"	color: rgb(255, 255, 255);\n"
"}")
        self.power = QLabel(self.battery_page)
        self.power.setObjectName(u"power")
        self.power.setGeometry(QRect(360, 330, 181, 31))
        self.power.setStyleSheet(u"QLabel{\n"
"	font: 700 20pt \"Liberation Mono\";\n"
"	color: rgb(255, 255, 255);\n"
"}")
        self.batName = QLabel(self.battery_page)
        self.batName.setObjectName(u"batName")
        self.batName.setGeometry(QRect(30, 30, 371, 31))
        self.batName.setStyleSheet(u"QLabel{\n"
"	font: 700 24pt \"Liberation Mono\";\n"
"	color: rgb(255, 255, 255);\n"
"}")
        self.label_6 = QLabel(self.battery_page)
        self.label_6.setObjectName(u"label_6")
        self.label_6.setGeometry(QRect(570, 410, 181, 41))
        self.label_6.setStyleSheet(u"QLabel{\n"
"	font: 500 16pt \"Liberation Mono\";\n"
"	color: rgb(255, 255, 255);\n"
"}")
        self.label_7 = QLabel(self.battery_page)
        self.label_7.setObjectName(u"label_7")
        self.label_7.setGeometry(QRect(620, 70, 70, 22))
        self.label_7.setStyleSheet(u"background-color: rgb(255, 255, 255);\n"
"border-top-left-radius: 15px;\n"
"border-top-right-radius: 15px; \n"
"border-bottom-left-radius: 0px;\n"
"border-bottom-right-radius: 0px;     ")
        self.label_13 = QLabel(self.battery_page)
        self.label_13.setObjectName(u"label_13")
        self.label_13.setGeometry(QRect(220, 400, 111, 31))
        self.label_13.setStyleSheet(u"QLabel{\n"
"	font: 700 20pt \"Liberation Mono\";\n"
"	color: rgb(255, 255, 255);\n"
"}")
        self.charging = QLabel(self.battery_page)
        self.charging.setObjectName(u"charging")
        self.charging.setGeometry(QRect(360, 400, 181, 31))
        self.charging.setStyleSheet(u"QLabel{\n"
"	font: 700 20pt \"Liberation Mono\";\n"
"	color: rgb(255, 255, 255);\n"
"}")
        self.chargingIndicator1 = QToolButton(self.battery_page)
        self.chargingIndicator1.setObjectName(u"chargingIndicator1")
        self.chargingIndicator1.setEnabled(False)
        self.chargingIndicator1.setGeometry(QRect(600, 130, 111, 231))
        self.chargingIndicator1.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        self.chargingIndicator1.setStyleSheet(u"QToolButton#chargingIndicator1{\n"
"	background-color: transparent;\n"
"}")
        icon1 = QIcon()
        icon1.addFile(u":/programs/assets/icons/lightning.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.chargingIndicator1.setIcon(icon1)
        self.chargingIndicator1.setIconSize(QSize(100, 100))
        self.chargingIndicator1.setAutoRaise(True)
        self.chargingIndicator1.setArrowType(Qt.ArrowType.NoArrow)
        self.materialsStack.addWidget(self.battery_page)
        icon2 = QIcon()
        icon2.addFile(u":/programs/assets/icons/cogwheel.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.tabWidget.addTab(self.settings, icon2, "")
        self.progressBar_2 = QProgressBar(self.secondary)
        self.progressBar_2.setObjectName(u"progressBar_2")
        self.progressBar_2.setGeometry(QRect(930, 10, 61, 31))
        font6 = QFont()
        font6.setFamilies([u"Titillium Web"])
        font6.setPointSize(17)
        font6.setBold(False)
        self.progressBar_2.setFont(font6)
        self.progressBar_2.setStyleSheet(u"QProgressBar#progressBar_2 {\n"
"	border-radius: 9px;\n"
"    text-align: center;\n"
"	color: rgb(0, 0, 0);\n"
"}\n"
"\n"
"QProgressBar#progressBar_2::chunk {\n"
"    background-color: rgb(0, 144, 216);\n"
"    margin-top: 2px;\n"
"	margin-left: 2px;\n"
"	margin-bottom: 2px;\n"
"	margin-right: 3px;\n"
"}\n"
"")
        self.progressBar_2.setValue(35)
        self.progressBar_2.setTextVisible(False)
        self.progressBar_3 = QProgressBar(self.secondary)
        self.progressBar_3.setObjectName(u"progressBar_3")
        self.progressBar_3.setGeometry(QRect(990, 10, 16, 31))
        self.progressBar_3.setStyleSheet(u"QProgressBar#progressBar_3 {\n"
"	border-top: 9px solid rgb(0, 88, 132);\n"
"	border-bottom: 9px solid rgb(0, 88, 132);\n"
"	border-right: 12px solid rgb(0, 88, 132);\n"
"	background-color: rgb(255, 255, 255);\n"
"    text-align: center;\n"
"	color: rgb(255, 255, 255);\n"
"}\n"
"")
        self.progressBar_3.setValue(0)
        self.progressBar_3.setTextVisible(False)
        self.chargingIndicator = QToolButton(self.secondary)
        self.chargingIndicator.setObjectName(u"chargingIndicator")
        self.chargingIndicator.setGeometry(QRect(950, 10, 27, 31))
        self.chargingIndicator.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        self.chargingIndicator.setStyleSheet(u"QToolButton#chargingIndicator{\n"
"	background-color: transparent;\n"
"}")
        self.chargingIndicator.setIcon(icon1)
        self.chargingIndicator.setIconSize(QSize(50, 50))
        self.chargingIndicator.setPopupMode(QToolButton.ToolButtonPopupMode.DelayedPopup)
        self.chargingIndicator.setAutoRaise(True)
        self.chargingIndicator.setArrowType(Qt.ArrowType.NoArrow)
        self.percentage = QLabel(self.secondary)
        self.percentage.setObjectName(u"percentage")
        self.percentage.setGeometry(QRect(869, 10, 56, 31))
        self.percentage.setStyleSheet(u"QLabel#percentage{\n"
"	background-color: transparent;\n"
"	color: rgb(255, 255, 255);\n"
"	font: 700 16pt \"Noto Sans Mono\";\n"
"}")
        self.stackedWidget.addWidget(self.secondary)
        WaterQualityReader.setCentralWidget(self.centralwidget)

        self.retranslateUi(WaterQualityReader)

        self.stackedWidget.setCurrentIndex(1)
        self.tabWidget.setCurrentIndex(0)
        self.materialsStack.setCurrentIndex(2)


        QMetaObject.connectSlotsByName(WaterQualityReader)
    # setupUi

    def retranslateUi(self, WaterQualityReader):
        WaterQualityReader.setWindowTitle(QCoreApplication.translate("WaterQualityReader", u"WaterQualityReader", None))
        self.maintext.setMarkdown(QCoreApplication.translate("WaterQualityReader", u"![image](:/programs/assets/img/raspberry-pi.png)**Raspberry Pi-Powered Seawater\n"
"Qaulity Sensor**\n"
"\n"
"", None))
        self.maintext.setHtml(QCoreApplication.translate("WaterQualityReader", u"<!DOCTYPE HTML PUBLIC \"-//W3C//DTD HTML 4.0//EN\" \"http://www.w3.org/TR/REC-html40/strict.dtd\">\n"
"<html><head><meta name=\"qrichtext\" content=\"1\" /><meta charset=\"utf-8\" /><style type=\"text/css\">\n"
"p, li { white-space: pre-wrap; }\n"
"hr { height: 1px; border-width: 0; }\n"
"li.unchecked::marker { content: \"\\2610\"; }\n"
"li.checked::marker { content: \"\\2612\"; }\n"
"</style></head><body style=\" font-family:'Nunito Sans'; font-size:12pt; font-weight:300; font-style:normal;\">\n"
"<p align=\"center\" style=\" margin-top:8px; margin-bottom:8px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><img src=\":/programs/assets/img/raspberry-pi.png\" alt=\"image\" /><span style=\" font-size:48pt; font-weight:700;\">Raspberry Pi-Powered Seawater Qaulity Sensor</span></p></body></html>", None))
        self.textBrowser.setHtml(QCoreApplication.translate("WaterQualityReader", u"<!DOCTYPE HTML PUBLIC \"-//W3C//DTD HTML 4.0//EN\" \"http://www.w3.org/TR/REC-html40/strict.dtd\">\n"
"<html><head><meta name=\"qrichtext\" content=\"1\" /><meta charset=\"utf-8\" /><style type=\"text/css\">\n"
"p, li { white-space: pre-wrap; }\n"
"hr { height: 1px; border-width: 0; }\n"
"li.unchecked::marker { content: \"\\2610\"; }\n"
"li.checked::marker { content: \"\\2612\"; }\n"
"</style></head><body style=\" font-family:'Nunito Sans'; font-size:12pt; font-weight:300; font-style:normal;\">\n"
"<p align=\"center\" style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-size:26pt; font-weight:700;\">for Salinity, pH, and Temperature Testing </span></p></body></html>", None))
        self.loadingLabel.setHtml(QCoreApplication.translate("WaterQualityReader", u"<!DOCTYPE HTML PUBLIC \"-//W3C//DTD HTML 4.0//EN\" \"http://www.w3.org/TR/REC-html40/strict.dtd\">\n"
"<html><head><meta name=\"qrichtext\" content=\"1\" /><meta charset=\"utf-8\" /><style type=\"text/css\">\n"
"p, li { white-space: pre-wrap; }\n"
"hr { height: 1px; border-width: 0; }\n"
"li.unchecked::marker { content: \"\\2610\"; }\n"
"li.checked::marker { content: \"\\2612\"; }\n"
"</style></head><body style=\" font-family:'Nunito Sans'; font-size:16pt; font-weight:300; font-style:normal;\">\n"
"<p align=\"center\" style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\">Raspberry Pi</p></body></html>", None))
        self.sensorLabel1.setHtml(QCoreApplication.translate("WaterQualityReader", u"<!DOCTYPE HTML PUBLIC \"-//W3C//DTD HTML 4.0//EN\" \"http://www.w3.org/TR/REC-html40/strict.dtd\">\n"
"<html><head><meta name=\"qrichtext\" content=\"1\" /><meta charset=\"utf-8\" /><style type=\"text/css\">\n"
"p, li { white-space: pre-wrap; }\n"
"hr { height: 1px; border-width: 0; }\n"
"li.unchecked::marker { content: \"\\2610\"; }\n"
"li.checked::marker { content: \"\\2612\"; }\n"
"</style></head><body style=\" font-family:'Nunito Sans'; font-size:12pt; font-weight:300; font-style:normal;\">\n"
"<p align=\"center\" style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-size:20pt; font-weight:700;\">pH</span></p>\n"
"<p align=\"center\" style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-size:20pt; font-weight:700;\">Level</span></p></body></html>", None))
        self.resultLabel2.setHtml(QCoreApplication.translate("WaterQualityReader", u"<!DOCTYPE HTML PUBLIC \"-//W3C//DTD HTML 4.0//EN\" \"http://www.w3.org/TR/REC-html40/strict.dtd\">\n"
"<html><head><meta name=\"qrichtext\" content=\"1\" /><meta charset=\"utf-8\" /><style type=\"text/css\">\n"
"p, li { white-space: pre-wrap; }\n"
"hr { height: 1px; border-width: 0; }\n"
"li.unchecked::marker { content: \"\\2610\"; }\n"
"li.checked::marker { content: \"\\2612\"; }\n"
"</style></head><body style=\" font-family:'Nunito Sans'; font-size:12pt; font-weight:300; font-style:normal;\">\n"
"<p align=\"center\" style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><br /></p></body></html>", None))
        self.timestamp1.setText("")
        self.label_8.setText(QCoreApplication.translate("WaterQualityReader", u"Results:", None))
        self.sensorLabel2.setHtml(QCoreApplication.translate("WaterQualityReader", u"<!DOCTYPE HTML PUBLIC \"-//W3C//DTD HTML 4.0//EN\" \"http://www.w3.org/TR/REC-html40/strict.dtd\">\n"
"<html><head><meta name=\"qrichtext\" content=\"1\" /><meta charset=\"utf-8\" /><style type=\"text/css\">\n"
"p, li { white-space: pre-wrap; }\n"
"hr { height: 1px; border-width: 0; }\n"
"li.unchecked::marker { content: \"\\2610\"; }\n"
"li.checked::marker { content: \"\\2612\"; }\n"
"</style></head><body style=\" font-family:'Nunito Sans'; font-size:12pt; font-weight:300; font-style:normal;\">\n"
"<p align=\"center\" style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-size:20pt; font-weight:700;\">Salinity</span></p>\n"
"<p align=\"center\" style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-size:20pt; font-weight:700;\">Level</span></p></body></html>", None))
        self.resultLabel3.setHtml(QCoreApplication.translate("WaterQualityReader", u"<!DOCTYPE HTML PUBLIC \"-//W3C//DTD HTML 4.0//EN\" \"http://www.w3.org/TR/REC-html40/strict.dtd\">\n"
"<html><head><meta name=\"qrichtext\" content=\"1\" /><meta charset=\"utf-8\" /><style type=\"text/css\">\n"
"p, li { white-space: pre-wrap; }\n"
"hr { height: 1px; border-width: 0; }\n"
"li.unchecked::marker { content: \"\\2610\"; }\n"
"li.checked::marker { content: \"\\2612\"; }\n"
"</style></head><body style=\" font-family:'Nunito Sans'; font-size:12pt; font-weight:300; font-style:normal;\">\n"
"<p align=\"center\" style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><br /></p></body></html>", None))
        self.timestamp2.setText("")
        self.label_9.setText(QCoreApplication.translate("WaterQualityReader", u"Results:", None))
        self.sensorLabel3.setHtml(QCoreApplication.translate("WaterQualityReader", u"<!DOCTYPE HTML PUBLIC \"-//W3C//DTD HTML 4.0//EN\" \"http://www.w3.org/TR/REC-html40/strict.dtd\">\n"
"<html><head><meta name=\"qrichtext\" content=\"1\" /><meta charset=\"utf-8\" /><style type=\"text/css\">\n"
"p, li { white-space: pre-wrap; }\n"
"hr { height: 1px; border-width: 0; }\n"
"li.unchecked::marker { content: \"\\2610\"; }\n"
"li.checked::marker { content: \"\\2612\"; }\n"
"</style></head><body style=\" font-family:'Nunito Sans'; font-size:12pt; font-weight:300; font-style:normal;\">\n"
"<p align=\"center\" style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-size:20pt; font-weight:700;\">Temperature</span></p>\n"
"<p align=\"center\" style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-size:20pt; font-weight:700;\">Level</span></p></body></html>", None))
        self.resultLabel4.setHtml(QCoreApplication.translate("WaterQualityReader", u"<!DOCTYPE HTML PUBLIC \"-//W3C//DTD HTML 4.0//EN\" \"http://www.w3.org/TR/REC-html40/strict.dtd\">\n"
"<html><head><meta name=\"qrichtext\" content=\"1\" /><meta charset=\"utf-8\" /><style type=\"text/css\">\n"
"p, li { white-space: pre-wrap; }\n"
"hr { height: 1px; border-width: 0; }\n"
"li.unchecked::marker { content: \"\\2610\"; }\n"
"li.checked::marker { content: \"\\2612\"; }\n"
"</style></head><body style=\" font-family:'Nunito Sans'; font-size:12pt; font-weight:300; font-style:normal;\">\n"
"<p align=\"center\" style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><br /></p></body></html>", None))
        self.timestamp3.setText("")
        self.label_14.setText(QCoreApplication.translate("WaterQualityReader", u"Results:", None))
        self.startReading.setText(QCoreApplication.translate("WaterQualityReader", u"Start ", None))
        self.label.setText("")
        self.animatedMenu.setText("")
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.menu), QCoreApplication.translate("WaterQualityReader", u"Test", None))
        self.label_2.setText(QCoreApplication.translate("WaterQualityReader", u"Wifi Network Settings", None))
        self.lineEdit.setText(QCoreApplication.translate("WaterQualityReader", u"Water Based Quality Testing Unit", None))
        self.reconnectButton.setText(QCoreApplication.translate("WaterQualityReader", u"Reconnect", None))
        self.label_3.setText(QCoreApplication.translate("WaterQualityReader", u"Not Conncted", None))
        self.label_4.setText(QCoreApplication.translate("WaterQualityReader", u"Configure Selected Wifi", None))
        self.netSelectButton.setText(QCoreApplication.translate("WaterQualityReader", u"Select Network", None))
        self.label_5.setText(QCoreApplication.translate("WaterQualityReader", u"Battery Voltage:", None))
        self.label_10.setText(QCoreApplication.translate("WaterQualityReader", u"Shunt Voltage:", None))
        self.label_11.setText(QCoreApplication.translate("WaterQualityReader", u"Battery Current:", None))
        self.label_12.setText(QCoreApplication.translate("WaterQualityReader", u"Power Usage:", None))
        self.voltage.setText(QCoreApplication.translate("WaterQualityReader", u"0", None))
        self.shunt.setText(QCoreApplication.translate("WaterQualityReader", u"0", None))
        self.current.setText(QCoreApplication.translate("WaterQualityReader", u"0", None))
        self.power.setText(QCoreApplication.translate("WaterQualityReader", u"0", None))
        self.batName.setText(QCoreApplication.translate("WaterQualityReader", u"Battery Information", None))
        self.label_6.setText(QCoreApplication.translate("WaterQualityReader", u"11.7v  6800mAh", None))
        self.label_7.setText("")
        self.label_13.setText(QCoreApplication.translate("WaterQualityReader", u"Status:", None))
        self.charging.setText(QCoreApplication.translate("WaterQualityReader", u"0", None))
        self.chargingIndicator1.setText("")
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.settings), QCoreApplication.translate("WaterQualityReader", u"Battery", None))
        self.chargingIndicator.setText("")
        self.percentage.setText(QCoreApplication.translate("WaterQualityReader", u"<html><head/><body><p align=\"right\"><br/></p></body></html>", None))
    # retranslateUi

