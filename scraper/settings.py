import os
from dotenv import load_dotenv

load_dotenv()

# Environment variables.
MONGO_URI = os.getenv("MONGO_URI")
MONGO_DATABASE = os.getenv("MONGO_DATABASE")
MONGO_BULK_SIZE = int(os.getenv("MONGO_BULK_SIZE"))

BOT_NAME = "scraper"

SPIDER_MODULES = ["scraper.spiders"]
NEWSPIDER_MODULE = "scraper.spiders"

ADDONS = {}

ROBOTSTXT_OBEY = False

CONCURRENT_REQUESTS = 8
CONCURRENT_REQUESTS_PER_DOMAIN = 8
DOWNLOAD_DELAY = 1.5

COOKIES_ENABLED = False

LOG_LEVEL = "INFO"
RETRY_ENABLED = False

USER_AGENT = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"

ITEM_PIPELINES = {
    "scraper.pipelines.MongoPipeline": 300,
}

AUTOTHROTTLE_ENABLED = True
AUTOTHROTTLE_START_DELAY = 2.0
AUTOTHROTTLE_MAX_DELAY = 10
AUTOTHROTTLE_TARGET_CONCURRENCY = 1.0


DOWNLOADER_MIDDLEWARES = {
    "scrapy_user_agents.middlewares.RandomUserAgentMiddleware": 400,
}

HTTPERROR_ALLOWED_CODES = [403]
RETRY_TIMES = 5
RETRY_HTTP_CODES = [403, 429, 500, 503]

FEED_EXPORT_ENCODING = "utf-8"
