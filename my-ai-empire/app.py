import streamlit as st
from core.orchestrator import route_task

st.set_page_config(page_title="My AI Empire", page_icon="🤖", layout="centered")
st.title("🤖 My AI Empire")
st.caption("Your personal multi-agent workspace — starter version")

st.info("यह पहला starter version है। अभी agents demo responses देते हैं; अगले चरण में हम AI model/API जोड़ेंगे।")

task = st.text_area(
    "Master Agent को अपना काम बताइए",
    placeholder="उदाहरण: भारत में AI के भविष्य पर रिसर्च रिपोर्ट बनाओ",
    height=130,
)

if st.button("काम शुरू करें", type="primary", use_container_width=True):
    if not task.strip():
        st.warning("पहले अपना task लिखें।")
    else:
        with st.spinner("Master Agent सही Agent चुन रहा है..."):
            result = route_task(task)
        st.subheader(f"काम सौंपा गया: {result['agent_name']}")
        st.write(result["response"])
        st.caption("Demo mode: यह अभी वास्तविक internet research, code execution या customer messaging नहीं करता।")
