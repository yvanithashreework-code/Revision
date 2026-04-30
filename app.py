###-------------IMPORT-------------###

import streamlit as st
import random
import PyPDF2

###-------------EXTRACT TOPICS-------------###

def extract_topic(topic_file):
    details=[]
    with open(topic_file,"rb") as f:
        read=PyPDF2.PdfReader(f)
        for page in read.pages:
            text=page.extract_text()
            if text:
                lines=text.split("\n")
                for line in lines:
                    line.strip()
                    if line:
                        details.append(line)
    return details                    


# print(a)

###-------------EXTRACT DETAILED INFO-------------###

def build_info(info_file,details):
    topic={}
    CT=None
    buffer=[]
    with open(info_file,"rb") as f:
        read=PyPDF2.PdfReader(f)
        for page in read.pages:
            text=page.extract_text()
            if text:
                lines=text.split("\n")
                for line in lines:
                    line.strip()
                    if line in details:
                        if CT and buffer:
                            topic[CT]="\n".join(buffer)
                        CT=line
                        buffer=[] 
                    elif CT:
                        buffer.append(line)


                if CT and buffer:
                    topic[CT]="\n".join(buffer)
    return topic

a=extract_topic("index.pdf")
b=build_info("detailed_topics.pdf",a)
# print(b)

###-------------UI-------------###

st.set_page_config(page_title="VanPre Revision", layout="wide" )

st.title("📘 VanPre Revision")
st.subheader("Your daily Python refresher")

if st.button("🎯 Today's Topic for Revision"):
    c=random.choice(a)
    st.session_state["c"]=c

if "c" in st.session_state:
    st.markdown(
        f"<div style='background-color:#111111;padding:20px;border-radius:10px;'>"
        f"<h2 style='color:#00CED1;'>Today's Topic: {st.session_state['c']}</h2></div>",
        unsafe_allow_html=True
    )
    st.write("Do you remember this topic?")

    col1, col2 = st.columns(2)
    with col1:
        if st.button("✅ Yes, I remember"):
            st.success("Great! Keep going 🚀")

    with col2:
        if st.button("❌ No, show me details"):
            d = b.get(st.session_state["c"], "Sorry, details not found.")
            with st.expander("📖 Topic Details"):
                st.write(d)





