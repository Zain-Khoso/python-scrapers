import scrapy
from scraper.items import PakmcqItem


class PakmcqsSpider(scrapy.Spider):
    name = "pakmcqs"
    allowed_domains = ["pakmcqs.com"]
    start_urls = ["https://pakmcqs.com"]

    def parse(self, response):
        categories = response.css(".menu-item-object-category a::attr(href)").getall()

        for category_url in categories:
            yield response.follow(category_url, self.parse_category)

    def parse_category(self, response):
        if "page" in response.url:
            category = response.url.split("/")[-3]
        else:
            category = response.url.split("/")[-1]

        questions = response.css("article > .content")

        for question in questions:
            question_text = question.css("h2.is-title > a::text").get()
            answer_text = question.css("p strong::text").get()
            options = [
                o.strip() for o in question.css("p ::text").getall() if o.strip()
            ]
            answer_index = -1

            if len(options) > 4:
                options = options[:4]

            if answer_text:
                answer_text = answer_text.strip()

                if answer_text in options:
                    answer_index = options.index(answer_text)

            item = PakmcqItem()
            item["category"] = category
            item["text"] = question_text
            item["options"] = options
            item["answerIndex"] = answer_index
            item["url"] = response.url

            yield item

        next_page = response.css("a.page-numbers.next::attr(href)").get()

        if next_page:
            yield response.follow(next_page, self.parse_category)
