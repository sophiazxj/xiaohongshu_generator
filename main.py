import streamlit as st
from utils import generate_xiaohongshu

st.header("爆款小红书AI写作助手✍️")
with st.sidebar:
    user_api_key = st.text_input("请输入您的DEEPSEEK_API_KEY：", type="password")
    st.markdown("[获取DEEPSEEK_API_KEY](https://platform.deepseek.com/usage)")

theme = st.text_input("主题")
submit = st.button("开始写作")

if submit and not user_api_key:
    st.info("请输入您的API Key！")
    st.stop()
if submit and not theme:
    st.info("请输入主题")
    st.stop()
if submit:
    with st.spinner("AI正在思考，请稍等..."):
        result = generate_xiaohongshu(theme, user_api_key)
    st.divider()
    clm1, clm2 = st.columns([1,2], divider= True)
    with clm1:
        st.markdown("#### 小红书标题1:")
        st.write(result.titles[0])
        st.markdown("#### 小红书标题2:")
        st.write(result.titles[1])
        st.markdown("#### 小红书标题3:")
        st.write(result.titles[2])
        st.markdown("#### 小红书标题4:")
        st.write(result.titles[3])
        st.markdown("#### 小红书标题5:")
        st.write(result.titles[3])
    with clm2:
        st.write(result.content)