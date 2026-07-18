from dotenv import load_dotenv
import streamlit as st

from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import PydanticOutputParser
from langchain_mistralai import ChatMistralAI

from pydantic import BaseModel
from typing import List, Optional


load_dotenv()


class Movie(BaseModel):
    title: str
    release_year: Optional[int] = None
    genre: List[str]
    director: Optional[str] = None
    cast: List[str]
    rating: Optional[float] = None
    short_summary: str


parser = PydanticOutputParser(pydantic_object=Movie)

model = ChatMistralAI(
    model="mistral-small-2506",
    temperature=0
)

prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """
Extract movie information from the paragraph below.

{format_instructions}
"""
    ),
    ("human", "{paragraph}")
])

st.set_page_config(
    page_title="Movie Information Extractor",
    page_icon="🎬"
)

st.title("🎬 Movie Information Extractor")

st.write(
    "Enter a paragraph about a movie, and the application will extract "
    "important information from it."
)

paragraph = st.text_area(
    "Enter movie paragraph",
    height=250,
    placeholder="Example: 3 Idiots is a 2009 Indian comedy-drama film..."
)

if st.button("Extract Movie Information"):
    if not paragraph.strip():
        st.warning("Please enter a paragraph first.")

    else:
        try:
            with st.spinner("Extracting movie information..."):
                final_prompt = prompt.invoke({
                    "paragraph": paragraph,
                    "format_instructions": parser.get_format_instructions()
                })

                response = model.invoke(final_prompt)

                movie = parser.parse(response.content)

            st.success("Movie information extracted successfully.")

            st.subheader(movie.title)

            col1, col2 = st.columns(2)

            with col1:
                st.write("**Release Year:**")
                st.write(movie.release_year or "Not available")

                st.write("**Director:**")
                st.write(movie.director or "Not available")

                st.write("**Rating:**")
                st.write(
                    f"{movie.rating}/10"
                    if movie.rating is not None
                    else "Not available"
                )

            with col2:
                st.write("**Genre:**")
                st.write(", ".join(movie.genre))

                st.write("**Cast:**")
                st.write(", ".join(movie.cast))

            st.write("**Summary:**")
            st.write(movie.short_summary)

        except Exception as error:
            st.error(f"An error occurred: {error}")