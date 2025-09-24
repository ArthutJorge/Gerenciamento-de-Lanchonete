import sys
from PySide6.QtCore import QtMsgType
from PySide6.QtWidgets import QDialog, QApplication, QMessageBox

from FrmEmpLogin_ui import Ui_EmpLogin
from FrmFuncLogin_ui import Ui_FuncLogin
import Venda
import manLanch

import pyodbc as bd
from decouple import config

# Dependencias do projeto:
# pip install PySide6          -  Interfáce Grágica
# pip install pyodbc           -  Conexão com banco de dados
# pip install python-decouple  -  Esconder senha e login

global conexao, meuCursor

class DialogoConexaoEmpresa(QDialog, Ui_EmpLogin):

    def __init__(self):

        self.idEmpresa = 0

        super().__init__()  
        self.setupUi(self)
        self.btnEmpOk.clicked.connect(self.conectar)
        self.btnEmpCancelar.clicked.connect(self.sair)
        
    def exibirMensagem(self, titulo : str, mensagem : str, icone) -> bool:     #MessageBox
        msgBox = QMessageBox()
        msgBox.setIcon(icone)
        msgBox.setText(mensagem)
        msgBox.setWindowTitle(titulo)
        msgBox.setStandardButtons(QMessageBox.Ok | QMessageBox.Cancel)
        returnValue = msgBox.exec()
        return returnValue == QMessageBox.Ok
        
    def conectar(self):
        scomando = f"SELECT Senha FROM Lanchonete.Empresa WHERE CNPJ = '{self.edEmpCNPJ.text()}'"
        result = meuCursor.execute(scomando)
        senhaEmp = str(result.fetchall())
        senhaEmp = senhaEmp[3:len(senhaEmp)-4]
        
        scomando = f"SELECT idEmpresa FROM Lanchonete.Empresa WHERE CNPJ = '{self.edEmpCNPJ.text()}'"
        result = meuCursor.execute(scomando)
        self.idEmpresa = str(result.fetchall())
        self.idEmpresa = self.idEmpresa[3:len(self.idEmpresa)-4]  
        
        
        if senhaEmp == self.edEmpSenha.text() and senhaEmp != "":
            self.close()
            self.Dialogo = DialogoConexaoDeFuncionario()
            self.Dialogo.exec()
        else:
            print("Conexão não bem sucedida")
            self.exibirMensagem("ATENÇÃO!", "Erro no login",  QMessageBox.Warning)
            
    def sair(self):
        self.close()
            

class DialogoConexaoDeFuncionario(QDialog, Ui_FuncLogin):
    def __init__(self):
        self.GerenteAceito = False
        self.FuncionarioAceito = False
        self.idFuncionario = 0
        
        super().__init__()  
        self.setupUi(self) 
        self.setModal(True)
        self.btnFuncOk.clicked.connect(self.conectarFunc)
        self.btnGerenteOk.clicked.connect(self.conectarGerente)
        self.btnFuncCancelar.clicked.connect(self.sair)
        self.btnGerenteCancelar.clicked.connect(self.sair)
        
    def exibirMensagem(self, titulo : str, mensagem : str, icone) -> bool:     #MessageBox
        msgBox = QMessageBox()
        msgBox.setIcon(icone)
        msgBox.setText(mensagem)
        msgBox.setWindowTitle(titulo)
        msgBox.setStandardButtons(QMessageBox.Ok | QMessageBox.Cancel)
        returnValue = msgBox.exec()
        return returnValue == QMessageBox.Ok

    def conectarFunc(self):
        scomando = f"SELECT SenhaFuncionario FROM Lanchonete.Funcionario WHERE CPF = '{self.edFuncCPF.text()}'"
        result = meuCursor.execute(scomando)
        senhaFunc = str(result.fetchall())
        senhaFunc = senhaFunc[3:len(senhaFunc)-4]
        
        scomando = meuCursor.execute(f"SELECT IDfuncionario FROM Lanchonete.Funcionario WHERE CPF = '{self.edFuncCPF.text()}'")
        result = str(scomando.fetchall())
        DialogoFunc.idFuncionario = result[2:len(result)-3]
        
        if senhaFunc == self.edFuncSenha.text() and senhaFunc != "": 
            
            self.close()
            DialogoFunc.FuncionarioAceito = True
        else:
            print("Conexão não bem sucedida")
            DialogoFunc.FuncionarioAceito = False
            self.exibirMensagem("ATENÇÃO!", "Erro no login",  QMessageBox.Warning)

    def conectarGerente(self):
        scomando = f"SELECT SenhaGerente from Lanchonete.Gerente WHERE CPF = '{self.edGerenteCPF.text()}'"
        result = meuCursor.execute(scomando)
        senhaGerente = str(result.fetchall())
        senhaGerente = senhaGerente[3:len(senhaGerente)-4]
        
        if senhaGerente == self.edGerenteSenha.text() and senhaGerente != "": # Tirar isso depois
            self.close()
            DialogoFunc.GerenteAceito = True
        else:
            print("Conexão não bem sucedida")
            DialogoFunc.GerenteAceito = False
            self.exibirMensagem("ATENÇÃO!", "Erro no login",  QMessageBox.Warning)
            
    def sair(self):
        conexao.close()
        self.close()
        
        
if __name__ == "__main__":
    aplicacao = QApplication(sys.argv)

    password = config('password', default = '')
    database = config('database', default = '')
    user = config('user', default = '')
    
    conexao = bd.connect(driver="SQL Server",
                        server="regulus.cotuca.unicamp.br",
                        database=f"{database}",
                        uid=f"{user}",
                        pwd=f"{password}") 
    meuCursor = conexao.cursor() 
    
    DialogoFunc = DialogoConexaoDeFuncionario()
    DialogoEmpresa = DialogoConexaoEmpresa()
    
    DialogoEmpresa.exec()
    
    if DialogoFunc.GerenteAceito:
        janelaGerente = manLanch.Manutencao(conexao, meuCursor, DialogoEmpresa.idEmpresa)
        aplicacao.exec()
    elif DialogoFunc.FuncionarioAceito:
        janelaFunc =  Venda.Vendas(conexao, meuCursor, DialogoEmpresa.idEmpresa, DialogoFunc.idFuncionario)
        aplicacao.exec()
    else:
        print("Não foi possível se conectar ao programa")
