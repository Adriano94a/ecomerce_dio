# 🛒 E-commerce Cloud (Simulação Azure)

## 📌 Visão Geral

Este projeto foi desenvolvido para o **bootcamp da DIO**, com foco em **arquitetura cloud no Microsoft Azure**, porém **executado 100% localmente** para **evitar qualquer custo financeiro**.

A solução implementa um **MVP técnico de e-commerce**, demonstrando integração entre frontend, backend, banco de dados e armazenamento de arquivos, mantendo **total compatibilidade conceitual e estrutural com serviços Azure**.

> ⚠️ Importante: a execução local **não compromete a validade técnica do projeto**, pois a arquitetura segue exatamente os mesmos princípios utilizados em produção na Azure.

---

## 🧠 Arquitetura da Solução (Equivalência Azure)

```
[ Usuário ]
     ↓
[ Streamlit UI ]
     ↓
[ Python Service Layer ]
     ↓
[ SQLite ]  → (Equivalente ao Azure SQL Database)
     ↓
[ File Storage Local ] → (Equivalente ao Azure Blob Storage)
```

### 🔁 Equivalência Cloud

| Execução Local     | Azure (Produção)              |
| ------------------ | ----------------------------- |
| SQLite             | Azure SQL Database            |
| File Storage Local | Azure Blob Storage            |
| Python             | Azure App Service / Container |
| Streamlit          | Web App / Container           |

---

## 🧰 Tecnologias Utilizadas

- **Python 3.x** — camada de lógica
- **Streamlit** — frontend web
- **SQLite** — banco de dados relacional local
- **File System** — armazenamento de imagens
- # **Git / GitHub** — versionamento

* **Python 3.x** — camada de lógica
* **Streamlit** — frontend web
* **SQLite** — banco de dados relacional local
* **File System** — armazenamento de imagens
* **Git / GitHub** — versionamento
  (Projeto e-commerce local simulando arquitetura Azure)

---

## ⚙️ Funcionalidades Implementadas

- Cadastro de produtos
- Upload de imagens de produtos
- Persistência de dados em banco relacional
- # Listagem de produtos cadastrados

* Cadastro de produtos
* Upload de imagens de produtos
* Persistência de dados em banco relacional
* Listagem de produtos cadastrados
  (Projeto e-commerce local simulando arquitetura Azure)

---

## 📁 Estrutura do Projeto

```
ecommerce-dio/
│
├── app.py
├── requirements.txt
│
├── services/
│   ├── db_service.py
│   └── storage_service.py
│
├── database/
│   └── db.sqlite
│
└── storage/
    └── produtos/
```

---

## ▶️ Como Executar o Projeto

### 1️⃣ Clonar o repositório

```bash
git clone <URL_DO_REPOSITORIO>
cd ecommerce-dio
```

### 2️⃣ Criar ambiente virtual

```bash
python -m venv venv
venv\Scripts\activate
```

### 3️⃣ Instalar dependências

```bash
pip install -r requirements.txt
```

### 4️⃣ Executar a aplicação

```bash
streamlit run app.py
```

---

## 💰 Observação Importante sobre Custos

Este projeto foi desenvolvido **sem utilização de recursos pagos da Azure**, visando **segurança financeira** durante o aprendizado.

A arquitetura apresentada é **totalmente compatível com Azure**, sendo necessária apenas a substituição dos serviços locais por:

<<<<<<< HEAD

- Azure SQL Database
- # Azure Blob Storage

* Azure SQL Database
* Azure Blob Storage
  (Projeto e-commerce local simulando arquitetura Azure)

Nenhuma refatoração estrutural seria necessária para migração.

---

## 🚀 Possíveis Evoluções (Roadmap)

<<<<<<< HEAD

- Autenticação de usuários
- Deploy em Azure App Service
- Integração real com Azure SQL
- Integração real com Azure Blob Storage
- # Infraestrutura como Código (Bicep / Terraform)

* Autenticação de usuários
* Deploy em Azure App Service
* Integração real com Azure SQL
* Integração real com Azure Blob Storage
* Infraestrutura como Código (Bicep / Terraform)
  (Projeto e-commerce local simulando arquitetura Azure)

---

## 👤 Autor

Projeto desenvolvido por **Adriano Souza**

Bootcamp DIO — Arquitetura Cloud com Azure

---

## 🧠 Nota Técnica

A decisão de executar localmente demonstra **maturidade técnica**, controle de custos e entendimento de arquitetura cloud — habilidades essenciais para ambientes corporativos.
<<<<<<< HEAD

=======

(Projeto e-commerce local simulando arquitetura Azure)
