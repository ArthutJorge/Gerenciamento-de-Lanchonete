#------------------------------------------------------------#
#          Arthur Gama Jorge - RA: 23578 - 1 Info            #
#   Daniel Dorigan de Carvalho Campos - RA: 23124 - 1 Info   #
#       Eduarda Castilho Martins - RA: 23612 - 1 Info        #
#        Ion Mateus Nunes Oprea - RA: 23135 - 1 Info         #
#------------------------------------------------------------#


from PySide6.QtCore import QtMsgType
from PySide6.QtWidgets import QApplication, QMainWindow, QMenuBar, QStatusBar, QTableWidgetItem, QTableWidget, QMessageBox

from Manutencao_ui import Ui_formManutencao

class Manutencao(QMainWindow, Ui_formManutencao):

    def __init__(self, conexao, cursor, idEmpresa):
        
        self.abaAtual = 0
        self.registros = []
        self.quantosDados = 0
        self.registroAtual = -1

        self.idEmpresa = idEmpresa
        self.conexao = conexao
        self.meuCursor = cursor

        self.buscarDados() # busca os dados do banco de dados e os atribui a lista de registros

        super().__init__() 
        self.setupUi(self) 
        self.statusBar = QStatusBar() 
        self.setStatusBar(self.statusBar)
        self.show()
        
        self._situacao = "navegando"
        
        # connection aqui
        
        self.abas.currentChanged.connect(self.mudarTab)

        self.actionInicio.triggered.connect(self.irAoInicio)
        self.actionAnterior.triggered.connect(self.voltarUm)
        self.actionProximo.triggered.connect(self.avancarUm)
        self.actionFim.triggered.connect(self.irAoFim)
        
        self.actionAdicionar.triggered.connect(self.adicionar)
        self.actionExcluir.triggered.connect(self.excluir)
        self.actionEditar.triggered.connect(self.editarRegistro)
        self.actionCancelar.triggered.connect(self.cancelar)
        self.actionSalvar.triggered.connect(self.salvar)
        self.actionSair.triggered.connect(self.sair)
        
        self.atualizarTela()

    def exibirMensagem(self, titulo : str, mensagem : str, icone) -> bool:     #MessageBox
        msgBox = QMessageBox()
        msgBox.setIcon(icone)
        msgBox.setText(mensagem)
        msgBox.setWindowTitle(titulo)
        msgBox.setStandardButtons(QMessageBox.Ok | QMessageBox.Cancel)
        returnValue = msgBox.exec()
        return returnValue == QMessageBox.Ok
    
    def mudarTab(self):
        self.abaAtual = self.abas.currentIndex()
        self.buscarDados()
        
        self.atualizarTela() # atualizar tela / atribuir dados às tabelas
        
        
    def buscarDados(self):
        # busca os registros e os atribui para o vetor de registros
        if self.abaAtual == 0 or self.abaAtual == 1: # estoque
            sComando = "SELECT IDproduto, NomeProduto, QuantidadeEmEstoque, PrecoProduto, DescricaoProduto"+\
                        " FROM Lanchonete.Produto"+\
                        f" WHERE IDempresa = {self.idEmpresa}"

        elif self.abaAtual == 2: # vendas
            sComando = "SELECT v.IDvenda, v.Valordavenda, v.formaDePagamento,"+\
                " f.IDfuncionario, f.nome,"+\
                " c.IDcliente, c.Nome"+\
                " FROM Lanchonete.Venda v, Lanchonete.Funcionario f, Lanchonete.Cliente c"+\
                f" WHERE f.IDempresa = {self.idEmpresa} and f.IDfuncionario = v.IDfuncionario and c.IDcliente = v.IDcliente"
        
        # cliente empresa
        
        elif self.abaAtual == 3 or self.abaAtual == 4: # funcionário
            sComando = "SELECT IDfuncionario, nome, Funcao, cargadetrabalho, CPF, RG, SenhaFuncionario"+\
                " FROM Lanchonete.Funcionario"+\
                f" WHERE IDempresa = {self.idEmpresa}"
        
        elif self.abaAtual == 5 or self.abaAtual == 6: # cliente

            sComando = "SELECT C.IDcliente, C.CPF, C.Telefone, C.Nome"+\
                    " FROM Lanchonete.Cliente C, Lanchonete.Empresa E, Lanchonete.ClienteEmpresa CE" +\
                        f" WHERE E.IDempresa = CE.IDempresa and C.IDcliente = CE.IDcliente and CE.IDempresa = {self.idEmpresa}"
        
        try:            
            resultado = self.meuCursor.execute(sComando) # pega os dados do banco de dados
            self.registros = resultado.fetchall() # insere todos os dados vindos do BD na lista
            self.quantosDados = len(self.registros)  # o tamanho lógico é quantos registros foram retornados
            if self.quantosDados > 0: # se há dados
                self.registroAtual = 0  # posiciona no primeiro índice
                
        except:
            print("Erro ao buscar os dados para navegação.")
        
        
    def irAoInicio(self): # vai ao início 
        self.registroAtual = 0
        self.atualizarTela()
        
    def voltarUm(self): # desloca-se para o registro anterior
        if self.registroAtual > 0:
            self.registroAtual -= 1
            self.atualizarTela()
            
    def avancarUm(self): # desloca-se para o próximo registro
        if self.registroAtual < self.quantosDados - 1:
            self.registroAtual += 1
            self.atualizarTela()
            
    def irAoFim(self): # vai ao final
        self.registroAtual = self.quantosDados - 1
        self.atualizarTela()

    #
    
    def limparTela(self):
        if self.abaAtual == 0: # se estiver no registro de estoque
            self.spnIDproduto.setValue(0) 
            self.edNomeProd.setText("")
            self.SpnQuantidadeProd.setValue(0)
            self.doublePrecoProduto.setValue(0.0)
            self.edDescricaoProduto.setText("")
            
            
        elif self.abaAtual == 3: # se estiver no registro de funcionários
            # limpa a tela
            self.spnIDfuncionario.setValue(0)
            self.edNomeFuncionario.setText("")
            self.edFuncao.setText("")
            self.spnCargaDeTrabalho.setValue(0)
            self.edCPFFuncionario.setText("")
            self.edRGFuncionario.setText("")
            self.edSenhaFuncionario.setText("")
            
        elif self.abaAtual == 5: # se estiver no registro de clientes
            # limpa a tela
            self.spnIDcliente.setValue(0)
            self.edNomeCliente.setText("")
            self.edCPFCliente.setText("")
            self.edTelefoneCliente.setText("")
                
    def adicionar(self): # prepara o registro para ser inserido, mas é o salvar que adicionará o registro ao banco de dados
        self.actionInicio.setEnabled(False)
        self.actionAnterior.setEnabled(False)
        self.actionFim.setEnabled(False)
        self.actionProximo.setEnabled(False)
        self.actionEditar.setEnabled(False)
        self.actionExcluir.setEnabled(False)
        self._situacao = "adicionando"
        self.limparTela()
        
        if self.abaAtual == 0: # se estiver no registro de estoque 
            self.edNomeProd.setReadOnly(False)
            self.SpnQuantidadeProd.setReadOnly(False)
            self.doublePrecoProduto.setReadOnly(False)
            self.edDescricaoProduto.setReadOnly(False)
            sComando = "SELECT MAX(IDproduto) FROM Lanchonete.Produto"
            resultado = self.meuCursor.execute(sComando)
            regis = int(resultado.fetchall()[0][0])
            
            self.spnIDproduto.setValue(regis+1)
            self.edNomeProd.setFocus()
            
        elif self.abaAtual == 3: # se estiver no registro de funcionários
            self.edNomeFuncionario.setReadOnly(False)
            self.edFuncao.setReadOnly(False)
            self.spnCargaDeTrabalho.setReadOnly(False)
            self.edCPFFuncionario.setReadOnly(False)
            self.edRGFuncionario.setReadOnly(False)
            self.edSenhaFuncionario.setReadOnly(False)
            sComando = "SELECT MAX(IDfuncionario) FROM Lanchonete.Funcionario"
            resultado = self.meuCursor.execute(sComando)
            regis = int(resultado.fetchall()[0][0])
            
            self.spnIDfuncionario.setValue(regis+1)
            self.edNomeFuncionario.setFocus()
            
        elif self.abaAtual == 5: # se estiver no registro de clientes
            self.edNomeCliente.setReadOnly(False)
            self.edCPFCliente.setReadOnly(False)
            self.edTelefoneCliente.setReadOnly(False)
            sComando = "SELECT MAX(IDcliente) FROM Lanchonete.Cliente"
            resultado = self.meuCursor.execute(sComando)
            regis = int(resultado.fetchall()[0][0])
            
            self.spnIDcliente.setValue(regis+1)
            self.edNomeCliente.setFocus()
            
        self.statusBar.showMessage("Digite os dados")
        
        self.buscarDados() # atualiza vetor
        
    def excluir(self): # exclui o registro atual
        if self.exibirMensagem("Atenção!", "Deseja realmente excluir esse registro?", QMessageBox.Warning):
            self._situacao = "excluindo" 
            
            if self.abaAtual == 0: # se estiver no registro de estoque 
                sComando = "Delete from Lanchonete.Produto "+\
                        f" WHERE IDproduto = {self.spnIDproduto.value()}"+\
                        f" AND IDempresa = {self.idEmpresa}" 
                

            elif self.abaAtual == 3: # se estiver no registro de funcionários
                sComandoVenda = f"Delete from Lanchonete.Venda where IDfuncionario = {self.spnIDfuncionario.value()}"
                sComando = "Delete from Lanchonete.Funcionario "+\
                        f" WHERE IDfuncionario = {self.spnIDfuncionario.value()}" +\
                        f" AND IDempresa = {self.idEmpresa}"
                        
                self.meuCursor.execute(sComandoVenda) # é nescessário remover as vendas do funcionario antes de o excluir
                self.meuCursor.commit() 
                
            elif self.abaAtual == 5: # se estiver no registro de funcionários
                sComandoClienteEmpresa = f"Delete from Lanchonete.ClienteEmpresa where IDCliente = {self.spnIDcliente.value()}"
                sComandoVenda = f"Delete from Lanchonete.Venda where IDCliente = {self.spnIDcliente.value()}"
                sComando = "Delete from Lanchonete.Cliente "+\
                        f" WHERE IDcliente = {self.spnIDcliente.value()}"
                        
                self.meuCursor.execute(sComandoClienteEmpresa)
                self.meuCursor.execute(sComandoVenda) # é nescessário remover as vendas do funcionario antes de o excluir
                self.meuCursor.commit() 
                        
            
            try: # tente executar o comando abaixo: 
                self.meuCursor.execute(sComando)
                self.meuCursor.commit() # enviar as mudanças para o BD 
                self.statusBar.showMessage("Excluído")
                
            except Exception as erro: # em caso de erro 
                if hasattr(erro, 'message'): 
                    mensagem = erro.message 
                else: 
                    mensagem = erro.args[0] 
                    
                self.statusBar.showMessage(mensagem)
            
            self.buscarDados() # atualiza vetor
            self.spnIDproduto.setValue(self.registroAtual+1)
            self.spnIDfuncionario.setValue(self.registroAtual+1)
            self.spnIDcliente.setValue(self.registroAtual+1)
            
            self.atualizarTela()
            self._situacao = "navegando"
        
    def editarRegistro(self): # altera os valores do registro atual
        self._situacao = "editando"
        self.actionInicio.setEnabled(False)
        self.actionAnterior.setEnabled(False)
        self.actionFim.setEnabled(False)
        self.actionProximo.setEnabled(False)
        self.actionAdicionar.setEnabled(False)
        self.actionExcluir.setEnabled(False)
        
        if self.abaAtual == 0: # se estiver no registro de estoque
            self.edNomeProd.setFocus()
            self.edNomeProd.setReadOnly(False)
            self.SpnQuantidadeProd.setReadOnly(False)
            self.doublePrecoProduto.setReadOnly(False)
            self.edDescricaoProduto.setReadOnly(False)
            
        elif self.abaAtual == 3: # se estiver no registro de funcionários
            self.edNomeFuncionario.setFocus()
            self.edNomeFuncionario.setReadOnly(False)
            self.edFuncao.setReadOnly(False)
            self.spnCargaDeTrabalho.setReadOnly(False)
            self.edCPFFuncionario.setReadOnly(False)
            self.edRGFuncionario.setReadOnly(False)
            self.edSenhaFuncionario.setReadOnly(False)
            
        elif self.abaAtual == 5: # se estiver no registro de funcionários
            self.edNomeCliente.setFocus()
            self.edNomeCliente.setReadOnly(False)
            self.edCPFCliente.setReadOnly(False)
            self.edTelefoneCliente.setReadOnly(False)
        
        self.statusBar.showMessage("Altere os dados e pressione [Salvar]")
    
    def cancelar(self): # desfaz a última ação
        self._situacao = "navegando"
        self.atualizarTela()
    
    def salvar(self): # salva as alterações
        if self._situacao == "adicionando":  
            if self.abaAtual == 0: # se estiver no registro de estoque                 
                sComando = "Insert into Lanchonete.Produto "+\
                    " (IDproduto, NomeProduto, QuantidadeEmEstoque, PrecoProduto, DescricaoProduto, IDempresa) "+\
                    f" values ({self.spnIDproduto.value()}, '{self.edNomeProd.text()}' ,{self.SpnQuantidadeProd.value()},{self.doublePrecoProduto.value()},'{self.edDescricaoProduto.toPlainText()}',{self.idEmpresa}) " 
                
            elif self.abaAtual == 3: # se estiver no registro de funcionários
                sComando = "Insert into Lanchonete.Funcionario "+\
                    " (IDfuncionario, cargadetrabalho, CPF, Funcao, RG, SenhaFuncionario, nome, IDempresa) "+\
                    f" values ({self.spnIDfuncionario.value()},{self.spnCargaDeTrabalho.value()},'{self.edCPFFuncionario.text()}','{self.edFuncao.text()}','{self.edRGFuncionario.text()}',"+\
                        f"'{self.edSenhaFuncionario.text()}','{self.edNomeFuncionario.text()}',{self.idEmpresa}) " 
                        
            elif self.abaAtual == 5: # se estiver no registro de clientes
                sComando = "Insert into Lanchonete.Cliente "+\
                    " (IDcliente, CPF, Telefone, Nome) "+\
                    f" values ({self.spnIDcliente.value()},'{self.edCPFCliente.text()}','{self.edTelefoneCliente.text()}','{self.edNomeCliente.text()}') " 

    # termina a adição
    
            try: # tente executar o comando abaixo: 
                self.meuCursor.execute(sComando)
                self.meuCursor.commit() # enviar as mudanças para o BD 
                
                if self.abaAtual == 5:
                    sComandoMaxIdEmpresa = "select max(IDclienteEmpresa) from Lanchonete.ClienteEmpresa"
                    sComandoMaxIdEmpresa = self.meuCursor.execute(sComandoMaxIdEmpresa)
                    idEncontrado = sComandoMaxIdEmpresa.fetchall()
                    IDClienteEmpresaMax = int(str(idEncontrado[0])[2:-3])
                    
                    sComando = f"insert into Lanchonete.ClienteEmpresa values({IDClienteEmpresaMax+1}, {self.spnIDcliente.value()}, {int(self.idEmpresa)})"
                    self.meuCursor.execute(sComando)
                    self.meuCursor.commit()
                
                self.statusBar.showMessage("Adicionado")
                self.registroAtual = self.quantosDados - 1
                self.buscarDados()
                
                    
            except Exception as erro: # em caso de erro 
                if hasattr(erro, 'message'): 
                    mensagem = erro.message 
                else: 
                    mensagem = erro.args[0]
                if 'PRIMARY KEY' in mensagem:
                    mensagem = "Não incluído: ID já existente (repetido)."
                elif 'FOREIGN KEY' in mensagem:
                    mensagem = "Não incluído: login da empresa não cadastrado."
                    
                self.statusBar.showMessage(mensagem)  # exibe a mensagem no statusbar
            
            
        elif self._situacao == "editando":
            if self.abaAtual == 0: # se estiver no registro de estoque 

                sComando = f"update Lanchonete.Produto set NomeProduto = '{self.edNomeProd.text()}', QuantidadeEmEstoque = {self.SpnQuantidadeProd.value()}, PrecoProduto = {self.doublePrecoProduto.value()}, DescricaoProduto = '{self.edDescricaoProduto.toPlainText()}', IDempresa = {self.idEmpresa} where IDempresa = {self.idEmpresa} and IDproduto = {self.spnIDproduto.value()}"
                    
            elif self.abaAtual == 3: # se estiver no registro de funcionários
                sComando = "Update Lanchonete.Funcionario "+\
                    f" set cargadetrabalho  = {self.spnCargaDeTrabalho.value()}, CPF = '{self.edCPFFuncionario.text()}', Funcao = '{self.edFuncao.text()}', RG = '{self.edRGFuncionario.text()}',"+\
                    f"SenhaFuncionario = '{self.edSenhaFuncionario.text()}', nome = '{self.edNomeFuncionario.text()}'"+\
                    f" WHERE IDfuncionario  = {self.spnIDfuncionario.value()}"+\
                    f" AND IDempresa = {self.idEmpresa}"
                    
            elif self.abaAtual == 5: # se estiver no registro de cliente
                sComando = "Update Lanchonete.Cliente "+\
                    f"CPF = '{self.edCPFCliente.text()}', nome = '{self.edNomeCliente.text()}', Telefone = '{self.edTelefoneCliente}'"+\
                    f" WHERE IDcliente  = {self.spnIDcliente.value()}"
                    
                    
            try: # tente executar o comando abaixo: 
                self.meuCursor.execute(sComando)
                self.meuCursor.commit() # enviar as mudanças para o BD 
                self.statusBar.showMessage("Editado")
                self.buscarDados()
            
            except Exception as erro: # em caso de erro 
                if hasattr(erro, 'message'): 
                    mensagem = erro.message 
                else: 
                    mensagem = erro.args[0] 
                self.statusBar.showMessage(mensagem)
            
        self.atualizarTela()
        self._situacao = "navegando"
        
    def closeEvent(self, event):
        self.conexao.close()
    
    def sair(self): # fecha o programa
        self.close()





