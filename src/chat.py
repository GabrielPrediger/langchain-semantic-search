import os
import sys
import threading
import itertools
import time

sys.path.insert(0, os.path.dirname(__file__))

from dotenv import load_dotenv
from search import search

load_dotenv()

PROMPT_TEMPLATE = """CONTEXTO:
{context}

REGRAS:
- Responda somente com base no CONTEXTO.
- Se a informação não estiver explicitamente no CONTEXTO, responda:
  "Não tenho informações necessárias para responder sua pergunta."
- Nunca invente ou use conhecimento externo.
- Nunca produza opiniões ou interpretações além do que está escrito.

EXEMPLOS DE PERGUNTAS FORA DO CONTEXTO:
Pergunta: "Qual é a capital da França?"
Resposta: "Não tenho informações necessárias para responder sua pergunta."

Pergunta: "Quantos clientes temos em 2024?"
Resposta: "Não tenho informações necessárias para responder sua pergunta."

Pergunta: "Você acha isso bom ou ruim?"
Resposta: "Não tenho informações necessárias para responder sua pergunta."

PERGUNTA DO USUÁRIO:
{question}

RESPONDA A "PERGUNTA DO USUÁRIO"
"""


class Spinner:
    def __init__(self, message="Pensando"):
        self._message = message
        self._stop_event = threading.Event()
        self._thread = threading.Thread(target=self._spin, daemon=True)

    def _spin(self):
        for frame in itertools.cycle(["⠋", "⠙", "⠹", "⠸", "⠼", "⠴", "⠦", "⠧", "⠇", "⠏"]):
            if self._stop_event.is_set():
                break
            sys.stdout.write(f"\r{frame} {self._message}...")
            sys.stdout.flush()
            time.sleep(0.08)
        sys.stdout.write("\r" + " " * (len(self._message) + 15) + "\r")
        sys.stdout.flush()

    def __enter__(self):
        self._thread.start()
        return self

    def __exit__(self, *_):
        self._stop_event.set()
        self._thread.join()


def get_llm():
    if os.getenv("OPENAI_API_KEY"):
        from langchain_openai import ChatOpenAI
        # gpt-5-nano conforme especificado no enunciado
        return ChatOpenAI(model="gpt-5-nano")
    elif os.getenv("GOOGLE_API_KEY"):
        from langchain_google_genai import ChatGoogleGenerativeAI
        return ChatGoogleGenerativeAI(model="gemini-2.5-flash-lite")
    else:
        print("Erro: defina OPENAI_API_KEY ou GOOGLE_API_KEY no arquivo .env")
        sys.exit(1)


def chat():
    llm = get_llm()
    print("=" * 50)
    print("  Sistema de Busca Semântica")
    print("  Digite 'sair' para encerrar")
    print("=" * 50)
    print()

    while True:
        try:
            question = input("PERGUNTA: ").strip()
        except (KeyboardInterrupt, EOFError):
            print("\nEncerrando...")
            break

        if question.lower() in ("sair", "exit", "quit"):
            print("Encerrando...")
            break

        if not question:
            continue

        with Spinner("Buscando"):
            results = search(question, k=10)

        if not results:
            print("RESPOSTA: Não tenho informações necessárias para responder sua pergunta.\n")
            continue

        context = "\n\n".join([doc.page_content for doc, _score in results])
        prompt = PROMPT_TEMPLATE.format(context=context, question=question)

        with Spinner("Pensando"):
            response = llm.invoke(prompt)
        print(f"RESPOSTA: {response.content}\n")


if __name__ == "__main__":
    chat()
