import gradio as gr
from bot import responder_pregunta

def responder(mensaje, historial):
    respuesta = responder_pregunta(mensaje)
    historial.append((mensaje, respuesta))
    return "", historial
with gr.Blocks() as demo:
    gr.Markdown("# Asistente de Preguntas Frecuentes")
    chat = gr.Chatbot(
        label = "Historial de la conversación",
        value = [["", "Hola soy el chatbot de SoftDev Solutions. ¿En qué puedo ayudarte?"]])
    
    msg = gr.Textbox(placeholder="Escribe tu pregunta aquí...")
    clear = gr.Button("Limpiar historial")
    
    msg.submit(responder, [msg, chat], [msg, chat])
    clear.click(lambda: [], None, chatbot)
if __name__ == "__main__":
    demo.launch()
    

    