import gradio as gr

from agent import agent


def chat(message, history):
    return agent(message)


demo = gr.ChatInterface(
    fn=chat,
    title="🛍️ Shopping Assistant",
    description="Ask me the price of products."
)

demo.launch()