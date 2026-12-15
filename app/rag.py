"""RAG mínimo: BM25 em Python puro sobre as notas de data/notas.

Sem embeddings de propósito: o foco do estudo são os evals, e um retriever
simples e determinístico deixa as falhas de recuperação fáceis de enxergar.
"""

from __future__ import annotations

import math
import re
import unicodedata
from collections import Counter
from dataclasses import dataclass
from functools import lru_cache

from app.config import DATA

STOPWORDS = set(
    "a o e de da do das dos em no na nos nas um uma uns umas para por com sem que se como mais "
    "ao aos à às é ser ter tem há ou mas seu sua seus suas pelo pela pelos pelas isso esse essa "
    "este esta qual quando onde muito pode posso devo meu minha".split()
)


def normalizar(texto: str) -> str:
    sem_acento = unicodedata.normalize("NFKD", texto).encode("ascii", "ignore").decode()
    return sem_acento.lower()


def tokenizar(texto: str) -> list[str]:
    return [t for t in re.findall(r"[a-z0-9]+", normalizar(texto)) if len(t) > 2 and t not in STOPWORDS]


@dataclass
class Trecho:
    fonte: str
    titulo: str
    texto: str
    tokens: list[str]


@lru_cache(maxsize=1)
def _indice() -> tuple[list[Trecho], dict[str, int], float]:
    trechos: list[Trecho] = []
    for arquivo in sorted((DATA / "notas").glob("*.md")):
        linhas = arquivo.read_text().strip().splitlines()
        titulo = linhas[0].lstrip("# ").strip()
        corpo = "\n".join(linhas[1:]).strip()
        for paragrafo in re.split(r"\n\s*\n", corpo):
            if paragrafo.strip():
                trechos.append(Trecho(arquivo.name, titulo, paragrafo.strip(), tokenizar(titulo + " " + paragrafo)))
    df: Counter[str] = Counter()
    for t in trechos:
        df.update(set(t.tokens))
    media = sum(len(t.tokens) for t in trechos) / max(len(trechos), 1)
    return trechos, dict(df), media


def buscar(pergunta: str, k: int = 3, k1: float = 1.5, b: float = 0.75) -> list[dict]:
    trechos, df, media = _indice()
    consulta = tokenizar(pergunta)
    n = len(trechos)
    pontuados = []
    for t in trechos:
        tf = Counter(t.tokens)
        score = 0.0
        for termo in consulta:
            if termo not in tf:
                continue
            idf = math.log(1 + (n - df[termo] + 0.5) / (df[termo] + 0.5))
            score += idf * tf[termo] * (k1 + 1) / (tf[termo] + k1 * (1 - b + b * len(t.tokens) / media))
        if score > 0:
            pontuados.append((score, t))
    pontuados.sort(key=lambda x: -x[0])
    return [
        {"fonte": t.fonte, "titulo": t.titulo, "texto": t.texto, "score": round(s, 3)}
        for s, t in pontuados[:k]
    ]
