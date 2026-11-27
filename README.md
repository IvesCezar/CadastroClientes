# 📋 Sistema de Captação de Clientes

Sistema desenvolvido em **Python** integrado a um banco de dados **SQL** para automatizar o registro, armazenamento e gerenciamento de leads e clientes cadastrados.

---

## 🚀 Funcionalidades

* **Cadastro de Clientes:** Inserção de dados de novos clientes e potenciais contatos (leads).
* **Persistência de Dados:** Armazenamento estruturado utilizando banco de dados relacional.
* **Gerenciamento:** Consulta e organização das informações cadastradas através da aplicação.

---

## 🛠️ Tecnologias Utilizadas

* **Python 3.x** — Lógica principal e interface da aplicação (`app.py` e `banco.py`).
* **SQL** — Estruturação das tabelas e armazenamento dos registros (`Banco_Clientes_Cadastrados.sql`).

---

## 📂 Estrutura do Projeto

```text
├── Banco_Clientes_Cadastrados.sql   # Script de criação do banco de dados e tabelas
├── app.py                           # Arquivo principal para execução do sistema
├── banco.py                         # Módulo de conexão e operações com o banco de dados
└── README.md                        # Documentação do projeto
```

---

## ⚙️ Como Executar o Projeto

### 1. Pré-requisitos
Certifique-se de ter instalado em sua máquina:
* [Python 3](https://python.org)
* Um gerenciador de banco de dados SQL (como MySQL, PostgreSQL ou SQLite, conforme configurado no seu `banco.py`).

### 2. Clonar o repositório
```bash
git clone https://github.com
cd Capcta-o-de-clientes-
```

### 3. Configurar o Banco de Dados
1. Abra o seu gerenciador de banco de dados.
2. Execute o script `Banco_Clientes_Cadastrados.sql` para criar o banco e as tabelas necessárias.
3. Verifique as credenciais de conexão (host, usuário, senha e nome do banco) no arquivo `banco.py`.

### 4. Instalar dependências (se houver)
Caso utilize bibliotecas externas (como `mysql-connector-python`, `flask` ou `customtkinter`), instale-as via terminal:
```bash
pip install nome-da-biblioteca
```

### 5. Executar a aplicação
```bash
python app.py
```

---

## 🤝 Contribuição

Contribuições são sempre bem-vindas! Se quiser melhorar o projeto:
1. Faça um **Fork** do repositório.
2. Crie uma branch para sua funcionalidade (`git checkout -b feature/NovaFuncionalidade`).
3. Faça o commit das suas alterações (`git commit -m 'Adiciona nova funcionalidade'`).
4. Envie para a branch (`git push origin feature/NovaFuncionalidade`).
5. Abra um **Pull Request**.

---

## 👨‍💻 Autor

Desenvolvido por **Ives Diniz Cezar**  
[![GitHub](https://shields.io)](https://github.com)
