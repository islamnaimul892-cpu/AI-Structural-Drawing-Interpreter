import streamlit as st
from api_calling import content_generator
from PIL import Image

st.title("AI Structural Drawing Interpreter")
st.markdown("Upload structural drawings for AI-based engineering interpretation.")
st.divider()

with st.sidebar:
    st.header("Drawings")
    images = st.file_uploader(
        "Upload a structural drawing and click Analyze.",
        type = ['jpg','jpeg','png'],
        accept_multiple_files = True
    
    )
    pil_images = []

    for img in images:
        pil_img = Image.open(img)
        pil_images.append(pil_img)

    if images:
            col = st.columns(len(images))
            st.subheader("Uploaded Drawing")
            for i,img in enumerate(images):
                with col[i]:
                    st.image(img)

    
    pressed = st.button("Analyze Drawing",type = "primary")

if pressed:
    if not images:
        st.error("You must upload at least 1 image")
        
    if images :
        with st.container(border = True):
            st.subheader("Engineering Analysis")
            with st.spinner("Analyze Drawing...."):
                generated_content = content_generator(pil_images)
                st.markdown(generated_content)
