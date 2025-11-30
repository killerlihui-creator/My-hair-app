import streamlit as st
import google.generativeai as genai

# 配置页面
st.set_page_config(page_title="AI Hairstyle", layout="centered")

# --- 这里填你的 Key ---
GOOGLE_API_KEY = "AIzaSyCL3Zz5lk_SsWBuye6ylkRMgYOmUabaAnU"
# --------------------

genai.configure(api_key=GOOGLE_API_KEY)
model = genai.GenerativeModel('gemini-1.5-flash')

st.title("💇‍♀️ AI 发型设计师")

# 用户输入区
desc = st.text_area("描述你现在的样子和想要的感觉：", "例如：我有方脸，头发细软，想要一个显脸小的短发。")

if st.button("生成发型建议"):
    if not desc:
        st.warning("请先输入描述哦")
    else:
        with st.spinner('AI 设计师正在思考...'):
            try:
                # 让 AI 扮演发型师
                prompt = f"你是一位顶级发型设计师。请根据以下用户描述提供专业的发型建议：{desc}"
                response = model.generate_content(prompt)
                st.markdown(response.text)
            except Exception as e:
                st.error("网络连接稍微有点慢，请重试")
