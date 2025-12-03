import streamlit as st

st.title("🚗 License Plate Recognition System")
st.write("Hello! The app is working.")

st.header("Upload an Image")
uploaded_file = st.file_uploader("Choose an image", type=['jpg', 'jpeg', 'png'])

if uploaded_file is not None:
    st.image(uploaded_file, caption="Uploaded Image", use_column_width=True)
    st.success("Image uploaded successfully!")