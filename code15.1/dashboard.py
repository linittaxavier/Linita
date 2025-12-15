import streamlit as st

st.header("Dash board page")
tab1, tab2 =st.tabs(["tab1","tab2"])

with tab1:
    with st.expander("image"):
        st.image("C:\\python\\streamlit\\imgsamplefile\\tanjiro-kamado-5120x6402-18414.jpg")
with tab2:
    st.video("https://www.youtube.com/watch?v=bUxd3jqCr94")
st.write("")
st.write("")
st.page_link(page="pages/dataviewer.py",label="data viewer")
st.write("")
st.page_link(page="pages/settings.py",label="settings")