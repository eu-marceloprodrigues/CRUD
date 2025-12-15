# 📌 Projeto CRUD de Login com Python e MySQL

Este projeto é um **CRUD (Create, Read, Update, Delete)** simples para gerenciamento de usuários, desenvolvido em **Python** com integração ao **MySQL**. Ele foi criado com fins educacionais para praticar conceitos de banco de dados, segurança básica e organização de código.

---

## 🚀 Funcionalidades

* ➕ Cadastrar usuário
* 📖 Listar usuários cadastrados
* ✏️ Alterar senha do usuário
* 🗑️ Deletar usuário
* 🔐 Senhas armazenadas com **hash SHA-256**
* 🔁 Menu interativo em loop (`while`)

---

## 🛠️ Tecnologias utilizadas

* Python 3
* MySQL
* Biblioteca `mysql-connector-python`
* Hash de senha com `hashlib`

---

## 📁 Estrutura do projeto

```text
CRUD/
│
├── main.py               # Menu e interação com o usuário
├── conexao_banco.py      # Conexão e funções CRUD
├── database/
│   └── estrutura_tblog.sql  # Estrutura da tabela MySQL
├── .gitignore
└── README.md
```

---

## 🗄️ Banco de Dados

### 1️⃣ Criar o banco

```sql
CREATE DATABASE bdlogin;
```

### 2️⃣ Usar o banco

```sql
USE bdlogin;
```

### 3️⃣ Criar a tabela

No terminal, execute:

```bash
mysql -u root -p bdlogin < database/estrutura_tblog.sql
```

---

## ▶️ Como executar o projeto

1. Clone o repositório:

```bash
git clone https://github.com/seu-usuario/seu-repositorio.git
```

2. Instale a dependência:

```bash
pip install mysql-connector-python
```

3. Configure o banco MySQL (usuário, senha e database)

4. Execute o programa:

```bash
python main.py
```

---

## 🔐 Segurança

* As senhas **não são armazenadas em texto puro**
* É utilizado hash SHA-256
* O projeto **não deve ser usado em produção**, apenas para fins de estudo

---

## 📌 Observações

* Não suba credenciais reais no GitHub
* Utilize `.env` para projetos maiores
* Este projeto pode ser expandido para:

  * Login com verificação de senha
  * Interface gráfica (Tkinter)
  * API REST (FastAPI)
  * POO

---

## 👨‍💻 Autor

Projeto desenvolvido para fins de **aprendizado em Python e MySQL**.

---

## ⭐ Contribuições

Sugestões e melhorias são bem-vindas!

Se este projeto te ajudou, deixe uma ⭐ no repositório 😊
