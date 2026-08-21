# 📚 BookFlow

Sistema de gerenciamento de biblioteca desenvolvido em Python e SQLite.

O BookFlow permite cadastrar e gerenciar livros e leitores, realizar empréstimos e devoluções, controlar o estoque e consultar relatórios da biblioteca através de uma interface simples pelo terminal.

---

## ✨ Funcionalidades

### 📚 Livros
- Cadastro de livros
- Listagem de livros
- Busca por título
- Edição de livros
- Exclusão de livros
- Controle de quantidade disponível

### 👤 Leitores
- Cadastro de leitores
- Listagem de leitores
- Busca por nome
- Edição de leitores
- Exclusão de leitores
- Validação de e-mail duplicado

### 🔄 Empréstimos
- Realização de empréstimos
- Listagem de leitores durante o empréstimo
- Listagem de livros disponíveis
- Controle automático do estoque
- Bloqueio de empréstimos duplicados

### ↩️ Devoluções
- Listagem de empréstimos ativos
- Registro da devolução
- Atualização automática do estoque

### 📊 Relatórios
- Resumo da biblioteca
- Total de livros cadastrados
- Total de livros disponíveis
- Total de leitores
- Empréstimos ativos
- Livros mais emprestados

### 🛡️ Validações
- Tratamento de entradas inválidas
- Impedimento de quantidades negativas
- Validação de campos obrigatórios
- Verificação de livros disponíveis
- Verificação de leitores existentes
- Verificação de empréstimos duplicados

---

## 🛠️ Tecnologias

- **Python 3**
- **SQLite**
- **SQL**
- **Git**
- **GitHub**

---

## 📁 Estrutura do projeto

```text
bookflow/
│
├── database/
│   └── bookflow.db
│
├── src/
│   ├── main.py
│   ├── database.py
│   ├── livros.py
│   ├── leitores.py
│   ├── emprestimos.py
│   └── relatorios.py
│
├── .gitignore
└── README.md
```

---

## ⚙️ Como executar

### 1. Clone o repositório

```bash
git clone URL_DO_REPOSITORIO
```

### 2. Entre na pasta

```bash
cd bookflow
```

### 3. Crie um ambiente virtual

Windows:

```bash
python -m venv .venv
```

### 4. Ative o ambiente virtual

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

Windows CMD:

```cmd
.venv\Scripts\activate
```

### 5. Execute o sistema

```bash
python src/main.py
```

---

## 🖥️ Menu principal

Ao executar o sistema, será apresentado:

```text
==================================================
                📚 BOOKFLOW
         Sistema de Gerenciamento
==================================================
1. 📚 Livros
2. 👤 Leitores
3. 🔄 Empréstimos
4. 📊 Relatórios
0. 🚪 Sair
==================================================
```

---

## 🗄️ Banco de dados

O projeto utiliza **SQLite** para armazenamento dos dados.

O banco contém as seguintes entidades:

- `usuarios`
- `livros`
- `emprestimos`

Os relacionamentos permitem associar leitores aos livros emprestados e controlar automaticamente a quantidade disponível.

---

## 🎯 Objetivo

O projeto foi desenvolvido com o objetivo de praticar conceitos de desenvolvimento em Python, banco de dados, SQL, CRUD, organização de código, validação de dados e lógica de sistemas.

---

## 🚀 Próximas melhorias

Algumas funcionalidades que podem ser adicionadas futuramente:

- Interface gráfica
- Sistema de login
- Controle de permissões
- Exportação de relatórios
- Dashboard
- API REST
- Interface web
- Testes automatizados

---

## 👨‍💻 Autor

**Victor Silva**

Estudante de Sistemas de Informação.

---

⭐ Se este projeto foi útil ou interessante, considere deixar uma estrela no repositório!