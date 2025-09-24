
#------------------------------------------------------------#
#          Arthur Gama Jorge - RA: 23578 - 1 Info            #
#   Daniel Dorigan de Carvalho Campos - RA: 23124 - 1 Info   #
#       Eduarda Castilho Martins - RA: 23612 - 1 Info        #
#        Ion Mateus Nunes Oprea - RA: 23135 - 1 Info         #
#------------------------------------------------------------#


#checar estoque no produto: select QuantidadeEmEstoque from Lanchonete.Produto where IDproduto = 3

#from PySide6.QtCore import QtMsgType
from PySide6.QtWidgets import QMainWindow, QStatusBar

from FrmVenda_ui import Ui_Vendas


class Vendas(QMainWindow, Ui_Vendas):
    def __init__(self, conexao, meuCursor, idEmpresa, idFuncionario):

        self.idCliente = 0
        self.idVenda = 0   
        self.Produtos = []                  
        self.quantidadeProdutos = []        
        self.valorDaVenda = 0.0             
        self.desconto = 0.0                 
        self.formaDePagamento = "Dinheiro"  

        self.meuCursor = meuCursor
        self.conexao = conexao
        self.idEmpresa = idEmpresa
        self.idFuncionario = idFuncionario
        
        self.produtosDaVenda = []   #ista visual
        self.Cpf = "000.000.000-00"
        
        scomando = self.meuCursor.execute(f"select funcionario.nome from Lanchonete.Funcionario where IDfuncionario = {self.idFuncionario}")
        retorno = scomando.fetchall()
        self.NomeFuncionarioVenda = str(retorno[0])[2:-3]
            
        super().__init__()   
        self.setupUi(self)
        self.statusBar = QStatusBar() 
        self.setStatusBar(self.statusBar)  
        
        self.show()  
        
        self.btnAdicionarProdutoVenda.clicked.connect(self.AdicionarProdutoAVenda)
        self.btnCalcularValor.clicked.connect(self.CalcularPreco)
        self.btnLimparCompra.clicked.connect(self.limparCompra)
        self.btnConfirmarVenda.clicked.connect(self.ConfirmarVenda)
        self.btnCadastrarCliente.clicked.connect(self.cadastro)
        self.btnLimparDadosCliente.clicked.connect(self.limparCadastro)
        
        self.CodProduto.valueChanged.connect(self.MostrarProduto)
        self.ProcurarCpf.clicked.connect(self.AcharIdCliente)
        
        self.qtosProdutos.valueChanged.connect(self.HaQuantidadeEmEstoque)

        self.NomeFuncionario.setText(self.NomeFuncionarioVenda)    
  

    def AdicionarProdutoAVenda(self):
        global precoProduto,NomeDoProduto,idProduto

        quantidadeDoProduto = self.qtosProdutos.value()
        if self.NomeProduto.text() != "Não existe esse produto!" and self.NomeProduto.text() != "":
            if self.HaQuantidadeEmEstoque() == True:

                self.produtosDaVenda.append(f'{quantidadeDoProduto} - {NomeDoProduto} - R$: {precoProduto*quantidadeDoProduto}') 
                texto = "\n".join(self.produtosDaVenda)  
                self.painelVendas.setText(texto)

                self.valorDaVenda += precoProduto * quantidadeDoProduto
                self.ValorVenda.setValue(self.valorDaVenda)

                self.Produtos += [idProduto]
                self.quantidadeProdutos += [quantidadeDoProduto]

            else:
                self.NomeProduto.setText("Não há essa quantidade em estoque!")
        else:
            print("Produto não existe")


    def HaQuantidadeEmEstoque(self):
        global idProduto
        quantidadeEmEstoque = self.VerificarQuantidadeEmEstoque(idProduto)
        quantidadePedida = self.qtosProdutos.value()

        if quantidadePedida > quantidadeEmEstoque:
            self.NomeProduto.setText("Não há essa quantidade em estoque!")
            print("f")
            return False
        else:
            self.MostrarProduto()
            return True


    def MostrarProduto(self): #pega nome, id e preço do produto
        global precoProduto,NomeDoProduto,idProduto

        CodigoDoProduto = self.CodProduto.value()  

        try: 
            result = self.meuCursor.execute(
                f'SELECT NomeProduto FROM Lanchonete.Produto WHERE IDproduto = {CodigoDoProduto}'
                        )   
            retorno = result.fetchall()
            
            result2 = self.meuCursor.execute(
                f'select PrecoProduto from Lanchonete.Produto where IDproduto = {CodigoDoProduto}'
                        )   
            retorno2 = result2.fetchall()

        except:
            print("Erro na busca dos dados\n")

        try:
            resultado = str(retorno[0])
            NomeDoProduto = resultado[2:-3]
            self.NomeProduto.setText(NomeDoProduto)
            
            resultado2 = str(retorno2[0])
            precoProduto = float(resultado2[1:-2])
            
            idProduto = CodigoDoProduto
        except:
            self.NomeProduto.setText("Não existe esse produto!")
            
     
    def CalcularPreco(self):
        valorASerPago = 0.0
        quantoFalta = 0.0

        valorDaVenda = float(self.valorDaVenda)
        desconto = float(self.Desconto.value())
        self.desconto = desconto
        valorPago = float(self.ValorPago.value())
        
        valorASerPago = valorDaVenda - desconto
        quantoFalta = valorASerPago - valorPago
        
        self.APagar.setValue(0)
        self.Troco.setValue(0)
        
        if quantoFalta > 0:
            self.APagar.setValue(quantoFalta)
        else:
            self.Troco.setValue(-quantoFalta)
            
    
    def limparCompra(self):
        self.CodProduto.setValue(0)
        self.NomeProduto.setText('')
        self.qtosProdutos.setValue(1)
        self.ValorVenda.setValue(0)
        self.painelVendas.setText('')
        self.Produtos = []
        self.quantidadeProdutos = []
        self.valorDaVenda = 0
        self.produtosDaVenda = []


    def ConfirmarVenda(self):
        
        metodoDePagamento = self.FormaPagamento.currentText()
        self.formaDePagamento = metodoDePagamento

        if self.valorDaVenda > 0 and self.valorDaVenda < 10000:
            try:
                self.AcharIdVenda()
                self.InserirVenda()
                
                self.limparCompra()
                self.estadoVenda.setText('Venda realizada com sucesso!')
            
                print("idcliente",self.idCliente,"funcionario",self.idFuncionario,"venda",self.idVenda,"produto",self.Produtos,"quantidadeProdutos",self.quantidadeProdutos,"valorDaVenda",self.valorDaVenda,"desconto",self.desconto,"formaDePagamento",self.formaDePagamento)

            except:
                self.estadoVenda.setText('Não foi possível realizar a venda!!!')
        else:
            self.estadoVenda.setText('Preço não autorizado.')


    def limparCadastro(self):
        self.CpfCliente.setText('')
        self.TelefoneCliente.setText('')
        self.estadoCadastroCliente.setText('')
        self.NomeCliente.setText('')
        

    def cadastro(self):
        Nome = self.NomeCliente.text()
        CPF = self.CpfCliente.text()
        self.Cpf = CPF
        Telefone = self.TelefoneCliente.text()
        
        if Nome != '' and CPF != '' and Telefone != '':
            self.InserirCliente(Nome,CPF,Telefone)
        else:
            self.estadoCadastroCliente.setText("Preencha todos os campos")
    
    
    def InserirCliente(self,nome,cpf,telefone):
        
        maiorId = self.IdMaiorCliente()
        
        if type(maiorId) == int:
           idCliente = self.IdMaiorCliente() + 1
        else:
            print(maiorId)

        try:
            sComandoMaxIdEmpresa = "select max(IDclienteEmpresa) from Lanchonete.ClienteEmpresa"
            sComandoMaxIdEmpresa = self.meuCursor.execute(sComandoMaxIdEmpresa)
            idEncontrado = sComandoMaxIdEmpresa.fetchall()
            IDClienteEmpresaMax = int(str(idEncontrado[0])[2:-3])
            
            self.meuCursor.execute(
                f"insert into Lanchonete.Cliente values({idCliente},'{cpf}','{telefone}','{nome}')")
               
            sComando = f"insert into Lanchonete.ClienteEmpresa values({IDClienteEmpresaMax+1}, {idCliente}, {int(self.idEmpresa)})"
            self.meuCursor.execute(sComando)
                    
            self.conexao.commit()
            self.estadoCadastroCliente.setText(f'Cadastro do cliente - {idCliente} - feito com sucesso.')
        except:
            self.estadoCadastroCliente.setText(f'Erro no cadastro do cliente.')
            
            
    def IdMaiorCliente(self):
        self.meuCursor = self.conexao.cursor()  
        MaiorId = 0

        try:
            result = self.meuCursor.execute(
                f"select max(IDcliente) from Lanchonete.Cliente")
            
            retorno = result.fetchall()
            MaiorId = int(str(retorno[0])[1:-2])
            return int(MaiorId)
        
        except:
            print("Erro na pesquisa dos dados\n")
            return "Não foi possível achar!"


    def InserirVenda(self):

        try:
            print(f"insert into Lanchonete.Venda values({self.idVenda}, {self.desconto}, '{self.quantidadeProdutos}', {self.valorDaVenda}, '{self.formaDePagamento}', {self.idCliente}, {self.idFuncionario}, '{self.Produtos}')")

            codigoSQL = f"insert into Lanchonete.Venda values({self.idVenda}, {self.desconto}, '{self.quantidadeProdutos}', {self.valorDaVenda}, '{self.formaDePagamento}', {self.idCliente}, {self.idFuncionario}, '{self.Produtos}')"

            self.meuCursor.execute(codigoSQL)
            self.conexao.commit()
            return True
        except:
            print("Não foi possível inserir os dados\n")
            return False
    
    
    def AcharIdCliente(self):
        self.meuCursor = self.conexao.cursor() 
        self.Cpf = self.BuscarCpfCliente.text()

        try:
            result = self.meuCursor.execute(
                f"select IDcliente from Lanchonete.Cliente where CPF = '{self.Cpf}'")
            
            idEncontrado = result.fetchall()
            
            result2 = self.meuCursor.execute(
                f"select Nome from Lanchonete.Cliente where CPF = '{self.Cpf}'")

            nome = result2.fetchall()
            CpfEncontrado = self.Cpf

            nomeEncontrado =  str(nome[0])[2:-3]
            self.BuscarCpfCliente.setText(f"{nomeEncontrado}")
            self.idCliente = int(str(idEncontrado[0])[1:-2])
            return CpfEncontrado
        
        except:
            print("Erro na pesquisa dos dados\n")
            self.BuscarCpfCliente.setText(f"Não existe!")
            self.Cpf = "000.000.000-00"
            return "Não foi possível achar!"
    
    
    def AcharIdVenda(self):
        self.meuCursor = self.conexao.cursor()  

        try:
            result = self.meuCursor.execute(
                f"select max(IDvenda) from Lanchonete.Venda")

            retorno = result.fetchall()
            MaiorId = int(str(retorno[0])[1:-2])
            self.idVenda = MaiorId + 1
            return self.idVenda

        except:
            print("Erro na pesquisa dos dados\n")
            return 0
      
    
    def FuncionarioDaVenda(self):
        return str(self.NomeFuncionarioVenda)


    def VerificarQuantidadeEmEstoque(self,idProduto):
        self.meuCursor = self.conexao.cursor()  
        quantidadeEmEstoque = 0

        try:
            result = self.meuCursor.execute(
                f"select QuantidadeEmEstoque from Lanchonete.Produto where IDproduto = {idProduto}")

            retorno = result.fetchall()
            quantidadeEmEstoque = int(str(retorno[0])[1:-2])
            return quantidadeEmEstoque
        
        except:
            print("Erro na pesquisa dos dados\n")
            return 0


    def AtualizarEstoque(self,vetProdutos,vetQuantidades):
        self.meuCursor = self.conexao.cursor()

        try:
            for i in range(0,len(vetProdutos)):
                self.meuCursor.execute(
                    f"update Lanchonete.Produto set QuantidadeEmEstoque -= {vetQuantidades[i]} where IDproduto = {vetProdutos[i]}")
                self.conexao.commit()
            return True
        except:
            print("Não foi possivel atualizar o estoque!")
            return False
        
    def closeEvent(self, event):
        self.conexao.close()
