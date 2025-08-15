
echo '-------------------installing-------------------'
echo '创建目录...'
mkdir cache

sleep 1

echo '创建python环境...'
python3 -m venv .venv

sleep 1

source .venv/bin/activate

sleep 1

echo '安装scrapy...'
pip install scrapy

sleep 1

echo '初始化scrapy...'
rm -rf top_spider
scrapy startproject top_spider
sleep 1
scrapy crawl your_spider_name

sleep 1

echo '安装python依赖...'
pip install -r requirements.txt

sleep 1

echo '-------------------install finish-------------------'



