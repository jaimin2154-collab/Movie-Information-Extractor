<<<<<<< HEAD
# 🎬 Movie Information Extractor

A Streamlit application powered by **LangChain**, **Mistral AI**, and **Pydantic** that extracts structured movie information from a paragraph using a Large Language Model (LLM).

## 🚀 Features

* Extracts key movie details from unstructured text.
* Uses **Mistral AI** as the language model.
* Converts LLM responses into structured data using **Pydantic**.
* Interactive and user-friendly **Streamlit** interface.
* Supports missing information with optional fields.

## 🛠️ Tech Stack

* Python
* Streamlit
* LangChain
* Mistral AI
* Pydantic
* python-dotenv

## 📂 Project Structure

```text
Moviecompany/
│
├── Movieui.py          # Streamlit application
├── .env                # Environment variables (not committed)
├── pyproject.toml      # Project dependencies (if using uv)
├── uv.lock             # Dependency lock file
├── README.md
└── ...
```

## 📋 Extracted Information

The application extracts the following fields:

* Title
* Release Year
* Genre
* Director
* Cast
* IMDb Rating
* Short Summary

## ⚙️ Installation

### Clone the Repository

```bash
git clone <repository-url>
cd Moviecompany
```

### Install Dependencies (using uv)

```bash
uv sync
```

Or install manually:

```bash
uv add streamlit python-dotenv langchain-core langchain-mistralai pydantic
```

## 🔑 Environment Variables

Create a `.env` file in the project root.

```env
MISTRAL_API_KEY=your_mistral_api_key
```

## ▶️ Run the Application

```bash
uv run streamlit run Movieui.py
```

If you are using an activated virtual environment, you can also run:

```bash
streamlit run Movieui.py
```

The application will be available at:

```
http://localhost:8501
```

## 💡 Example Input

```
3 Idiots is a critically acclaimed Bollywood film released in 2009, directed by Rajkumar Hirani and starring Aamir Khan, R. Madhavan, Sharman Joshi, Kareena Kapoor, and Boman Irani. The movie follows three engineering students as they navigate academic pressure, friendship, and personal growth. It holds an IMDb rating of 8.4/10.
```

## 📌 Example Output

| Field        | Value                                                                |
| ------------ | -------------------------------------------------------------------- |
| Title        | 3 Idiots                                                             |
| Release Year | 2009                                                                 |
| Genre        | Bollywood, Comedy, Drama                                             |
| Director     | Rajkumar Hirani                                                      |
| Cast         | Aamir Khan, R. Madhavan, Sharman Joshi, Kareena Kapoor, Boman Irani  |
| IMDb Rating  | 8.4                                                                  |
| Summary      | A brief overview of the movie generated from the provided paragraph. |

## 🎯 How It Works

1. The user enters a movie description in the Streamlit interface.
2. LangChain formats the prompt with output formatting instructions.
3. Mistral AI analyzes the paragraph and extracts the relevant information.
4. Pydantic validates the response against the predefined schema.
5. The extracted movie details are displayed in a clean and structured format.

## 📄 License

This project is intended for educational and learning purposes.
=======
# Movie-Information-Extractor
An AI-powered movie information extractor built with Python, Streamlit, and the OMDb API to fetch detailed movie information, ratings, cast, plot, and posters through an interactive web interface.
>>>>>>> 175c06e5c0f45073eb940d40e53252744227280b
