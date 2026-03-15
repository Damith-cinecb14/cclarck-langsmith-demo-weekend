import gradio as gr

from app import execute_graph


def chat(query):
    return execute_graph(query)

ui = gr.Interface(
    fn=chat,
    inputs=[gr.Textbox(lines=2, placeholder="ASk about news")],
    outputs=gr.Textbox(lines=20),
    title="C Clarke Personal Assistance",
    description="Type anything you like"
)

ui.launch()