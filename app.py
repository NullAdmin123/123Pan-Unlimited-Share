#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
123Pan Unlimited Share - Web 应用入口文件
通过此文件启动 web.py 项目
"""

import os
import sys

# 添加当前目录到 Python 路径
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from web import app
from loadSettings import loadSettings
from getGlobalLogger import logger

def main():
    """主函数 - 启动 Flask 应用"""
    try:
        # 加载配置
        PORT = loadSettings("PORT")
        
        # 启动信息
        logger.info("=" * 60)
        logger.info("123Pan Unlimited Share - Web 应用启动")
        logger.info("=" * 60)
        logger.info(f"访问地址: http://127.0.0.1:{PORT}/")
        logger.info(f"管理后台: http://127.0.0.1:{PORT}/{loadSettings('ADMIN_ENTRY')}/login")
        logger.info("=" * 60)
        
        # 启动 Flask 应用
        flask_debug_mode = True if loadSettings("LOGGER_LEVEL") == "DEBUG" else False
        
        app.run(
            debug=flask_debug_mode,
            host='0.0.0.0',
            port=PORT,
            threaded=True
        )
        
    except KeyboardInterrupt:
        logger.info("\n应用已停止")
    except Exception as e:
        logger.error(f"启动应用时发生错误: {e}")
        sys.exit(1)

if __name__ == '__main__':
    main()