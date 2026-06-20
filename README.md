# b2bflow - Automação de Mensagens via WhatsApp

## Sobre o projeto

Este projeto tem como objetivo automatizar o envio de mensagens personalizadas via WhatsApp, utilizando dados armazenados no Supabase e integração com a API da Z-API.

O sistema busca contatos em um banco de dados, personaliza mensagens e envia automaticamente via WhatsApp.

---

## Fluxo da aplicação

```text
Supabase (Banco de dados)
        ↓
Python (Lógica da aplicação)
        ↓
Z-API (Envio de mensagens)
        ↓
WhatsApp (Entrega final)
```

---

## Tecnologias utilizadas

* Python 3
* Supabase (PostgreSQL como serviço)
* Z-API (API de WhatsApp)
* Requests
* python-dotenv

---

## Estrutura do projeto

```text
desafio-b2bflow/
│
├── main.py
├── .env
├── requirements.txt
│
├── services/
│   ├── supabase_service.py
│   └── zapi_service.py
│
└── README.md
```

---

## Estrutura da tabela (Supabase)

Tabela: `contatos`

| Campo    | Tipo |
| -------- | ---- |
| id       | int  |
| nome     | text |
| telefone | text |

---

## Variáveis de ambiente (.env)

Crie um arquivo `.env` na raiz do projeto:

```env
SUPABASE_URL=https://sua-url.supabase.co
SUPABASE_KEY=sua-chave-anon

ZAPI_INSTANCE_ID=seu_instance_id
ZAPI_TOKEN=seu_token
```

---

## Como executar o projeto

### 1. Clonar o repositório

```bash
git clone https://github.com/seu-usuario/desafio-b2bflow.git
cd desafio-b2bflow
```

---

### 2. Criar ambiente virtual

```bash
python -m venv venv
```

Ativar:

**Windows:**

```bash
venv\Scripts\activate
```

---

### 3. Instalar dependências

```bash
pip install -r requirements.txt
```

---

### 4. Executar o projeto

```bash
python main.py
```

---

## Funcionalidades

* Busca contatos no Supabase
* Limita envio para até 3 contatos
* Personaliza mensagem com o nome do contato
* Envia mensagens via WhatsApp usando Z-API
* Retorna status de envio no terminal

---

## Exemplo de mensagem enviada

```
Olá, João tudo bem com você?
```

---

## Aprendizados

Este projeto envolve conceitos importantes como:

* Integração com APIs REST
* Manipulação de banco de dados (PostgreSQL/Supabase)
* Automação de processos
* Organização de código em Python
* Uso de variáveis de ambiente (.env)

---

## Autor

Projeto desenvolvido como parte de um desafio técnico para vaga de estágio em desenvolvimento Python.

---

## Observações

* Certifique-se de que a instância da Z-API está conectada ao WhatsApp.
* Os números devem estar no formato internacional (ex: 55 + DDD + número).
* O Supabase deve estar com RLS configurado corretamente.