####################################

    def atualizarTela(self): # atualizar leitura dos dados
        if self.quantosDados > 0:
            if self.abaAtual == 0: # estoque
                self.spnIDproduto.setValue(int(self.registros[self.registroAtual][0]))
                self.edNomeProd.setText(str(self.registros[self.registroAtual][1]))
                self.SpnQuantidadeProd.setValue(int(self.registros[self.registroAtual][2]))
                self.doublePrecoProduto.setValue(float(self.registros[self.registroAtual][3]))
                self.edDescricaoProduto.setText(str(self.registros[self.registroAtual][4]))

            if self.abaAtual == 3: # funcionários
                self.spnIDfuncionario.setValue(int(self.registros[self.registroAtual][0]))
                self.edNomeFuncionario.setText(str(self.registros[self.registroAtual][1]))
                self.edFuncao.setText(str(self.registros[self.registroAtual][2]))
                self.spnCargaDeTrabalho.setValue(int(self.registros[self.registroAtual][3]))
                self.edCPFFuncionario.setText(str(self.registros[self.registroAtual][4]))
                self.edRGFuncionario.setText(str(self.registros[self.registroAtual][5]))
                self.edSenhaFuncionario.setText(str(self.registros[self.registroAtual][6]))
                
            if self.abaAtual == 5: # clientes
                self.spnIDcliente.setValue(int(self.registros[self.registroAtual][0]))
                self.edNomeCliente.setText(str(self.registros[self.registroAtual][3]))
                self.edTelefoneCliente.setText(str(self.registros[self.registroAtual][2]))
                self.edCPFCliente.setText(str(self.registros[self.registroAtual][1]))
                
            self.actionInicio.setEnabled(True)
            self.actionAnterior.setEnabled(True)
            self.actionFim.setEnabled(True)
            self.actionProximo.setEnabled(True)
            
            self.actionAdicionar.setEnabled(True)
            self.actionEditar.setEnabled(True)
            self.actionExcluir.setEnabled(True)
            
            
            if self.registroAtual == 0:
                self.actionInicio.setEnabled(False)
                self.actionAnterior.setEnabled(False)
            elif self.registroAtual+1 == self.quantosDados:
                self.actionFim.setEnabled(False)
                self.actionProximo.setEnabled(False)
                
        if self.abaAtual == 0:
            self.edNomeProd.setReadOnly(True)
            self.SpnQuantidadeProd.setReadOnly(True)
            self.doublePrecoProduto.setReadOnly(True)
            self.edDescricaoProduto.setReadOnly(True)
            
        elif self.abaAtual == 3: # se estiver no registro de funcionários
            self.edNomeFuncionario.setReadOnly(True)
            self.edFuncao.setReadOnly(True)
            self.spnCargaDeTrabalho.setReadOnly(True)
            self.edCPFFuncionario.setReadOnly(True)
            self.edRGFuncionario.setReadOnly(True)
            self.edSenhaFuncionario.setReadOnly(True)
            
        elif self.abaAtual == 5: # se estiver no registro de cliente
            self.edNomeCliente.setReadOnly(True)
            self.edCPFCliente.setReadOnly(True)
            self.edTelefoneCliente.setReadOnly(True)

        else:
            self.limparTela()    # tabela de dados está vazia
            
        self.preencherTabela() 
    
    
    
    
    #############################################################################  
    # funções para mostrar itens na tabla
    
    def preencherTabela(self): # puxar no mudar aba
        # dados atribuidos em buscarDados
        numeroDeLinhas = len(self.registros)  # quantos registros foram retornados
        
        
        if self.abaAtual == 1: # estoque
            self.grdRegistroProduto.setRowCount(numeroDeLinhas)
            
            for indice in range(0, numeroDeLinhas, 1):
                itmID    = QTableWidgetItem(self.registros[indice][0])
                itmNome   = QTableWidgetItem(self.registros[indice][1])
                itmQtdEstq  = QTableWidgetItem(str(self.registros[indice][2]))
                itmPrec = QTableWidgetItem(str(self.registros[indice][3]))
                itmDesc = QTableWidgetItem(self.registros[indice][4])
                
                self.grdRegistroProduto.setItem(indice, 0, itmID)
                self.grdRegistroProduto.setItem(indice, 1, itmNome)
                self.grdRegistroProduto.setItem(indice, 2, itmQtdEstq)
                self.grdRegistroProduto.setItem(indice, 3, itmPrec)
                self.grdRegistroProduto.setItem(indice, 4, itmDesc)
            
            self.grdRegistroProduto.resizeColumnsToContents()  # redimensiona largura das colunas
            self.grdRegistroProduto.resizeRowsToContents()     # redimensiona altura das linhas

        elif self.abaAtual == 2: # vendas
            self.grdRegistroVenda.setRowCount(numeroDeLinhas)
            
            for indice in range(0, numeroDeLinhas, 1):
                itmID    = QTableWidgetItem(str(self.registros[indice][0]))
                itmValor   = QTableWidgetItem(str(self.registros[indice][1]))
                itmForma  = QTableWidgetItem(str(self.registros[indice][2]))
                itmIDvend = QTableWidgetItem(str(self.registros[indice][3]))
                itmNomeVend = QTableWidgetItem(str(self.registros[indice][4]))
                itmIDcliente   = QTableWidgetItem(str(self.registros[indice][5]))
                nomeCliente  = QTableWidgetItem(str(self.registros[indice][6]))
                
                self.grdRegistroVenda.setItem(indice, 0, itmID)
                self.grdRegistroVenda.setItem(indice, 1, itmValor)
                self.grdRegistroVenda.setItem(indice, 2, itmForma)
                self.grdRegistroVenda.setItem(indice, 3, itmIDvend)
                self.grdRegistroVenda.setItem(indice, 4, itmNomeVend)
                self.grdRegistroVenda.setItem(indice, 5, itmIDcliente)
                self.grdRegistroVenda.setItem(indice, 6, nomeCliente)

            self.grdRegistroVenda.resizeColumnsToContents()  
            self.grdRegistroVenda.resizeRowsToContents()     
            
        
        elif self.abaAtual == 4: # funcionário
            self.grdRegisDeFuncionario.setRowCount(numeroDeLinhas)
            
            for indice in range(0, numeroDeLinhas, 1):
                itmID    = QTableWidgetItem(str(self.registros[indice][0]))
                itmNome   = QTableWidgetItem(str(self.registros[indice][1]))
                itmFunc  = QTableWidgetItem(str(self.registros[indice][2]))
                itmRG = QTableWidgetItem(str(self.registros[indice][5]))
                itmCPF = QTableWidgetItem(self.registros[indice][4])
                itmSenha = QTableWidgetItem(str(self.registros[indice][6]))
                itmCarg = QTableWidgetItem(str(self.registros[indice][3]))
                
                self.grdRegisDeFuncionario.setItem(indice, 0, itmID)
                self.grdRegisDeFuncionario.setItem(indice, 1, itmNome)
                self.grdRegisDeFuncionario.setItem(indice, 2, itmFunc)
                self.grdRegisDeFuncionario.setItem(indice, 3, itmRG)
                self.grdRegisDeFuncionario.setItem(indice, 4, itmCPF)
                self.grdRegisDeFuncionario.setItem(indice, 5, itmSenha)
                self.grdRegisDeFuncionario.setItem(indice, 6, itmCarg)
            
            self.grdRegisDeFuncionario.resizeColumnsToContents()  
            self.grdRegisDeFuncionario.resizeRowsToContents()     
        
        elif self.abaAtual == 6: # cliente
            self.grdRegisDeClientes.setRowCount(numeroDeLinhas)
            
            for indice in range(0, numeroDeLinhas, 1):
                itmID    = QTableWidgetItem(str(self.registros[indice][0]))
                itmNome   = QTableWidgetItem(self.registros[indice][3])
                itmTell  = QTableWidgetItem(str(self.registros[indice][2]))
                itmCPF = QTableWidgetItem(str(self.registros[indice][1]))
                
                self.grdRegisDeClientes.setItem(indice, 0, itmID)
                self.grdRegisDeClientes.setItem(indice, 1, itmNome)
                self.grdRegisDeClientes.setItem(indice, 2, itmTell)
                self.grdRegisDeClientes.setItem(indice, 3, itmCPF)
            
            self.grdRegisDeClientes.resizeColumnsToContents()
            self.grdRegisDeClientes.resizeRowsToContents()

        self.statusBar.showMessage("Listagem")
