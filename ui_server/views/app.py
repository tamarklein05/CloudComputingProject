import os
import gradio as gr
from ui_server.controllers.backend import consume_article_ids, fetch_articles_by_ids, format_articles

TOPICS = ["sports", "politics", "entertainment", "technology", "others"]

def on_topic_click(topic):
    try:
        article_ids = consume_article_ids(topic)
        articles = fetch_articles_by_ids(article_ids)
        result = format_articles(articles)
        return result
    except Exception as e:
        return f"<div style='color: red; padding: 20px; border: 1px solid red; border-radius: 8px;'>Error while retrieving articles for topic {topic}: {e}</div>"

with gr.Blocks(title="NewNews") as demo:
   
    # Main title
    gr.HTML("<h1 style='text-align:center; color:#007bff; font-weight:900; font-family:Helvetica, Arial, sans-serif; margin: 30px 0; font-size: 56px; letter-spacing: 2px; text-shadow: 2px 2px 4px rgba(0,0,0,0.1);'>NewNews</h1>")
   
    # Topic buttons in a row at the top
    with gr.Row(elem_classes="button-row"):
        buttons = []
        for topic in TOPICS:
            btn = gr.Button(topic.capitalize(), elem_classes="topic-btn")
            buttons.append(btn)
   
    # Content area for articles
    output_area = gr.HTML("", elem_classes="content-area")
   
    # Bind button clicks to fetch articles
    for btn, topic in zip(buttons, TOPICS):
        btn.click(fn=on_topic_click, inputs=gr.Textbox(value=topic, visible=False), outputs=output_area)

    # Add CSS styling
    gr.HTML("""
    <style>
    /* Full-width and zero-margin/padding fixes for Gradio elements */
    body, html {
        padding: 0 !important;
        margin: 0 !important;
        height: 100vh !important;
        overflow: auto !important;
        background-color: #e8e8e8 !important;
    }
    
    .gradio-container {
        padding: 0 !important;
        margin: 0 !important;
        max-width: 100% !important;
        width: 100% !important;
        min-height: 100vh !important;
        box-sizing: border-box;
        background-color: #e8e8e8 !important;
    }
   
    /* Removes default padding from the Gradio Blocks container */
    .gradio-container > div:nth-child(2) {
        padding: 20px 30px !important;
        min-height: calc(100vh - 80px) !important;
    }
   
    /* Adjusts padding for the title container */
    .gradio-container > div:first-child {
        padding-top: 20px !important;
        padding-bottom: 0 !important;
        padding-left: 0 !important;
        padding-right: 0 !important;
    }
   
    /* Button row at the top */
    .button-row {
        display: flex;
        flex-direction: row;
        justify-content: center;
        gap: 20px;
        margin-bottom: 30px !important;
        flex-wrap: wrap;
    }
   
    /* Topic buttons */
    .topic-btn {
        background-color: #007bff !important;
        color: white !important;
        border: none !important;
        border-radius: 16px !important;
        font-weight: bold !important;
        padding: 18px 35px !important;
        font-size: 20px !important;
        transition: background-color 0.3s ease, transform 0.2s ease !important;
        cursor: pointer !important;
        flex: 0 0 auto !important;
    }
    .topic-btn:hover {
        background-color: #3399ff !important;
        transform: translateY(-2px) !important;
    }

    /* Content area - FILLS REMAINING SPACE */
    .content-area {
        display: flex;
        flex-wrap: wrap;
        gap: 20px;
        width: 100% !important;
        padding: 0 !important;
        align-content: flex-start;
    }

    /* Article cards - TWO PER ROW */
    .news-card {
        display: flex;
        flex-direction: column;
        background-color: #fafafa;
        border: 1px solid #ddd;
        border-radius: 12px;
        padding: 20px;
        box-shadow: 0 2px 5px rgba(0,0,0,0.1);
        transition: transform 0.2s ease, box-shadow 0.2s ease;
        /* Calculation for 2 columns: (100% - 1 gap) / 2 */
        flex: 1 1 calc((100% - 20px) / 2);
        max-width: calc((100% - 20px) / 2);
    }
    
    .news-card:hover {
        transform: translateY(-3px);
        box-shadow: 0 4px 12px rgba(0,0,0,0.15);
    }
    
    @media (max-width: 768px) {
        .button-row {
            gap: 10px;
        }
        .topic-btn {
            padding: 12px 20px !important;
            font-size: 16px !important;
        }
        .news-card {
            flex: 1 1 100%;
            max-width: 100%;
            padding: 15px !important;
        }
    }
    </style>
    """)

if __name__ == "__main__":
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    icon_path = os.path.join(base_dir, "icons", "icon.png")
    demo.launch()