1. 初始化环境  

```bash
source install.sh
```

2. 修改爬虫代码相关参数  

  ① 爬虫网站入口
```python
   run_spider(  
    # 开始爬取网站的url  
    start_url='https://spectrum.library.concordia.ca/id/eprint/8947/',  
    # 最大爬取网页数量  
    max_pages=9999999,  
    # 缓存目录  
    output_dir='./cache/spectrum_library_concordia_ca'  
)
```

②设置爬虫参数
__allow_domains__一定要设置，避免爬虫爬到外链的情况，理论上和start\_url的域名一致
```python
rules = (  
    Rule(  
        LinkExtractor(  
            allow_domains = ['spectrum.library.concordia.ca'], #允许下载的域名, 这里一定要设置  
            deny=(  
                r'\.pdf$', r'\.docx?$', r'\.xlsx?$',  # 拒绝文档文件  
                r'\.jpg$', r'\.png$', r'\.gif$',  # 拒绝图片  
                r'\.zip$', r'\.rar$', r'\.tar$',  # 拒绝压缩文件  
            )  
        ), callback='parse_page', follow=True  
    ),  
)
```

3.运行爬虫
```python
python3 universal_spider.py
```
