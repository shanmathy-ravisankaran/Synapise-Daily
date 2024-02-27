# Synapse Daily

Synapse Daily is an automated Python pipeline that generates a daily/weekly Artificial Intelligence newspaper. It fetches the latest AI-related news from The Guardian, summarizes the articles using the Google Gemini LLM, and compiles them into a clean, easy-to-read PDF document.

## Features

- **Automated Scraping**: Connects to The Guardian API to fetch articles tagged with "Artificial Intelligence".
- **Web Scraping**: Extracts full article content directly from The Guardian website using BeautifulSoup.
- **AI Summarization**: Leverages Google Gemini models to generate concise, informative summaries of the full article content.
- **PDF Generation**: Automatically creates a formatted PDF newsletter containing the summarized news using ReportLab.

## Prerequisites

- Python 3.13 or higher
- [The Guardian API Key](https://open-platform.theguardian.com/access/)
- [Google Gemini API Key](https://aistudio.google.com/)
- `uv` package manager (recommended for dependency management)

## Installation

1. **Clone the repository:**
   ```bash
   git clone <repository-url>
   cd Synapse-Daily
   ```

2. **Install dependencies:**
   This project uses `pyproject.toml` and `uv.lock`. You can install the dependencies using `uv`:
   ```bash
   uv sync
   ```
   *Alternatively, you can install the dependencies listed in `pyproject.toml` using `pip`.*

3. **Set up Environment Variables:**
   Create a `.env` file in the root directory and add your API keys:
   ```env
   GUARDIAN_API_KEY=your_guardian_api_key
   GEMINI_API_KEY=your_gemini_api_key
   ```
   *(Note: Verify the exact environment variable name expected by your `llm_utils` for the Gemini API key, usually it's `GEMINI_API_KEY` or `GOOGLE_API_KEY`)*

## Usage

To generate the news PDF for a specific date, run the `main.py` script:

```bash
python main.py
```

*Note: You can modify the `date` parameter in `main.py` to fetch news for the current day or any other specific date.*

## Project Structure

- `main.py`: The entry point script that triggers the pipeline.
- `synapse/pipelines/supervisor.py`: The orchestration layer that ties the scraper, summarizer, and PDF generator together.
- `synapse/components/get_news.py`: Handles fetching data from The Guardian API and web scraping the article contents.
- `synapse/components/generate_pdf.py`: Uses ReportLab to generate the final PDF document.
- `synapse/utils/`: Contains utility scripts for LLM interactions (`llm_utils.py`) and logging (`logger.py`).
- `synapse/prompts/`: Contains text prompts used for the Gemini LLM (e.g., `summary_prompt.txt`).

## License

Please see the `LICENSE` file for more details.