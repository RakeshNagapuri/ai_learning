import gradio as gr 
from summarizer import Summarizer

gr.Interface(
    fn=summarize,
    inputs = gr.Textbox(label="Website URL"),
    outputs = gr.Markdown(label="Summary"),
    title = "Website Summarizer",
).launch(share=True)