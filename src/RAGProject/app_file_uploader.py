import time

import streamlit as st

from knowledge_base import KnowledgeBaseService

"""
streamlit:当web页面元素发生变化，则代码重新执行一遍
"""

st.title("文件上传")

upload_file = st.file_uploader(
    "请上传文件",
    type=["txt", "pdf", "docx"],
    accept_multiple_files=False,
    key="file_uploader"
)

# if "counter" not in st.session_state:
#     st.session_state["counter"] = 0

if "service" not in st.session_state:
    st.session_state["service"] = KnowledgeBaseService()
count = 0
if upload_file is not None:
    file_name = upload_file.name
    file_type = upload_file.type
    file_size = upload_file.size / 1024  #KB


    st.subheader(f"文件名：{file_name}")
    st.write(f"格式：{file_type} |大小：{file_size:.2f}KB")

    text = upload_file.getvalue().decode("utf-8")

    with st.spinner("正在上传..."):
        time.sleep(1)
        st.session_state["service"].upload_by_str(text, file_name)

    # st.session_state["counter"] += 1.