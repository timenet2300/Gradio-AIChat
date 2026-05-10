import gradio as gr
from google import genai
from datetime import datetime

# ============================================================
# 核心函式：AI 趨勢對話處理
# ============================================================
def ai_trending_chat(user_input, history, api_key):
    if history is None:
        history = []
    if not api_key:
        history.append({"role": "assistant", "content": "請輸入您的 API Key 以解鎖 AI 趨勢分析。"})
        return history, ""
    try:
        client = genai.Client(api_key=api_key)
        today_str = datetime.now().strftime("%Y年%m月%d日 %A")
        system_instruction = (
            f"今天是 {today_str}。\n"
            "你是一位專業的《AI TRENDING》趨勢分析師。你的核心任務是解析最新的人工智慧發展、"
            "科技趨勢、數位轉型與未來預測。回覆需具專業深度、數據支持與前瞻視角。"
        )
        response = client.models.generate_content(
            model='gemini-3-flash-preview', 
            contents=user_input,
            config={
                'system_instruction': system_instruction,
                'temperature': 0.7
            }
        )
        history.append({"role": "user", "content": user_input})
        history.append({"role": "assistant", "content": response.text})
        return history, ""
    except Exception as e:
        history.append({"role": "assistant", "content": f"❌ 趨勢分析錯誤：{str(e)}"})
        return history, ""


# ============================================================
# 自訂 CSS：(多種元件加上彩色效果)
# ============================================================
custom_css = """
/* 隱藏 footer */
footer {visibility: hidden}

/* 標題區塊樣式（原本就有） */
.title-box {
    text-align: center;
    padding: 30px;
    background: linear-gradient(135deg, #0a0f1e, #0d1b2a);
    color: #ffffff;
    border-radius: 15px;
    margin-bottom: 25px;
    border: 2px solid #4a9eff;
    box-shadow: 0 0 20px rgba(74, 158, 255, 0.3);
}

/* 聊天機器人整體外框 + 彩色漸層邊框 */
.gr-chatbot {
    border: 2px solid transparent;
    border-image: linear-gradient(120deg, #4a9eff, #aa4eff, #ff4e9e);
    border-image-slice: 1;
    border-radius: 16px;
    background-color: #fefefe;
}

/* 使用者訊息氣泡（右側）背景改為淡藍色 */
.message-wrap.user .message {
    background: linear-gradient(135deg, #4a9eff, #6b4eff) !important;
    color: white !important;
    border-radius: 20px 20px 5px 20px !important;
}

/* 助理訊息氣泡（左側）背景改為淡紫色 */
.message-wrap.bot .message {
    background: linear-gradient(135deg, #f0f2ff, #e9e4ff) !important;
    color: #1a1a2e !important;
    border-radius: 20px 20px 20px 5px !important;
    border-left: 5px solid #aa4eff;
}

/* 文字輸入框：彩色邊框與焦點發光 */
.gr-textbox input, .gr-textbox textarea {
    border: 2px solid #4a9eff !important;
    border-radius: 12px !important;
    transition: all 0.3s ease;
}
.gr-textbox input:focus, .gr-textbox textarea:focus {
    border-color: #ff4e9e !important;
    box-shadow: 0 0 12px rgba(255, 78, 158, 0.6) !important;
    outline: none;
}

/* 主要按鈕（獲取趨勢洞察）：彩虹漸層 */
.submit-btn {
    background: linear-gradient(90deg, #4a9eff, #aa4eff, #ff4e9e) !important;
    border: none !important;
    color: white !important;
    font-weight: bold !important;
    border-radius: 40px !important;
    padding: 10px 20px !important;
    transition: transform 0.2s;
}
.submit-btn:hover {
    transform: scale(1.02);
    box-shadow: 0 0 15px rgba(170, 78, 255, 0.8);
}

/* 清除紀錄按鈕：彩色邊框 + 透明背景 */
.gr-button.secondary {
    background: transparent !important;
    border: 2px solid #ff4e9e !important;
    color: #ff4e9e !important;
    border-radius: 40px !important;
    transition: 0.2s;
}
.gr-button.secondary:hover {
    background: #ff4e9e !important;
    color: white !important;
}

/* API Key 輸入框標籤顏色 */
label {
    color: #4a9eff !important;
    font-weight: 600;
}

/* 聊天機器人標籤 (label) 彩色 */
.gr-chatbot label {
    color: #aa4eff !important;
    font-size: 1.1rem;
}

/* 整體背景輕微漸層 */
.gradio-container {
    background: linear-gradient(145deg, #f5f7ff, #ffffff);
}
"""

# ============================================================
# 建立 Gradio 介面 (AI TRENDING) - 使用擴充 CSS
# ============================================================
with gr.Blocks(css=custom_css, theme=gr.themes.Soft()) as demo:
    gr.HTML("""
        <div class="title-box">
            <h1 style="color: white; margin: 0; letter-spacing: 4px; font-family: 'Times New Roman', serif;">AI TRENDING</h1>
            <p style="color: #ccc; margin: 10px 0 0 0; text-transform: uppercase; font-size: 0.9rem;">
                解碼未來科技 | 引領數位浪潮
            </p>
        </div>
    """)

    chatbot = gr.Chatbot(
        label="✨ AI TRENDING 趨勢對話區 ✨", 
        height=550,
        show_label=True
    )
    
    with gr.Column():
        msg = gr.Textbox(
            label="💡 提問 AI 趨勢", 
            placeholder="例如：2026 年生成式 AI 的下一波突破是什麼？", 
            lines=2,
            container=True
        )
        submit_btn = gr.Button("🚀 獲取趨勢洞察", variant="primary", elem_classes="submit-btn")
    
    with gr.Row():
        api_key_input = gr.Textbox(
            label="🔑 API Key（Gemini）", 
            placeholder="請輸入您的 Gemini API Key...", 
            type="password",
            scale=2
        )
        clear_btn = gr.Button("🗑️ 清除對話紀錄", scale=1, variant="secondary")

    # 事件綁定
    msg.submit(ai_trending_chat, [msg, chatbot, api_key_input], [chatbot, msg])
    submit_btn.click(ai_trending_chat, [msg, chatbot, api_key_input], [chatbot, msg])
    clear_btn.click(lambda: [], None, chatbot)

if __name__ == "__main__":
    demo.launch(share=False)