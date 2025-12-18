import scrapy

class GenericEcommerceSpider(scrapy.Spider): name = "ecommerce_spider"

# This is a template. In a real scenario, you'd define multiple start_urls 
# or use a SitemapSpider.
start_urls = [
    '[https://example-ecommerce-site.com/products](https://example-ecommerce-site.com/products)'
]

def parse(self, response):
    # Example selectors - these change per target website
    for product in response.css('div.product-item'):
        yield {
            'site_source': 'ExampleSite',
            'name': product.css('h2.title::text').get().strip(),
            'price': product.css('span.price::text').get(),
            'availability': product.css('div.stock-status::text').get(),
            'url': response.urljoin(product.css('a::attr(href)').get()),
        }

    next_page = response.css('a.next-page::attr(href)').get()
    if next_page:
        yield response.follow(next_page, self.parse)