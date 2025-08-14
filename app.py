import streamlit as st
from rembg import remove
from PIL import Image
import io

st.set_page_config(page_title="Image Background Remover", page_icon="🖼", layout="centered")
st.title("🖼 Image Background Remover")
st.write("Upload an image (jpg/png). The app returns a PNG with transparent background.")

uploaded_file = st.file_uploader("Upload an image", type=["png", "jpg", "jpeg"])

if uploaded_file is not None:
    # read image bytes
    img_bytes = uploaded_file.read()
    original = Image.open(io.BytesIO(img_bytes)).convert("RGBA")
    st.image(original, caption="Original Image", use_column_width=True)

    if st.button("Remove Background"):
        with st.spinner("Removing background..."):
            try:
                result_bytes = remove(img_bytes)            # rembg expects bytes
                result_img = Image.open(io.BytesIO(result_bytes)).convert("RGBA")
                st.image(result_img, caption="Background Removed", use_column_width=True)

                # prepare download
                buf = io.BytesIO()
                result_img.save(buf, format="PNG")
                byte_im = buf.getvalue()

                st.download_button(
                    label="Download image (PNG)",
                    data=byte_im,
                    file_name="no_bg.png",
                    mime="image/png"
                )
            except Exception as e:
                st.error(f"Processing failed: {e}")
                st.write("If this is a memory or dependency issue, paste the error here.")