# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'ui_number_display_app.ui'
##
## Created by: Qt User Interface Compiler version 6.12.0
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (
    QCoreApplication,
    QDate,
    QDateTime,
    QLocale,
    QMetaObject,
    QObject,
    QPoint,
    QRect,
    QSize,
    Qt,
    QTime,
    QUrl,
)
from PySide6.QtGui import (
    QBrush,
    QColor,
    QConicalGradient,
    QCursor,
    QFont,
    QFontDatabase,
    QGradient,
    QIcon,
    QImage,
    QKeySequence,
    QLinearGradient,
    QPainter,
    QPalette,
    QPixmap,
    QRadialGradient,
    QTransform,
)
from PySide6.QtWidgets import (
    QApplication,
    QHBoxLayout,
    QMainWindow,
    QMenuBar,
    QPushButton,
    QSizePolicy,
    QSpinBox,
    QStatusBar,
    QTextEdit,
    QVBoxLayout,
    QWidget,
)


class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName("MainWindow")
        MainWindow.resize(800, 600)
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName("centralwidget")
        self.verticalLayout = QVBoxLayout(self.centralwidget)
        self.verticalLayout.setObjectName("verticalLayout")
        self.textedit = QTextEdit(self.centralwidget)
        self.textedit.setObjectName("textedit")

        self.verticalLayout.addWidget(self.textedit)

        self.horizontalLayout_3 = QHBoxLayout()
        self.horizontalLayout_3.setObjectName("horizontalLayout_3")
        self.add_value_button = QPushButton(self.centralwidget)
        self.add_value_button.setObjectName("add_value_button")

        self.horizontalLayout_3.addWidget(self.add_value_button)

        self.value = QSpinBox(self.centralwidget)
        self.value.setObjectName("value")
        self.value.setMinimum(1)
        self.value.setMaximum(28)

        self.horizontalLayout_3.addWidget(self.value)

        self.verticalLayout.addLayout(self.horizontalLayout_3)

        self.quit_button = QPushButton(self.centralwidget)
        self.quit_button.setObjectName("quit_button")

        self.verticalLayout.addWidget(self.quit_button)

        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(MainWindow)
        self.menubar.setObjectName("menubar")
        self.menubar.setGeometry(QRect(0, 0, 800, 33))
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QStatusBar(MainWindow)
        self.statusbar.setObjectName("statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)

    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(
            QCoreApplication.translate("MainWindow", "MainWindow", None)
        )
        self.add_value_button.setText(
            QCoreApplication.translate("MainWindow", "Add value", None)
        )
        self.quit_button.setText(QCoreApplication.translate("MainWindow", "Quit", None))

    # retranslateUi
