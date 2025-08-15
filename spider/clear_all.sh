#!/bin/bash

echo '--------------清理---------------'
echo '清理.venv...'
rm -rf .venv

echo '清理python缓存...'
rm -rf __pycache__
rm -rf top_spider

echo '清理缓存...'

sh clear_cache.sh

echo '-------------清理完成--------------'
