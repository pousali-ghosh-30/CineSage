import os

import streamlit as st
from dotenv import load_dotenv
from pydantic import BaseModel, Field
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from langchain_core.prompts import PromptTemplate


load_dotenv()

st.set_page_config(page_title="CineSage AI", page_icon="🎬")
st.title("🎬 CineSage AI")
st.caption("Extract movie information")

api_key = os.getenv("GOOGLE_API_KEY")
model_name = os.getenv("GEMINI_MODEL", "gemini-3.1-flash-lite")

if not api_key:
    st.error("Add GOOGLE_API_KEY to your .env file.")
    st.stop()

llm = ChatGoogleGenerativeAI(
    model=model_name,
    google_api_key=api_key,
    temperature=0.3,
)


class MovieInfo(BaseModel):
    title: str = Field(description="Movie title")
    release_year: str = Field(description="Year, or Unknown")
    director: str = Field(description="Director, or Unknown")
    cast: list[str] = Field(description="Main cast")
    genre: list[str] = Field(description="Genres")
    runtime: str = Field(description="Runtime, or Unknown")
    rating: str = Field(description="Rating if provided, otherwise Unknown")
    summary: str = Field(description="Short summary")


movie_text = st.text_area(
    "Paste a movie description or notes:",
    placeholder="Paste a paragraph with movie details here...",
)

if st.button("Extract details", type="primary"):
    if not movie_text.strip():
        st.warning("Paste some text first.")
    else:
        try:
            structured_llm = llm.with_structured_output(MovieInfo)
            template = PromptTemplate.from_template(
                "Extract movie facts from the text. Do not invent missing facts. "
                "Use Unknown for missing single fields and empty lists for missing lists. "
                "Text: {movie_text}"
            )
            chain = template | structured_llm

            with st.spinner("Extracting..."):
                result = chain.invoke({"movie_text": movie_text})

            st.subheader(result.title)
            st.write(f"**Title:** {result.title}")
            st.write(f"**Release Year:** {result.release_year}")
            st.write(f"**Director:** {result.director}")
            st.write(f"**Cast:** {', '.join(result.cast) if result.cast else 'Unknown'}")
            st.write(f"**Genres:** {', '.join(result.genre) if result.genre else 'Unknown'}")
            st.write(f"**Runtime:** {result.runtime}")
            st.write(f"**Rating:** {result.rating}")
            st.write(f"**Summary:** {result.summary}")
        except Exception as error:
            st.error(f"Model/API error: {error}")
