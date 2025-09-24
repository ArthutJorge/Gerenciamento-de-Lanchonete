# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'FrmEmpLogin.ui'
##
## Created by: Qt User Interface Compiler version 6.5.1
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
    QWidget)

class Ui_EmpLogin(object):
    def setupUi(self, EmpLogin):
        if not EmpLogin.objectName():
            EmpLogin.setObjectName(u"EmpLogin")
        EmpLogin.resize(600, 200)
        self.buttonBox = QDialogButtonBox(EmpLogin)
        self.buttonBox.setObjectName(u"buttonBox")
        self.buttonBox.setGeometry(QRect(30, 240, 341, 32))
        self.buttonBox.setOrientation(Qt.Horizontal)
        self.buttonBox.setStandardButtons(QDialogButtonBox.Cancel|QDialogButtonBox.Ok)
        self.btnEmpOk = QPushButton(EmpLogin)
        self.btnEmpOk.setObjectName(u"btnEmpOk")
        self.btnEmpOk.setGeometry(QRect(382, 140, 81, 31))
        self.edEmpCNPJ = QLineEdit(EmpLogin)
        self.edEmpCNPJ.setObjectName(u"edEmpCNPJ")
        self.edEmpCNPJ.setGeometry(QRect(280, 30, 281, 31))
        font = QFont()
        font.setPointSize(12)
        self.edEmpCNPJ.setFont(font)
        self.btnEmpCancelar = QPushButton(EmpLogin)
        self.btnEmpCancelar.setObjectName(u"btnEmpCancelar")
        self.btnEmpCancelar.setGeometry(QRect(479, 140, 81, 31))
        self.label_2 = QLabel(EmpLogin)
        self.label_2.setObjectName(u"label_2")
        self.label_2.setGeometry(QRect(37, 97, 321, 16))
        font1 = QFont()
        font1.setPointSize(12)
        font1.setBold(True)
        self.label_2.setFont(font1)
        self.label = QLabel(EmpLogin)
        self.label.setObjectName(u"label")
        self.label.setGeometry(QRect(37, 34, 231, 21))
        self.label.setFont(font1)
        self.edEmpSenha = QLineEdit(EmpLogin)
        self.edEmpSenha.setObjectName(u"edEmpSenha")
        self.edEmpSenha.setGeometry(QRect(281, 90, 281, 31))
        self.edEmpSenha.setFont(font)
        self.edEmpSenha.setEchoMode(QLineEdit.Password)

        self.retranslateUi(EmpLogin)
        self.buttonBox.accepted.connect(EmpLogin.accept)
        self.buttonBox.rejected.connect(EmpLogin.reject)

        QMetaObject.connectSlotsByName(EmpLogin)
    # setupUi

    def retranslateUi(self, EmpLogin):
        EmpLogin.setWindowTitle(QCoreApplication.translate("EmpLogin", u"Login Empresa", None))
        self.btnEmpOk.setText(QCoreApplication.translate("EmpLogin", u"Ok", None))
        self.edEmpCNPJ.setInputMask("")
        self.edEmpCNPJ.setText("")
        self.edEmpCNPJ.setPlaceholderText(QCoreApplication.translate("EmpLogin", u"XX.XXX.XXX/XXXX-XX", None))
        self.btnEmpCancelar.setText(QCoreApplication.translate("EmpLogin", u"Cancelar", None))
        self.label_2.setText(QCoreApplication.translate("EmpLogin", u"Insira a senha da empresa:", None))
        self.label.setText(QCoreApplication.translate("EmpLogin", u"Insira o CNPJ da empresa: ", None))
        self.edEmpSenha.setText("")
    # retranslateUi

