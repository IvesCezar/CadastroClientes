CREATE DATABASE cadastro_clientes;
USE cadastro_clientes;

CREATE TABLE clientes(
	id INT auto_increment PRIMARY KEY,
    nome VARCHAR(50) NOT NULL,
    cpf VARCHAR(30) NOT NULL,
    telefone int NOT NULL
);

CREATE USER 'Vendas'@'localhost'
IDENTIFIED BY 'App@Vendas2026';

GRANT SELECT, INSERT ON cadastro_clientes.clientes
TO 'Vendas'@'localhost';

SHOW GRANTS FOR 'Vendas'@'localhost';
SELECT * FROM clientes;