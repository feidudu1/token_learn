import logging
import os


def init(name):
    logger = logging.getLogger(name)
    # 创建 logger
    logger.setLevel(logging.DEBUG)  # 设置日志级别

    if not os.path.exists('log'):
        os.makedirs('log')

    # 创建 FileHandler，写入文件
    file_handler = logging.FileHandler(f"./log/{name}.log")
    file_handler.setLevel(logging.DEBUG)  # 设置文件日志级别

    # 创建 StreamHandler（输出到控制台）
    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.DEBUG)  # 控制台只显示 INFO 及以上级别

    # 定义日志格式
    formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
    file_handler.setFormatter(formatter)
    console_handler.setFormatter(formatter)

    # 将 FileHandler 添加到 logger
    logger.addHandler(file_handler)
    logger.addHandler(console_handler)

    return logger
