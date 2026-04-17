# Ingestão e Busca Semântica com LangChain e PostgreSQL

Sistema de busca semântica em PDFs usando LangChain, pgVector e modelos de linguagem.

## Pré-requisitos

- Python 3.10+
- Docker Desktop
- API Key da [OpenAI](https://platform.openai.com/api-keys) **ou** [Google Gemini](https://aistudio.google.com/app/apikey)

## Configuração

**1. Clone o repositório:**
```bash
git clone <url-do-repositorio>
cd langchain-semantic-search
```

**2. Crie e ative o ambiente virtual:**
```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate
```

**3. Instale as dependências:**
```bash
pip install -r requirements.txt
```

**4. Configure as variáveis de ambiente:**
```bash
cp .env.example .env
```
Edite o arquivo `.env` e adicione sua chave de API:
- Para OpenAI: `OPENAI_API_KEY=sk-...`
- Para Gemini: `GOOGLE_API_KEY=AIza...`

**5. Adicione seu PDF:**

Coloque o arquivo PDF na raiz do projeto com o nome `document.pdf`.

## Execução

**1. Suba o banco de dados:**
```bash
docker compose up -d
```

**2. Execute a ingestão do PDF:**
```bash
python src/ingest.py
```

**3. Inicie o chat:**
```bash
python src/chat.py
```

## Exemplo de uso

```
PERGUNTA: Qual o faturamento da Empresa SuperTechIABrazil?
RESPOSTA: O faturamento foi de 10 milhões de reais.

PERGUNTA: Quantos clientes temos em 2024?
RESPOSTA: Não tenho informações necessárias para responder sua pergunta.
```

## Estrutura do projeto

```
├── docker-compose.yml    # PostgreSQL + pgVector
├── requirements.txt      # Dependências Python
├── .env.example          # Template de variáveis de ambiente
├── src/
│   ├── ingest.py         # Ingestão do PDF no banco vetorial
│   ├── search.py         # Busca por similaridade
│   └── chat.py           # Interface CLI
├── document.pdf          # PDF para ingestão
└── README.md
```

## Tecnologias

- **LangChain** — orquestração do pipeline
- **PostgreSQL + pgVector** — banco vetorial
- **OpenAI** (`text-embedding-3-small` + `gpt-5-nano`) ou **Gemini** (`embedding-001` + `gemini-2.5-flash-lite`)
- **Docker** — execução do banco de dados
