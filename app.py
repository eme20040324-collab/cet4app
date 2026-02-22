import streamlit as st
import pandas as pd
import random

# --- 1. 初始配置与数据 ---
st.set_page_config(page_title="CET-4 极速通关宝", page_icon="🎓", layout="wide")

# 内置高频词库 (示例100词的一部分，可自行通过Excel导入更多)
if 'word_db' not in st.session_state:
    st.session_state.word_db = [
        {"word": "abandon", "phonetic": "/ə'bændən/", "definition": "vt. 放弃，遗弃", "example": "Never abandon hope."},
        {"word": "acknowledge", "phonetic": "/ək'nɒlɪdʒ/", "definition": "vt. 承认；致谢", "example": "He acknowledged his mistake."},
        {"word": "acquire", "phonetic": "/ə'kwaɪə/", "definition": "vt. 获得；学到", "example": "Acquire new skills every day."},
        {"word": "adapt", "phonetic": "/ə'dæpt/", "definition": "vi. 适应 vt. 修改", "example": "Adapt to the new environment."},
        {"word": "budget", "phonetic": "/'bʌdʒɪt/", "definition": "n. 预算 v. 编预算", "example": "A tight budget for the project."},
        {"word": "candidate", "phonetic": "/'kændɪdeɪt/", "definition": "n. 候选人；投考者", "example": "A promising candidate."},
        {"word": "delivery", "phonetic": "/dɪ'lɪvəri/", "definition": "n. 投递；交付", "example": "Express delivery service."},
        {"word": "eliminate", "phonetic": "/ɪ'lɪmɪneɪt/", "definition": "vt. 消除，排除", "example": "Eliminate the possibility of error."},
        {"word": "flexible", "phonetic": "/'fleksəbl/", "definition": "adj. 灵活的；易弯曲的", "example": "Flexible working hours."},
        {"word": "guarantee", "phonetic": "/ˌɡærən'tiː/", "definition": "n./v. 保证；担保", "example": "Quality is guaranteed."},
        {"word": "horizon", "phonetic": "/hə'raɪzn/", "definition": "n. 地平线；眼界", "example": "Broaden your horizons."},
        {"word": "identify", "phonetic": "/aɪ'dentɪfaɪ/", "definition": "vt. 认出，识别", "example": "Identify the main problem."},
        {"word": "justify", "phonetic": "/'dʒʌstɪfaɪ/", "definition": "vt. 证明...是正当的", "example": "You can't justify your behavior."},
        {"word": "maintain", "phonetic": "/meɪn'teɪn/", "definition": "vt. 维持；维修", "example": "Maintain a good relationship."},
        {"word": "obvious", "phonetic": "/'ɒbviəs/", "definition": "adj. 明显的", "example": "It is obvious that he is lying."},
        {"word": "participate", "phonetic": "/pɑː'tɪsɪpeɪt/", "definition": "vi. 参与，参加", "example": "Participate in the discussion."},
        {"word": "qualify", "phonetic": "/'kwɒlɪfaɪ/", "definition": "v. (使)胜任；(使)具有资格", "example": "Qualify for the final exam."},
        {"word": "release", "phonetic": "/rɪ'liːs/", "definition": "vt./n. 释放；发布", "example": "Release the new version."},
        {"word": "sensitive", "phonetic": "/'sensətɪv/", "definition": "adj. 敏感的", "example": "She is sensitive to criticism."},
        {"word": "ultimate", "phonetic": "/'ʌltɪmət/", "definition": "adj. 最终的；极限的", "example": "The ultimate goal of our team."}
        # ... (此处可以继续添加至4500词)
    ]

# 初始化进度
if 'score' not in st.session_state: st.session_state.score = 0
if 'current_idx' not in st.session_state: st.session_state.current_idx = 0

# --- 2. 侧边栏导航 ---
st.sidebar.title("🚀 四级通关神器")
menu = st.sidebar.selectbox("选择学习板块", 
    ["🏠 学习主页", "📑 核心词汇背诵", "✍️ 单词默写自测", "📝 写作万能模版", "🎧 听力提分技巧"])

