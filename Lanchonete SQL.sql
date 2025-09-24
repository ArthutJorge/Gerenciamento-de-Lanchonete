CREATE SCHEMA Lanchonete

CREATE TABLE Lanchonete.Cliente (
	IDcliente INT PRIMARY KEY,
	CPF VARCHAR(14) UNIQUE NOT NULL,
	Telefone VARCHAR(16) NOT NULL,
	Nome VARCHAR(80) NOT NULL
)

CREATE TABLE Lanchonete.Empresa (
	IDempresa VARCHAR(6) PRIMARY KEY,
	Senha VARCHAR(30) NOT NULL,
	CNPJ VARCHAR(18) UNIQUE NOT NULL
)

CREATE TABLE Lanchonete.ClienteEmpresa (
	IDclienteEmpresa VARCHAR(6) PRIMARY KEY,
	IDcliente INT NOT NULL
	CONSTRAINT fk_clienteEmpresa FOREIGN KEY(IDcliente)
	REFERENCES Lanchonete.Cliente(IDcliente),
	IDempresa varchar(6) NOT NULL
	CONSTRAINT fk_empresaCliente FOREIGN KEY(IDempresa)
	REFERENCES Lanchonete.Empresa(IDempresa)
)

CREATE TABLE Lanchonete.Funcionario(
	IDfuncionario INT PRIMARY KEY,
	cargadetrabalho INT NOT NULL,
	CPF VARCHAR(14) UNIQUE NOT NULL,
	Funcao VARCHAR(40) NOT NULL,
	RG VARCHAR(14) UNIQUE NOT NULL,
	SenhaFuncionario VARCHAR(30) NOT NULL,
	nome VARCHAR(80) NOT NULL,
	IDempresa VARCHAR(6) NOT NULL,
	CONSTRAINT fk_empresaFuncionario FOREIGN KEY(IDempresa)
	REFERENCES Lanchonete.Empresa(IDempresa)
)

CREATE TABLE Lanchonete.Gerente(
	IDGerente VARCHAR(6) PRIMARY KEY,
	CPF VARCHAR(14) UNIQUE NOT NULL,
	RG VARCHAR(14) UNIQUE NOT NULL,
	SenhaGerente VARCHAR(30) NOT NULL,
	nome VARCHAR(80) NOT NULL,
	IDempresa VARCHAR(6) NOT NULL,
	CONSTRAINT fk_empresaGerente FOREIGN KEY(IDempresa)
	REFERENCES Lanchonete.Empresa(IDempresa)
)

CREATE TABLE Lanchonete.Produto(
	IDproduto VARCHAR(6) PRIMARY KEY,
	NomeProduto VARCHAR(100) NOT NULL,
	QuantidadeEmEstoque INT NOT NULL,
	PrecoProduto FLOAT(3) NOT NULL,
	DescricaoProduto VARCHAR(1000) NOT NULL,
	IDempresa VARCHAR(6) NOT NULL,
	CONSTRAINT fk_empresaProduto FOREIGN KEY(IDempresa)
	REFERENCES Lanchonete.Empresa(IDempresa)
)

CREATE TABLE Lanchonete.Venda(
	IDvenda INT PRIMARY KEY,
	Desconto FLOAT(6) DEFAULT(0) NOT NULL ,
	QuantidadeProduto VARCHAR(50) NOT NULL,
	Valordavenda FLOAT(6) NOT NULL,
	formaDePagamento VARCHAR(20) NOT NULL,
	IDcliente INT NOT NULL,
	IDfuncionario INT NOT NULL,
	CONSTRAINT fk_clienteVenda FOREIGN KEY(IDcliente)
	REFERENCES Lanchonete.Cliente(IDcliente),
	CONSTRAINT fk_funcionarioVenda FOREIGN KEY(IDfuncionario)
	REFERENCES Lanchonete.Funcionario(IDfuncionario),
	Produtos VARCHAR(50) not null
)

SELECT * FROM Lanchonete.Cliente
SELECT * FROM Lanchonete.Gerente
SELECT * FROM Lanchonete.Empresa
SELECT * FROM Lanchonete.ClienteEmpresa
SELECT * FROM Lanchonete.Funcionario
SELECT * FROM Lanchonete.Produto 
SELECT * FROM Lanchonete.Venda
