import os
from urllib.parse import urlparse

from scrapy.crawler import CrawlerProcess
from scrapy.spiders import CrawlSpider, Rule
from scrapy.linkextractors import LinkExtractor
from scrapy.utils.project import get_project_settings

import logger

log = logger.init('TopSpider')


class UniversalSpider(CrawlSpider):
    name = 'full_crawler'

    custom_settings = {
        'DEPTH_LIMIT': 999, # 网页最大爬取深度
        'DOWNLOAD_DELAY': 3,    # 网页请求延迟
        'USER_AGENT': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
        'RETRY_TIMES': 3,   # 重试次数
        'RETRY_DELAY': 10,  # 重试延迟
        'RETRY_HTTP_CODES': [500, 502, 503, 504, 408, 429],
        'DOWNLOADER_MIDDLEWARES': {
            'scrapy.downloadermiddlewares.retry.RetryMiddleware': 550,
        }
    }

    def __init__(self, start_url=None, max_pages=999999999, output_dir='output', *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.start_urls = [start_url]
        # self.allowed_domains = [urlparse(start_url).netloc]
        self.max_pages = int(max_pages)
        self.page_count = 0
        self.output_dir = output_dir
        os.makedirs(self.output_dir, exist_ok=True)

    rules = (
        Rule(
            LinkExtractor(
                allow_domains = [],
                deny=(
                    r'\.pdf$', r'\.docx?$', r'\.xlsx?$',  # 拒绝文档文件
                    r'\.jpg$', r'\.png$', r'\.gif$',  # 拒绝图片
                    r'\.zip$', r'\.rar$', r'\.tar$',  # 拒绝压缩文件
                )
            ), callback='parse_page', follow=True
        ),
    )

    def parse_page(self, response):
        if self.page_count >= self.max_pages:
            return

        self.page_count += 1

        # 生成安全的文件名
        url_path = urlparse(response.url).path
        filename = f"{self.page_count:04d}_{url_path.replace('/', '_') or 'index'}.html"
        filepath = os.path.join(self.output_dir, filename)

        # 保存网页内容
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(response.text)

        self.logger.info(f"已保存 {self.page_count}/{self.max_pages}: {response.url} 到 {filepath}")

        yield {
            'url': response.url,
            'filepath': filepath,
            'status': response.status,
            'depth': response.meta.get('depth', 0),
            'size_kb': len(response.text) / 1024
        }


def run_spider(start_url, max_pages=9999999, output_dir='output'):
    process = CrawlerProcess(get_project_settings())
    process.crawl(
        UniversalSpider,
        start_url=start_url,
        max_pages=max_pages,
        output_dir=output_dir
    )
    process.start()

if __name__ == '__main__':
    run_spider(
        # 开始爬取网站的url
        start_url='https://spectrum.library.concordia.ca/id/eprint/8947/',
        # 最大爬取网页数量
        max_pages=9999999,
        # 缓存目录
        output_dir='./cache/spectrum_library_concordia_ca'
    )
