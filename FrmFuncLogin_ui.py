# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'FrmFuncLogin.ui'
##
## Created by: Qt User Interface Compiler version 6.5.0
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
from PySide6.QtWidgets import (QAbstractButton, QApplication, QDialog, QDialogButtonBox,
    QLabel, QLineEdit, QPushButton, QSizePolicy,
    QTabWidget, QWidget)

class Ui_FuncLogin(object):
    def setupUi(self, FuncLogin):
        if not FuncLogin.objectName():
            FuncLogin.setObjectName(u"FuncLogin")
        FuncLogin.resize(600, 199)
        self.buttonBox = QDialogButtonBox(FuncLogin)
        self.buttonBox.setObjectName(u"buttonBox")
        self.buttonBox.setGeometry(QRect(30, 240, 341, 32))
        self.buttonBox.setOrientation(Qt.Horizontal)
        self.buttonBox.setStandardButtons(QDialogButtonBox.Cancel|QDialogButtonBox.Ok)
        self.abas = QTabWidget(FuncLogin)
        self.abas.setObjectName(u"abas")
        self.abas.setGeometry(QRect(0, 0, 601, 201))
        self.tabFunc = QWidget()
        self.tabFunc.setObjectName(u"tabFunc")
        self.btnFuncCancelar = QPushButton(self.tabFunc)
        self.btnFuncCancelar.setObjectName(u"btnFuncCancelar")
        self.btnFuncCancelar.setGeometry(QRect(469, 125, 81, 31))
        self.edFuncSenha = QLineEdit(self.tabFunc)
        self.edFuncSenha.setObjectName(u"edFuncSenha")
        self.edFuncSenha.setGeometry(QRect(250, 75, 301, 31))
        font = QFont()
        font.setPointSize(12)
        self.edFuncSenha.setFont(font)
        self.edFuncSenha.setEchoMode(QLineEdit.Password)
        self.btnFuncOk = QPushButton(self.tabFunc)
        self.btnFuncOk.setObjectName(u"btnFuncOk")
        self.btnFuncOk.setGeometry(QRect(374, 125, 81, 31))
        self.label_2 = QLabel(self.tabFunc)
        self.label_2.setObjectName(u"label_2")
        self.label_2.setGeometry(QRect(24, 83, 321, 16))
        font1 = QFont()
        font1.setPointSize(12)
        font1.setBold(True)
        self.label_2.setFont(font1)
        self.label = QLabel(self.tabFunc)
        self.label.setObjectName(u"label")
        self.label.setGeometry(QRect(24, 24, 231, 21))
        self.label.setFont(font1)
        self.edFuncCPF = QLineEdit(self.tabFunc)
        self.edFuncCPF.setObjectName(u"edFuncCPF")
        self.edFuncCPF.setGeometry(QRect(250, 20, 301, 31))
        self.edFuncCPF.setFont(font)
        self.abas.addTab(self.tabFunc, "")
        self.tabGerente = QWidget()
        self.tabGerente.setObjectName(u"tabGerente")
        self.btnGerenteCancelar = QPushButton(self.tabGerente)
        self.btnGerenteCancelar.setObjectName(u"btnGerenteCancelar")
        self.btnGerenteCancelar.setGeometry(QRect(469, 125, 81, 31))
        self.edGerenteSenha = QLineEdit(self.tabGerente)
        self.edGerenteSenha.setObjectName(u"edGerenteSenha")
        self.edGerenteSenha.setGeometry(QRect(250, 75, 301, 31))
        self.edGerenteSenha.setFont(font)
        self.edGerenteSenha.setEchoMode(QLineEdit.Password)
        self.btnGerenteOk = QPushButton(self.tabGerente)
        self.btnGerenteOk.setObjectName(u"btnGerenteOk")
        self.btnGerenteOk.setGeometry(QRect(374, 125, 81, 31))
        self.label_5 = QLabel(self.tabGerente)
        self.label_5.setObjectName(u"label_5")
        self.label_5.setGeometry(QRect(24, 80, 321, 21))
        self.label_5.setFont(font1)
        self.label_6 = QLabel(self.tabGerente)
        self.label_6.setObjectName(u"label_6")
        self.label_6.setGeometry(QRect(24, 19, 231, 31))
        self.label_6.setFont(font1)
        self.edGerenteCPF = QLineEdit(self.tabGerente)
        self.edGerenteCPF.setObjectName(u"edGerenteCPF")
        self.edGerenteCPF.setGeometry(QRect(250, 20, 301, 31))
        self.edGerenteCPF.setFont(font)
        self.abas.addTab(self.tabGerente, "")

        self.retranslateUi(FuncLogin)
        self.buttonBox.accepted.connect(FuncLogin.accept)
        self.buttonBox.rejected.connect(FuncLogin.reject)

        self.abas.setCurrentIndex(0)


        QMetaObject.connectSlotsByName(FuncLogin)
    # setupUi

    def retranslateUi(self, FuncLogin):
        FuncLogin.setWindowTitle(QCoreApplication.translate("FuncLogin", u"Login ", None))
        self.btnFuncCancelar.setText(QCoreApplication.translate("FuncLogin", u"Cancelar", None))
        self.edFuncSenha.setText("")
        self.btnFuncOk.setText(QCoreApplication.translate("FuncLogin", u"Ok", None))
        self.label_2.setText(QCoreApplication.translate("FuncLogin", u"Senha do funcion\u00e1rio: ", None))
        self.label.setText(QCoreApplication.translate("FuncLogin", u"CPF do funcion\u00e1rio:", None))
        self.edFuncCPF.setText("")
        self.edFuncCPF.setPlaceholderText(QCoreApplication.translate("FuncLogin", u"XXX.XXX.XXX-XX", None))
        self.abas.setTabText(self.abas.indexOf(self.tabFunc), QCoreApplication.translate("FuncLogin", u"Funcion\u00e1rio", None))
        self.btnGerenteCancelar.setText(QCoreApplication.translate("FuncLogin", u"Cancelar", None))
        self.edGerenteSenha.setText("")
        self.btnGerenteOk.setText(QCoreApplication.translate("FuncLogin", u"Ok", None))
        self.label_5.setText(QCoreApplication.translate("FuncLogin", u"Senha do gerente:", None))
        self.label_6.setText(QCoreApplication.translate("FuncLogin", u"CPF do gerente: ", None))
        self.edGerenteCPF.setText("")
        self.edGerenteCPF.setPlaceholderText(QCoreApplication.translate("FuncLogin", u"XXX.XXX.XXX-XX", None))
        self.abas.setTabText(self.abas.indexOf(self.tabGerente), QCoreApplication.translate("FuncLogin", u"Gerente", None))
    # retranslateUi

