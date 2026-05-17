import scrapy

class ProjectSpider(scrapy.Spider):
    name = "projects"

    start_urls = [
        "https://example-construction-news.com"
    ]

    def parse(self, response):
        articles = response.css("article")

        for article in articles:
            yield {
                "title": article.css("h2::text").get(),
                "url": article.css("a::attr(href)").get(),
            }
