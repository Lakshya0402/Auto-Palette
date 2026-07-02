import streamlit as st
from utils.css_generator import generate_css
from utils.image_processing import preprocess
from utils.scoring import total_score
from utils.theme_generator import generate
from utils.pallete_extractor import extract_palette

st.set_page_config(
    page_title = "Auto-Palette",
    layout = "wide"
)

st.title("Auto-palette")
st.caption("AI design token generator from images")

uploaded_file = st.file_uploader(
    "Upload an image",
    type = ["jpg","jpeg","png","webp"]
)

if uploaded_file is None:
    st.info("Please uplaod an image.")
    st.stop()

try:
    original_image,resized_image,pixels = preprocess(uploaded_file)
    col1,col2 = st.columns(2)

    with col1:
        st.subheader("Uploaded image")
        st.image(original_image, use_container_width = True)

    with col2:
        st.subheader("Image Processing...")
        st.write("Code is generating...")

    with st.spinner("Extracting document colours..."):
        palette = extract_palette(pixels,n=5)
        theme = generate(palette)
        css_code = generate_css(theme)
        result = total_score(theme,palette)

    st.divider()
    st.subheader("Dominant Palette")

    palette_columns = st.columns(len(palette))

    for index, colour in enumerate(palette):
        with palette_columns[index]:
            st.markdown(
                f"""
                <div style = "
                    background-color: {colour["hex"]};
                    height : 90px;
                    border-radius : 8px;
                    border: 1px solid #ddd;
                "></div>
                <p><b>{colour["hex"]}</b></p>
                <p>{colour["percentage"]}%</p>
                """,
                unsafe_allow_html = True
            )

    st.divider()        
    st.subheader("Generated Theme")
    theme_colums = st.columns(4)

    for index, item in enumerate(theme.items()):
        role, colour = item
        with theme_colums[index % 4]:
            st.markdown(
                f"""
                <div style = "
                    background-color: {colour};
                    height: 80px;
                    border-radius: 8px;
                    border: 1px solid #ddd; 
                "></div>
                <p><b>{role}</b></p>
                <p>{colour}</p>
                """,
                unsafe_allow_html = True
            )

    st.divider()

    st.subheader("Theme Preview")

    st.markdown(
        f"""
        <div style = "
            background: {theme["background"]};
            color: {theme["text"]};
            border: 1px solid {theme["border"]};
            padding: 28px;
            border-radius: 12px;
            ">
            <div style= "
                background: {theme["surface"]};
                border: 1px solid {theme["border"]};
                padding: 24px;
                border-radius: 10px;
            ">
            <h2 style = "margin-top: 0;">
            Auto-Palette Preview</h2>
            <p style = "color: {theme["muted"]};">
            This card uses the generated light theme from your uploaded image.
            </p>
            <button style = "
            background: {theme["primary"]};
            color: white;
            border: none;
            padding: 10px 16px;
            border-radius: 8px;
            font-weight: bold;
            ">
            Primary Button
            </button>
            <span style = "
            color: {theme["accent"]};
            margin-left: 12px;
            font-weight: bold;
            ">
            Accent Label
            </span>
            </div>
            </div>
            """,
            unsafe_allow_html=True      
    )

    st.divider()
    col_css,col_score = st.columns(2)
    with col_css:
            st.subheader("Generated CSS")
            st.code(css_code,language = "css")

            st.download_button(
                label = "Download CSS",
                data = css_code,
                file_name = "Auto_Palette_theme.css",
                mime = "text/css"
            )

    with col_score:
        st.subheader("Palette score")
        st.metric("Overall_score",f"{result["total"]} / 100")

        st.write(f"Readability : {result["readability"]}")
        st.write(f"Diversity : {result["diversity"]}")
        st.write(f"Theme Balance: {result["theme"]}")
        st.write(f"Primary Colour: {result["primary"]}")

        with st.expander("Score details"):
            st.json(result["details"])

except Exception as error:
    st.error("Something went wrong while processing.")
    st.exception(error)            