# --- 3. 各板块内容 ---

# 🏠 主页
if menu == "🏠 学习主页":
    st.title("欢迎使用 CET-4 学习系统")
    st.write("距离考试越来越近，坚持每天打卡是过级的唯一捷径！")
    
    col1, col2, col3 = st.columns(3)
    col1.metric("词库总量", f"{len(st.session_state.word_db)} 词")
    col2.metric("当前得分", f"{st.session_state.score}")
    col3.metric("推荐指数", "⭐⭐⭐⭐⭐")
    
    st.image("https://images.unsplash.com/photo-1456513080510-7bf3a84b82f8?ixlib=rb-1.2.1&auto=format&fit=crop&w=1000&q=80", caption="Keep Studying")

# 📑 单词背诵
elif menu == "📑 核心词汇背诵":
    st.header("词汇卡片")
    word_obj = st.session_state.word_db[st.session_state.current_idx]
    
    with st.container():
        st.markdown(f"""
        <div style="padding:30px; border-radius:15px; background-color:#f0f2f6; border:2px solid #4CAF50; text-align:center">
            <h1 style="color:#2E4053;">{word_obj['word']}</h1>
            <p style="font-size:20px; color:#5D6D7E;">{word_obj['phonetic']}</p>
        </div>
        """, unsafe_allow_html=True)
        
        show_def = st.button("查看中文释义")
        if show_def:
            st.success(f"**释义：** {word_obj['definition']}")
            st.info(f"**例句：** {word_obj['example']}")
            
    if st.button("下一个 (Next Word)"):
        st.session_state.current_idx = (st.session_state.current_idx + 1) % len(st.session_state.word_db)
        st.rerun()

# ✍️ 单词自测
elif menu == "✍️ 单词默写自测":
    st.header("中译英挑战")
    word_obj = st.session_state.word_db[st.session_state.current_idx]
    
    st.subheader(f"中文含义：{word_obj['definition']}")
    user_input = st.text_input("请拼写该单词", key="quiz_input")
    
    if st.button("提交答案"):
        if user_input.strip().lower() == word_obj['word'].lower():
            st.balloons()
            st.success("完全正确！积分 +10")
            st.session_state.score += 10
            st.session_state.current_idx = (st.session_state.current_idx + 1) % len(st.session_state.word_db)
        else:
            st.error(f"记错了哦，正确拼写是：{word_obj['word']}")

# 📝 写作模版
elif menu == "📝 写作万能模版":
    st.header("写作高分结构")
    category = st.selectbox("选择作文类型", ["现象解释型", "对比选择型", "书信类"])
    
    if category == "现象解释型":
        st.code("""
1. 开头：Recently, the issue of [现象] has been brought into focus.
2. 论证：There are several reasons accounting for this. First... Second...
3. 结论：In summary, we should take effective measures to...
        """, language="markdown")
    elif category == "对比选择型":
        st.code("""
1. 开头：When it comes to [主题], people hold different views.
2. 观点A：Some people believe that...
3. 观点B：Others argue that...
4. 结论：As far as I am concerned, I prefer the former/latter.
        """, language="markdown")

# 🎧 听力技巧
elif menu == "🎧 听力提分技巧":
    st.header("四级听力必杀技")
    st.markdown("""
    - **1. 预读选项：** 听音前快速扫视选项，圈出关键词（名词、动词）。
    - **2. 听到什么选什么：** 四级听力（特别是短新闻和长对话）重合率非常高。
    - **3. 结尾原则：** 很多问题的答案往往出现在对话的最后两句。
    - **4. 关键词转折：** 注意 But, However, Because 等词后面的内容。
    """)
    st.video("https://www.youtube.com/watch?v=dQw4w9WgXcQ") # 此处可替换为真实的教学视频链接

# --- 4. 页脚 ---
st.sidebar.markdown("---")
st.sidebar.info("💡 坚持就是胜利！祝你一次过四级！")