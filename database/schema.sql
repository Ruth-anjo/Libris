CREATE DATABASE livraria;
USE livraria;

CREATE TABLE livros (
  id INT AUTO_INCREMENT PRIMARY KEY,
  titulo VARCHAR(200) NOT NULL,
  autor VARCHAR(100),
  preco_custo DECIMAL(10,2),
  preco_venda DECIMAL(10,2),
  estoque INT DEFAULT 0
);

CREATE TABLE clientes (
  id INT AUTO_INCREMENT PRIMARY KEY,
  nome VARCHAR(100) NOT NULL,
  telefone VARCHAR(20),
  email VARCHAR(100)
);

CREATE TABLE vendas (
  id INT AUTO_INCREMENT PRIMARY KEY,
  cliente_id INT,
  data_venda DATE,
  total DECIMAL(10,2),
  FOREIGN KEY (cliente_id) REFERENCES clientes(id)
);

CREATE TABLE itens_venda (
  id INT AUTO_INCREMENT PRIMARY KEY,
  venda_id INT,
  livro_id INT,
  quantidade INT,
  preco_unitario DECIMAL(10,2),
  FOREIGN KEY (venda_id) REFERENCES vendas(id),
  FOREIGN KEY (livro_id) REFERENCES livros(id)
);

INSERT INTO livros (titulo, autor, preco_custo, preco_venda, estoque) VALUES
('O Pequeno Príncipe', 'Saint-Exupéry', 15.00, 29.90, 20),
('Dom Casmurro', 'Machado de Assis', 12.00, 24.90, 15),
('Harry Potter', 'J.K. Rowling', 25.00, 49.90, 10);

INSERT INTO clientes (nome, telefone, email) VALUES
('Ana Silva', '11999999999', 'ana@gmail.com'),
('João Pedro', '11988888888', 'joao@gmail.com');
