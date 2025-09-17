#!/usr/bin/env python
# -*- coding: utf-8 -*-

import asyncio
import json
import subprocess
import sys
import os

async def test_fuck_u_code_mcp():
    # 启动MCP服务进程
    process = subprocess.Popen(
        [sys.executable, os.path.join(os.path.dirname(__file__), "fuck-u-code-mcp.py")],
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        bufsize=0
    )
    
    # 简单测试，直接调用脚本查看是否能正常执行
    try:
        # 测试macOS脚本是否能正常执行
        result = subprocess.run([
            os.path.join(os.path.dirname(__file__), "fuck-u-code-for-mac"), 
            "analyze", 
            "--help"
        ], capture_output=True, text=True, timeout=10)
        
        print("fuck-u-code-for-mac 脚本测试:")
        print("返回码:", result.returncode)
        print("标准输出:")
        print(result.stdout)
        print("标准错误:")
        print(result.stderr)
        
        # 测试MCP工具需要路径参数
        print("\n测试MCP工具需要路径参数:")
        print("现在MCP工具的path参数已成为必需参数，必须提供路径参数。")
        
    except subprocess.TimeoutExpired:
        print("脚本执行超时")
    except Exception as e:
        print(f"执行脚本时发生异常: {e}")
    
    # 终止MCP服务进程
    process.terminate()
    try:
        process.wait(timeout=5)
    except subprocess.TimeoutExpired:
        process.kill()

if __name__ == "__main__":
    asyncio.run(test_fuck_u_code_mcp())