import os
import gradio as gr
from ui_server.controllers.backend import consume_article_ids, fetch_articles_by_ids, format_articles

TOPICS = ["sports", "politics", "entertainment", "technology", "others"]

def on_topic_click(topic):
    try:
        # Note: In the Gradio binding, the input is the topic string,
        # but it's passed via a hidden Textbox component.
        article_ids = consume_article_ids(topic)
        articles = fetch_articles_by_ids(article_ids)
        result = format_articles(articles)
        return result
    except Exception as e:
        # It's better to return a styled error message for the HTML output
        return f"<div style='color: red; padding: 20px; border: 1px solid red; border-radius: 8px;'>Error while retrieving articles for topic {topic}: {e}</div>"

with gr.Blocks(title="NewNews") as demo:
   
    # Main title
    gr.HTML("<h1 style='text-align:center; color:black; font-weight:bold; font-family:Arial;'>NewNews</h1>")
   
    # Main container: sidebar + content
    with gr.Row(elem_classes="main-container"):
       
        # Sidebar for topic buttons
        with gr.Column(elem_classes="sidebar"):
            buttons = []
            for topic in TOPICS:
                btn = gr.Button(topic.capitalize(), elem_classes="topic-btn")
                buttons.append(btn)
       
        # Content area for articles
        output_area = gr.HTML("", elem_classes="content-area")
   
    # Bind button clicks to fetch articles
    for btn, topic in zip(buttons, TOPICS):
        # We use a trick here: passing the 'topic' as a hidden Textbox input
        # so the button knows which topic to fetch.
        btn.click(fn=on_topic_click, inputs=gr.Textbox(value=topic, visible=False), outputs=output_area)

    # Add CSS styling
    gr.HTML("""
    <style>
    /* Global Gradio Fixes - Helps remove unwanted padding/margins from parent elements */
    .gradio-container, .main-container > div:first-child {
        padding: 0 !important;
        margin: 0 !important;
        max-width: none !important;
    }
   
    /* Sidebar buttons */
    .topic-btn {
        background-color: #007bff !important;
        color: white !important;
        border: none !important;
        border-radius: 12px !important;
        font-weight: bold !important;
        padding: 18px 28px !important;
        margin-bottom: 20px !important;
        width: 180px !important; /* Fixed width for button */
        font-size: 18px !important;
        transition: background-color 0.3s ease !important;
    }
    .topic-btn:hover {
        background-color: #3399ff !important;
    }

    /* --- Main layout (Modified) --- */
    .main-container {
        display: flex;
        flex-direction: row;
        align-items: flex-start;
        gap: 30px; /* space between sidebar and articles */
        width: 100% !important; /* Ensure the main container uses full width */
        min-width: 0;
    }
    .sidebar {
        /* Important: Prevents sidebar from growing, only takes space needed by buttons */
        flex-grow: 0;
        /* Important: Prevents sidebar from shrinking */
        flex-shrink: 0;
        display: flex;
        flex-direction: column;
        align-items: flex-start;
        /* Added some padding to the right for visual spacing from the cards */
        padding-right: 15px;
    }

    /* Content area (Modified) */
    .content-area {
        /* Important: Fills the remaining space completely */
        flex: 1;
        display: flex;
        flex-wrap: wrap;
        gap: 16px;
        min-width: 0;
        /* Important: Added 0 padding to ensure no gap on the right edge */
        padding: 0 !important;
    }

    /* Article cards (Modified for 3 Columns) */
    .news-card {
        display: flex;
        flex-direction: column;
        background-color: #fafafa;
        border: 1px solid #ddd;
        border-radius: 12px;
        padding: 15px;
        box-shadow: 0 2px 5px rgba(0,0,0,0.1);
        transition: transform 0.2s ease, box-shadow 0.2s ease;
        /* Calculates 3 columns, fills space completely */
        flex: 1 1 calc((100% - (2 * 16px)) / 3); /* 2 gaps of 16px */
        min-width: 250px; /* Ensures cards don’t get too narrow */
    }
    .news-card:hover {
        transform: scale(1.01);
        box-shadow: 0 4px 10px rgba(0,0,0,0.15);
    }
    .news-image img {
        width: 100%;
        height: 180px;
        object-fit: cover;
        border-radius: 10px;
        margin-bottom: 10px;
    }
    .news-content h3 {
        margin: 0;
        font-size: 18px;
        color: #222;
    }
    .news-content .date {
        font-size: 14px;
        color: #777;
        margin-bottom: 8px;
    }
    .news-content .text {
        font-size: 15px;
        line-height: 1.4;
        color: #000;
    }

    /* Medium screens: 2 columns */
    @media (max-width: 1200px) {
        .news-card {
            /* Calculates 2 columns, fills space completely */
            flex: 1 1 calc((100% - 16px) / 2); /* 1 gap of 16px */
        }
    }

    /* Small screens: 1 column */
    @media (max-width: 800px) {
        .news-card {
            flex: 1 1 100% !important;
        }
        /* Mobile adjustment for sidebar and main container */
        .main-container {
            flex-direction: column; /* Stacks sidebar and content vertically */
            gap: 15px;
        }
        .sidebar {
            width: 100%; /* Sidebar takes full width */
            flex-direction: row; /* Buttons horizontally */
            flex-wrap: wrap;
            justify-content: center;
            padding-right: 0; /* Remove padding */
        }
        .topic-btn {
            width: auto !important; /* Buttons adjust width automatically */
            flex: 1 1 auto;
            margin: 5px !important;
            padding: 10px 15px !important;
            font-size: 14px !important;
        }
    }
    </style>
    """)

if __name__ == "__main__":
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    icon_path = os.path.join(base_dir, "icons", "icon.png")
    demo.launch()
