import streamlit as st
from datetime import date
import json
import os
import base64

st.set_page_config(page_title="每日打卡", page_icon="✅", layout="wide")

DATA_FILE = "checkin_data.json"

def load_data():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    return {}

def save_data(data):
    with open(DATA_FILE, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

# 加载背景图片
def get_base64_image(image_path):
    with open(image_path, "rb") as f:
        data = f.read()
    return base64.b64encode(data).decode()

if 'page' not in st.session_state:
    st.session_state.page = 'home'

# 获取背景图片
bg_image = get_base64_image("background.png")

# 带背景图的样式
st.markdown(f"""
<style>
    .stApp {{
        background-image: url('data:image/png;base64,{bg_image}');
        background-size: cover;
        background-position: center;
        background-attachment: fixed;
    }}
    #MainMenu {{visibility: hidden;}}
    footer {{visibility: hidden;}}

    .hero-box {
        background: rgba(255, 255, 255, 0.92);
        backdrop-filter: blur(15px);
        border-radius: 30px;
        padding: 60px 50px;
        text-align: center;
        box-shadow: 0 15px 50px rgba(0,0,0,0.2);
        margin: 60px auto;
        max-width: 800px;
        border: 2px solid rgba(255, 255, 255, 0.5);
    }

    .main-title {
        font-size: 3.5em;
        font-weight: 900;
        color: #1A202C;
        margin-bottom: 15px;
        text-shadow: 2px 2px 15px rgba(255,255,255,0.8);
    }

    .subtitle {
        color: #2D3748;
        font-size: 1.2em;
        margin-bottom: 50px;
        font-weight: 500;
    }

    .stButton > button {
        background: rgba(255, 255, 255, 0.9) !important;
        color: #2D3748 !important;
        border: 2px solid rgba(168, 230, 207, 0.4) !important;
        border-radius: 22px !important;
        padding: 25px 35px !important;
        font-size: 1.3em !important;
        font-weight: 700 !important;
        width: 100% !important;
        margin: 12px 0 !important;
        box-shadow: 0 8px 20px rgba(0,0,0,0.12) !important;
        transition: all 0.3s ease !important;
    }

    .stButton > button:hover {
        transform: translateY(-5px) scale(1.02) !important;
        box-shadow: 0 12px 30px rgba(0,0,0,0.2) !important;
        background: rgba(255, 255, 255, 0.98) !important;
        border-color: rgba(168, 230, 207, 0.7) !important;
    }

    .stCheckbox {
        background: white;
        padding: 12px 18px;
        border-radius: 12px;
        margin: 8px 0;
        box-shadow: 0 2px 8px rgba(0,0,0,0.08);
    }
</style>
""", unsafe_allow_html=True)

data = load_data()
today = str(date.today())

if today not in data:
    data[today] = {
        "morning": {"completed": [], "mode": "full"},
        "evening": {"completed": [], "mode": "full"},
        "weight": None,
        "journal": {"done": "", "status": "", "tomorrow": ""}
    }

def show_home():
    st.markdown("""
    <div class="hero-box">
        <div class="main-title">✨ 每日打卡</div>
        <div class="subtitle">No shortcuts, just thoughtful solutions for a better you.</div>
    </div>
    """, unsafe_allow_html=True)

    col1, col2 = st.columns(2)
    with col1:
        if st.button("🌅 早晨 SOP"):
            st.session_state.page = 'morning'
            st.rerun()
        if st.button("⚖️ 体重记录"):
            st.session_state.page = 'weight'
            st.rerun()
    with col2:
        if st.button("🌙 晚间 SOP"):
            st.session_state.page = 'evening'
            st.rerun()
        if st.button("📖 3行日记"):
            st.session_state.page = 'journal'
            st.rerun()

def show_morning():
    if st.button("← 返回"):
        st.session_state.page = 'home'
        st.rerun()

    st.title("🌅 早晨 SOP")
    mode = st.radio("模式", ["完整版", "保底版"], horizontal=True)

    tasks = {
        "M01": {"name": "起床，脚踩地", "baseline": True},
        "M02": {"name": "喝一杯常温水", "baseline": True},
        "M03": {"name": "空腹称重并记录", "baseline": False},
        "M04": {"name": "拉伸（10分钟）", "baseline": False},
        "M05": {"name": "早餐 + 听课程", "baseline": False},
        "M06": {"name": "遛狗（15分钟）", "baseline": True},
        "M07": {"name": "洗漱出门", "baseline": True}
    }

    for tid, info in tasks.items():
        if mode == "保底版" and not info["baseline"]:
            continue
        checked = st.checkbox(info["name"], value=tid in data[today]["morning"]["completed"], key=f"m_{tid}")
        if checked and tid not in data[today]["morning"]["completed"]:
            data[today]["morning"]["completed"].append(tid)
        elif not checked and tid in data[today]["morning"]["completed"]:
            data[today]["morning"]["completed"].remove(tid)
    save_data(data)

def show_evening():
    if st.button("← 返回"):
        st.session_state.page = 'home'
        st.rerun()

    st.title("🌙 晚间 SOP")
    mode = st.radio("模式", ["完整版", "保底版"], horizontal=True)

    tasks = {
        "E01": {"name": "换家居服/运动服", "baseline": True},
        "E02": {"name": "给狗准备晚饭", "baseline": True},
        "E03": {"name": "吃晚饭，不看手机", "baseline": False},
        "E04": {"name": "遛狗（20分钟）", "baseline": True},
        "E05": {"name": "放松块", "baseline": False},
        "E06": {"name": "运动", "baseline": False},
        "E07": {"name": "洗澡", "baseline": True},
        "E08": {"name": "写3行日记", "baseline": False},
        "E09": {"name": "准备明天", "baseline": True},
        "E10": {"name": "躺下，床头读书", "baseline": True}
    }

    for tid, info in tasks.items():
        if mode == "保底版" and not info["baseline"]:
            continue
        checked = st.checkbox(info["name"], value=tid in data[today]["evening"]["completed"], key=f"e_{tid}")
        if checked and tid not in data[today]["evening"]["completed"]:
            data[today]["evening"]["completed"].append(tid)
        elif not checked and tid in data[today]["evening"]["completed"]:
            data[today]["evening"]["completed"].remove(tid)
    save_data(data)

def show_weight():
    if st.button("← 返回"):
        st.session_state.page = 'home'
        st.rerun()

    st.title("⚖️ 体重记录")
    weight = st.number_input("今日体重（斤）", min_value=50.0, max_value=200.0,
                            value=data[today]["weight"] if data[today]["weight"] else 130.0, step=0.1)
    if st.button("保存"):
        data[today]["weight"] = weight
        save_data(data)
        st.success("✅ 已保存")

def show_journal():
    if st.button("← 返回"):
        st.session_state.page = 'home'
        st.rerun()

    st.title("📖 3行日记")
    done = st.text_input("今天做到了", value=data[today]["journal"]["done"])
    status = st.text_input("今天的状态", value=data[today]["journal"]["status"])
    tomorrow = st.text_input("明天最重要的事", value=data[today]["journal"]["tomorrow"])

    if st.button("保存"):
        data[today]["journal"] = {"done": done, "status": status, "tomorrow": tomorrow}
        save_data(data)
        st.success("✅ 已保存")

# 路由
if st.session_state.page == 'home':
    show_home()
elif st.session_state.page == 'morning':
    show_morning()
elif st.session_state.page == 'evening':
    show_evening()
elif st.session_state.page == 'weight':
    show_weight()
elif st.session_state.page == 'journal':
    show_journal()
