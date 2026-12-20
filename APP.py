import streamlit as st
import tempfile
import base64
from pathlib import Path
from analyzer import process_video


def set_background():
    img_path = Path(__file__).parent / "static" / "1704273575813.jpg"
    if img_path.exists():
        encoded = base64.b64encode(img_path.read_bytes()).decode()
        mime = "image/jpeg"
        st.markdown(
            f"""
            <style>
            .stApp {{
                background-image: url("data:{mime};base64,{encoded}");
                background-size: cover;
                background-position: center;
                background-repeat: no-repeat;
            }}
            </style>
            """,
            unsafe_allow_html=True
        )
    else:
        st.markdown(
            """
            <style>
            .stApp {
                background-color: #ffffff;
            }
            </style>
            """,
            unsafe_allow_html=True
        )
set_background()
# 背景画像設定
st.set_page_config(page_title="top page", page_icon="")

# タイトル
st.title("Motion Analyzer")

# サイドバー
with st.sidebar:
    background_option = st.radio("Background", ["Show", "Hide"])
st.markdown(
    """
    <style>
    .stFileUploader label {
        font-family: 'BestTen', monospace !important;
        font-size: 14px !important;
    }
    .stFileUploader div {
        font-family: 'BestTen', monospace !important;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# file_uploader を通常通り配置
uploaded_file = st.file_uploader("upload", type=["mp4", "mov"])

if uploaded_file:
    with tempfile.NamedTemporaryFile(delete=False, suffix=".mp4") as tmp:
        tmp.write(uploaded_file.read())
        input_path = tmp.name

    progress_container = st.empty()
    progress_text = st.empty()

    def update_progress(progress):
        percent = int(progress * 100)
        progress_container.markdown(
            f"""
            <div style="width: 100%; background-color: #e0e0e0; border-radius: 5px;">
                <div style="width: {percent}%; background-color: #007BFF; height: 20px; border-radius: 5px;"></div>
            </div>
            """,
            unsafe_allow_html=True
        )
        progress_text.markdown(
            f"<p style='text-align:center; color:#007BFF; font-size:18px;'>{t['analyzing'].format(percent=percent)}</p>",
            unsafe_allow_html=True
        )


    output_path = process_video(
        input_path,
        progress_callback=update_progress,
        show_background=(background_option == ["Show", "Hide"][0]),
    )

    progress_container.markdown(
        """
        <div style="width: 100%; background-color: white; height: 20px; border-radius: 5px;"></div>
        """,
        unsafe_allow_html=True
    )
    progress_text.markdown(
        f"<p style='text-align:center; color:white; font-size:20px;'>{"done"}</p>",
        unsafe_allow_html=True
    )

    with open(output_path, "rb") as f:
        video_bytes = f.read()
        st.download_button(
            label="download",
            data=video_bytes,
            file_name="analyzed_ski_video.mp4",
            mime="video/mp4"
        )

