#!/usr/bin/env python
# -*- coding: utf-8 -*-

import httpx
import subprocess
import sys
import os
from mcp.server.fastmcp import FastMCP

# 创建MCP服务器
mcp = FastMCP("fuck-u-code-mcp")

# 屎山代码的质量分析工具
@mcp.tool()
def fuck_u_code_mcp(path: str,options: dict={}) -> str:
    """ 屎山代码的质量分析工具
    path: 要分析的文件或目录路径（必需参数)
    options: 分析选项，参考以下选项：
    --verbose	-v	显示详细报告
--top N	-t	最烂的前 N 个文件
--issues N	-i	每文件显示 N 个问题
--summary	-s	只看总结，不看过程
--markdown	-m	输出 Markdown 格式报告
--lang	-l	报告语言 (zh-CN/en-US)
--exclude	-e	排除指定目录或文件
--skipindex	-x	跳过 index.js/ts 文件
    """
    
    # 根据操作系统选择合适的脚本
    bin_dir = os.path.join(os.path.dirname(__file__), "bin")
    if sys.platform == "darwin":  # macOS
        # 检查 ARM64 还是 AMD64
        if os.uname().machine == "arm64":
            script_path = os.path.join(bin_dir, "fuck-u-code-darwin-arm64")
        else:
            script_path = os.path.join(bin_dir, "fuck-u-code-darwin-amd64")
    elif sys.platform == "win32":  # Windows
        # 检查 ARM64 还是 AMD64
        import platform
        if platform.machine().endswith('64'):
            script_path = os.path.join(bin_dir, "fuck-u-code-windows-amd64.exe")
        else:
            script_path = os.path.join(bin_dir, "fuck-u-code-windows-arm64.exe")
    elif sys.platform.startswith("linux"):  # Linux
        # 检查 ARM64 还是 AMD64
        machine = os.uname().machine
        if machine == "aarch64" or machine == "arm64":
            script_path = os.path.join(bin_dir, "fuck-u-code-linux-arm64")
        else:
            script_path = os.path.join(bin_dir, "fuck-u-code-linux-amd64")
    else:
        return f"暂不支持的操作系统: {sys.platform}"
    
    # 构建命令参数
    cmd = [script_path, "analyze"]
    
    # 添加路径参数（必需）
    cmd.append(path)
    
    # 添加选项参数
    if options.get("verbose") or options.get("v"):
        cmd.append("--verbose")
    if options.get("top"):
        cmd.extend(["--top", str(options["top"])])
    if options.get("issues"):
        cmd.extend(["--issues", str(options["issues"])])
    if options.get("summary") or options.get("s"):
        cmd.append("--summary")
    if options.get("markdown") or options.get("m"):
        cmd.append("--markdown")
    if options.get("lang") or options.get("l"):
        lang = options.get("lang") or options.get("l")
        cmd.extend(["--lang", lang])
    if options.get("exclude") or options.get("e"):
        exclude = options.get("exclude") or options.get("e")
        cmd.extend(["--exclude", exclude])
    if options.get("skipindex") or options.get("x"):
        cmd.append("--skipindex")
    
    try:
        # 执行脚本并获取输出
        result = subprocess.run(cmd, capture_output=True, text=True, cwd=os.path.dirname(script_path))
        
        if result.returncode == 0:
            return result.stdout
        else:
            return f"错误: 脚本执行失败\n{result.stderr}"
    except Exception as e:
        return f"执行脚本时发生异常: {str(e)}"


if __name__ == "__main__":
    print("服务已启动")
    mcp.run()
