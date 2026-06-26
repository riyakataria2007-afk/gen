import streamlit as st
from dotenv import load_dotenv
from langchain_groq import ChatGroq

# Load environment variables
load_dotenv()

# LLM
llm = ChatGroq(
    model="qwen/qwen3-32b",
    reasoning_format="parsed"
)

st.set_page_config(
    page_title="Recipe Analyzer",
    page_icon="🍲",
    layout="wide"
)

st.title("🍲 AI Recipe Analyzer")
st.write("Upload a recipe or paste recipe text to extract details and get dish recommendations.")

# Input method
option = st.radio(
    "Choose Input Method",
    ["Upload Recipe File", "Paste Recipe Text"]
)

recipe = ""

# File Upload
if option == "Upload Recipe File":
    uploaded_file = st.file_uploader(
        "Upload .txt Recipe File",
        type=["txt"]
    )

    if uploaded_file:
        recipe = uploaded_file.read().decode("utf-8")

# Text Input
else:
    recipe = st.text_area(
        "Paste Recipe Here",
        height=250
    )

# Analyze Button
if st.button("Analyze Recipe", type="primary"):

    if not recipe.strip():
        st.warning("Please provide a recipe first.")
        st.stop()

    with st.spinner("Analyzing Recipe..."):

        extraction_prompt = f"""
        Extract the following information from the recipe:

        1. Ingredients
        2. Instructions
        3. Cooking Time
        4. Serving Size

        Recipe:
        {recipe}
        """

        extracted_text = llm.invoke(extraction_prompt).content

        recommendation_prompt = f"""
        Based on the extracted information from the recipe,
        provide a recommendation for a similar dish that can
        be made with the same ingredients.

        Consider the cooking time and serving size as well.

        Extracted Information:
        {extracted_text}
        """

        recommendation = llm.invoke(
            recommendation_prompt
        ).content

    st.success("Analysis Complete!")

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("📋 Extracted Information")
        st.markdown(extracted_text)

    with col2:
        st.subheader("🍽 Similar Dish Recommendation")
        st.markdown(recommendation)

    st.subheader("📖 Original Recipe")
    st.text_area(
        "",
        value=recipe,
        height=200,
        disabled=True
    )