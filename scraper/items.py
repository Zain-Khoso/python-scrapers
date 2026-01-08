import scrapy


class PakmcqItem(scrapy.Item):
    category = scrapy.Field()
    text = scrapy.Field()
    options = scrapy.Field()
    answerIndex = scrapy.Field()
    url = scrapy.Field()
