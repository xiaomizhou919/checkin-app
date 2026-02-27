import streamlit as st
from datetime import date, datetime
import json
import os
import base64
from PIL import Image

st.set_page_config(page_title="每日打卡", page_icon="✅", layout="wide")

DATA_FILE = "checkin_data.json"
CONFIG_FILE = "config.json"

def load_data():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    return {}

def save_data(data):
    with open(DATA_FILE, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

def load_config():
    if os.path.exists(CONFIG_FILE):
        with open(CONFIG_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    return {
        "title": "✨ 每日打卡",
        "subtitle": "No shortcuts, just thoughtful solutions for a better you.",
        "background_image": None,
        "theme_color": "#A8E6CF",
        "use_custom_bg": False
    }

def save_config(config):
    with open(CONFIG_FILE, 'w', encoding='utf-8') as f:
        json.dump(config, f, ensure_ascii=False, indent=2)

def get_base64_image(image_path):
    if not os.path.exists(image_path):
        return None
    with open(image_path, "rb") as f:
        data = f.read()
    return base64.b64encode(data).decode()

if 'page' not in st.session_state:
    st.session_state.page = 'home'

# 加载配置
config = load_config()

# 动态生成样式
bg_style = ""
if config.get("use_custom_bg") and config.get("background_image"):
    bg_image = get_base64_image(config["background_image"])
    if bg_image:
        bg_style = f"""
        background-image: url('data:image/png;base64,{bg_image}');
        background-size: cover;
        background-position: center;
        background-attachment: fixed;
        """
else:
    bg_style = "background: linear-gradient(180deg, #FFF5F0 0%, #E8F5E9 40%, #B2EBF2 100%);"

theme_color = config.get("theme_color", "#A8E6CF")

st.markdown(f"""
<style>
    .stApp {{
        {bg_style}
    }}
    #MainMenu {{visibility: hidden;}}
    footer {{visibility: hidden;}}

    .hero-box {{
        background: rgba(255, 255, 255, 0.93);
        backdrop-filter: blur(15px);
        border-radius: 30px;
        padding: 50px 60px;
        text-align: center;
        box-shadow: 0 15px 50px rgba(0,0,0,0.2);
        margin: 50px auto 30px auto;
        max-width: 1400px;
        border: 2px solid rgba(255, 255, 255, 0.5);
    }}

    .main-title {{
        font-size: 3em;
        font-weight: 900;
        color: #1A202C;
        margin-bottom: 12px;
        text-shadow: 2px 2px 15px rgba(255,255,255,0.8);
    }}

    .subtitle {{
        color: #2D3748;
        font-size: 1.1em;
        margin-bottom: 40px;
        font-weight: 500;
    }}

    .stButton > button {{
        background: rgba(255, 255, 255, 0.9) !important;
        color: #2D3748 !important;
        border: 2px solid {theme_color}40 !important;
        border-radius: 20px !important;
        padding: 35px 20px !important;
        font-size: 1.2em !important;
        font-weight: 700 !important;
        width: 100% !important;
        margin: 8px 0 !important;
        box-shadow: 0 8px 20px rgba(0,0,0,0.12) !important;
        transition: all 0.3s ease !important;
        height: 140px !important;
    }}

    .stButton > button:hover {{
        transform: translateY(-5px) scale(1.02) !important;
        box-shadow: 0 12px 30px rgba(0,0,0,0.2) !important;
        background: rgba(255, 255, 255, 0.98) !important;
        border-color: {theme_color} !important;
    }}

    .stCheckbox {{
        background: white;
        padding: 12px 18px;
        border-radius: 12px;
        margin: 8px 0;
        box-shadow: 0 2px 8px rgba(0,0,0,0.08);
    }}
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

# ==================== 主页 ====================
def show_home():
    st.markdown(f"""
    <div class="hero-box">
        <div class="main-title">{config['title']}</div>
        <div class="subtitle">{config['subtitle']}</div>
    </div>
    """, unsafe_allow_html=True)

    col1, col2 = st.columns(2)
    with col1:
        if st.button("📋 打卡记录"):
            st.session_state.page = 'checkin_menu'
            st.rerun()
    with col2:
        if st.button("⚙️ 管理员"):
            st.session_state.page = 'admin'
            st.rerun()

# ==================== 打卡记录菜单 ====================
def show_checkin_menu():
    if st.button("← 返回主页"):
        st.session_state.page = 'home'
        st.rerun()

    st.markdown(f"""
    <div class="hero-box">
        <div class="main-title">📋 打卡记录</div>
        <div class="subtitle">选择你要记录的内容</div>
    </div>
    """, unsafe_allow_html=True)

    col1, col2, col3, col4 = st.columns(4)
    with col1:
        if st.button("🌅 早晨 SOP"):
            st.session_state.page = 'morning'
            st.rerun()
    with col2:
        if st.button("🌙 晚间 SOP"):
            st.session_state.page = 'evening'
            st.rerun()
    with col3:
        if st.button("⚖️ 体重记录"):
            st.session_state.page = 'weight'
            st.rerun()
    with col4:
        if st.button("📖 3行日记"):
            st.session_state.page = 'journal'
            st.rerun()

    st.markdown("<br><br>", unsafe_allow_html=True)

    # 历史记录按钮
    if st.button("📊 查看历史记录", key="history_btn"):
        st.session_state.page = 'history'
        st.rerun()

# ==================== 早晨 SOP ====================
def show_morning():
    if st.button("← 返回"):
        st.session_state.page = 'checkin_menu'
        st.rerun()

    st.title("🌅 早晨 SOP (07:00 - 08:30)")

    # 实时计算完成数
    completed = len(data[today]["morning"]["completed"])

    col_mode, col_stat = st.columns([3, 1])
    with col_mode:
        mode = st.radio("模式", ["完整版", "保底版"], horizontal=True, key="morning_mode_radio")
    with col_stat:
        st.metric("已完成", f"{completed}/7 项")

    st.markdown("---")

    tasks = {
        "M01": {"name": "起床，脚踩地", "baseline": True},
        "M02": {"name": "喝一杯常温水", "baseline": True},
        "M03": {"name": "空腹称重并记录", "baseline": False},
        "M04": {"name": "拉伸（10分钟）", "baseline": False},
        "M05": {"name": "早餐 + 听课程", "baseline": False},
        "M06": {"name": "遛狗（15分钟）", "baseline": True},
        "M07": {"name": "洗漱出门", "baseline": True}
    }

    # 分两栏显示任务
    task_list = [(tid, info) for tid, info in tasks.items() if mode == "完整版" or info["baseline"]]
    mid = (len(task_list) + 1) // 2

    col_left, col_right = st.columns(2)

    with col_left:
        for tid, info in task_list[:mid]:
            checked = st.checkbox(info["name"], value=tid in data[today]["morning"]["completed"], key=f"m_{tid}")
            if checked and tid not in data[today]["morning"]["completed"]:
                data[today]["morning"]["completed"].append(tid)
                save_data(data)
                st.rerun()  # 立即刷新
            elif not checked and tid in data[today]["morning"]["completed"]:
                data[today]["morning"]["completed"].remove(tid)
                save_data(data)
                st.rerun()  # 立即刷新

    with col_right:
        for tid, info in task_list[mid:]:
            checked = st.checkbox(info["name"], value=tid in data[today]["morning"]["completed"], key=f"m_{tid}")
            if checked and tid not in data[today]["morning"]["completed"]:
                data[today]["morning"]["completed"].append(tid)
                save_data(data)
                st.rerun()  # 立即刷新
            elif not checked and tid in data[today]["morning"]["completed"]:
                data[today]["morning"]["completed"].remove(tid)
                save_data(data)
                st.rerun()  # 立即刷新

# ==================== 晚间 SOP ====================
def show_evening():
    if st.button("← 返回"):
        st.session_state.page = 'checkin_menu'
        st.rerun()

    st.title("🌙 晚间 SOP (19:00 - 23:00)")

    # 实时计算完成数
    completed = len(data[today]["evening"]["completed"])

    col_mode, col_stat = st.columns([3, 1])
    with col_mode:
        mode = st.radio("模式", ["完整版", "保底版"], horizontal=True, key="evening_mode_radio")
    with col_stat:
        st.metric("已完成", f"{completed}/10 项")

    st.markdown("---")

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

    # 分两栏显示任务
    task_list = [(tid, info) for tid, info in tasks.items() if mode == "完整版" or info["baseline"]]
    mid = (len(task_list) + 1) // 2

    col_left, col_right = st.columns(2)

    with col_left:
        for tid, info in task_list[:mid]:
            checked = st.checkbox(info["name"], value=tid in data[today]["evening"]["completed"], key=f"e_{tid}")
            if checked and tid not in data[today]["evening"]["completed"]:
                data[today]["evening"]["completed"].append(tid)
                save_data(data)
                st.rerun()
            elif not checked and tid in data[today]["evening"]["completed"]:
                data[today]["evening"]["completed"].remove(tid)
                save_data(data)
                st.rerun()

    with col_right:
        for tid, info in task_list[mid:]:
            checked = st.checkbox(info["name"], value=tid in data[today]["evening"]["completed"], key=f"e_{tid}")
            if checked and tid not in data[today]["evening"]["completed"]:
                data[today]["evening"]["completed"].append(tid)
                save_data(data)
                st.rerun()
            elif not checked and tid in data[today]["evening"]["completed"]:
                data[today]["evening"]["completed"].remove(tid)
                save_data(data)
                st.rerun()

# ==================== 体重记录 ====================
def show_weight():
    if st.button("← 返回"):
        st.session_state.page = 'checkin_menu'
        st.rerun()

    st.title("⚖️ 体重记录")

    col1, col2, col3 = st.columns([2, 2, 2])

    with col1:
        st.subheader("今日录入")
        weight = st.number_input("今日体重（斤）", min_value=50.0, max_value=200.0,
                                value=data[today]["weight"] if data[today]["weight"] else 130.0, step=0.1)
        if st.button("💾 保存体重", type="primary"):
            data[today]["weight"] = weight
            save_data(data)
            st.success("✅ 已保存")

        if data[today]["weight"]:
            current = data[today]["weight"]
            if current <= 126:
                st.success("🎉 已达第一阶段目标！")
            elif current <= 130:
                st.info(f"📈 距第一阶段还差 {current - 126:.1f} 斤")

    with col2:
        st.subheader("📅 阶段目标")
        goals = [
            {"date": "2026-02-27", "target": 130, "stage": "起点"},
            {"date": "2026-03-31", "target": 126, "stage": "第一阶段"},
            {"date": "2026-04-30", "target": 122, "stage": "第二阶段"},
            {"date": "2026-05-31", "target": 118, "stage": "第三阶段"},
            {"date": "2026-06-30", "target": 110, "stage": "第四阶段"}
        ]
        for goal in goals:
            st.markdown(f"**{goal['stage']}**: `{goal['date']}` → `{goal['target']}斤`")

    with col3:
        st.subheader("💡 减重小贴士")
        st.info("**健康减重建议**\n\n✅ 每周减重0.5-1斤为宜\n\n✅ 保持规律作息\n\n✅ 适量运动\n\n✅ 均衡饮食")

# ==================== 日记 ====================
def show_journal():
    if st.button("← 返回"):
        st.session_state.page = 'checkin_menu'
        st.rerun()

    st.title("📖 3行日记")

    col_left, col_right = st.columns([2, 1])

    with col_left:
        done = st.text_input("✅ 今天做到了", value=data[today]["journal"]["done"], placeholder="例如：完成了早起和遛狗")
        status = st.text_input("💭 今天的状态", value=data[today]["journal"]["status"], placeholder="例如：状态不错，精力充沛")
        tomorrow = st.text_input("🎯 明天最重要的事", value=data[today]["journal"]["tomorrow"], placeholder="例如：推进AI项目")

        if st.button("💾 保存日记", type="primary"):
            data[today]["journal"] = {"done": done, "status": status, "tomorrow": tomorrow}
            save_data(data)
            st.success("✅ 日记已保存")

    with col_right:
        st.info("**💡 写日记小贴士**\n\n今天做到了：记录你的成就\n\n今天的状态：感受今天的情绪\n\n明天最重要的事：设定明确目标")

# ==================== 历史记录 ====================
def show_history():
    if st.button("← 返回"):
        st.session_state.page = 'checkin_menu'
        st.rerun()

    st.title("📊 历史记录")

    if not data or len(data) == 0:
        st.info("暂无打卡记录")
        return

    # 按日期倒序排列
    dates = sorted(data.keys(), reverse=True)

    st.subheader(f"共 {len(dates)} 天记录")
    st.markdown("---")

    for day in dates:
        day_data = data[day]

        with st.expander(f"📅 {day}", expanded=(day == today)):
            col1, col2, col3 = st.columns(3)

            with col1:
                st.write("**🌅 早晨 SOP**")
                morning_count = len(day_data["morning"]["completed"])
                st.metric("完成", f"{morning_count}/7 项")
                if morning_count > 0:
                    st.write("已完成：", ", ".join(day_data["morning"]["completed"]))

            with col2:
                st.write("**🌙 晚间 SOP**")
                evening_count = len(day_data["evening"]["completed"])
                st.metric("完成", f"{evening_count}/10 项")
                if evening_count > 0:
                    st.write("已完成：", ", ".join(day_data["evening"]["completed"]))

            with col3:
                st.write("**⚖️ 体重**")
                if day_data["weight"]:
                    st.metric("体重", f"{day_data['weight']} 斤")
                else:
                    st.write("未记录")

            if day_data["journal"]["done"]:
                st.markdown("---")
                st.write("**📖 日记**")
                st.write(f"✅ {day_data['journal']['done']}")
                st.write(f"💭 {day_data['journal']['status']}")
                st.write(f"🎯 {day_data['journal']['tomorrow']}")

# ==================== 管理员界面 ====================
def show_admin():
    if st.button("← 返回主页"):
        st.session_state.page = 'home'
        st.rerun()

    st.title("⚙️ 管理员设置")

    st.markdown("---")

    # 标题设置
    st.subheader("📝 标题设置")
    new_title = st.text_input("主标题", value=config["title"])
    new_subtitle = st.text_input("副标题", value=config["subtitle"])

    st.markdown("---")

    # 主题色设置
    st.subheader("🎨 主题色")
    new_color = st.color_picker("选择主题色", value=config["theme_color"])

    st.markdown("---")

    # 背景图设置
    st.subheader("🖼️ 背景图设置")

    use_bg = st.checkbox("使用自定义背景图", value=config.get("use_custom_bg", False))

    if use_bg:
        uploaded_file = st.file_uploader("上传背景图片", type=["png", "jpg", "jpeg"])

        if uploaded_file:
            # 保存上传的图片
            img = Image.open(uploaded_file)
            img.save("custom_background.png")
            st.success("✅ 图片上传成功")
            st.image(img, caption="当前背景图", use_container_width=True)

        # 显示当前背景
        elif config.get("background_image") and os.path.exists(config["background_image"]):
            st.image(config["background_image"], caption="当前背景图", use_container_width=True)

    st.markdown("---")

    # 保存按钮
    if st.button("💾 保存所有设置", type="primary"):
        config["title"] = new_title
        config["subtitle"] = new_subtitle
        config["theme_color"] = new_color
        config["use_custom_bg"] = use_bg

        if use_bg and os.path.exists("custom_background.png"):
            config["background_image"] = "custom_background.png"

        save_config(config)
        st.success("✅ 设置已保存！刷新页面生效。")
        st.info("按 Command + R 刷新页面查看效果")

# ==================== 路由 ====================
if st.session_state.page == 'home':
    show_home()
elif st.session_state.page == 'checkin_menu':
    show_checkin_menu()
elif st.session_state.page == 'morning':
    show_morning()
elif st.session_state.page == 'evening':
    show_evening()
elif st.session_state.page == 'weight':
    show_weight()
elif st.session_state.page == 'journal':
    show_journal()
elif st.session_state.page == 'history':
    show_history()
elif st.session_state.page == 'admin':
    show_admin()
