import pandas as pd
from synapse.components.get_news import NewsScraper
from synapse.components.generate_pdf import GeneratePDF

def run_pipeline(date):
    news_scraper = NewsScraper()
    news = news_scraper.extract(date)
    news_df = pd.DataFrame(news)

    