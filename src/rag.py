import os
import chromadb
from chromadb.utils import embedding_functions


def abrir_coleccion():
    client = chromadb.PersistentClient(path="data/chroma")
    ef = embedding_functions.DefaultEmbeddingFunction()
    col = client.get_or_create_collection("protocolos", embedding_function=ef)

    if col.count() == 0:
        for fn in os.listdir("docs"):
            if not fn.endswith(".md"):
                continue
            texto = open("docs/" + fn).read()
            parrafos = texto.split("\n\n")
            for i, p in enumerate(parrafos):
                p = p.strip()
                if len(p) > 30:
                    col.add(documents=[p], ids=[fn + "_" + str(i)],
                            metadatas=[{"fuente": fn}])
        print("indexados los docs")
    return col


def buscar(q, k=3):
    col = abrir_coleccion()
    if col.count() == 0:
        return []
    res = col.query(query_texts=[q], n_results=k)
    salida = []
    for doc, meta in zip(res["documents"][0], res["metadatas"][0]):
        salida.append({"texto": doc, "fuente": meta["fuente"]})
    return salida


if __name__ == "__main__":
    for r in buscar("retraso de 25 minutos"):
        print(r["fuente"], "->", r["texto"][:80])
