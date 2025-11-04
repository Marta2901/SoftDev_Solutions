from respuestas import FAQ
from utils import jaccard

def responder_pregunta(pregunta: str) -> str:
    mejor_score = 0.0
    mejor_respuesta = "Lo siento, no tengo una respuesta para esa pregunta."
    for faq, resp in FAQ:
        score = jaccard(pregunta, faq)
        if score > mejor_score:
            mejor_score = score
            mejor_respuesta = resp
    return mejor_respuesta
