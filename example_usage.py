#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
屎山代码质量分析工具使用示例
"""

import subprocess
import sys
import os

def analyze_code(options=None):
    """
    调用屎山代码质量分析工具
    
    Args:
        options (dict): 分析选项
            - verbose (bool): 显示详细报告
            - top (int): 最烂的前 N 个文件
            - issues (int): 每文件显示 N 个问题
            - summary (bool): 只看总结
            - markdown (bool): 输出 Markdown 格式报告
            - lang (str): 报告语言 (zh-CN/en-US)
            - exclude (str): 排除指定目录或文件
            - skipindex (bool): 跳过 index.js/ts 文件
    
    Returns:
        str: 分析结果
    """
    if options is None:
        options = {}
    
    # 根据操作系统选择合适的脚本
    if sys.platform == "darwin":  # macOS
        script_path = os.path.join(os.path.dirname(__file__), "fuck-u-code-for-mac")
    elif sys.platform == "win32":  # Windows
        script_path = os.path.join(os.path.dirname(__file__), "fuck-u-code-for-win")
    else:
        # 对于Linux或其他系统，暂时使用mac版本作为默认
        script_path = os.path.join(os.path.dirname(__file__), "fuck-u-code-for-mac")
    
    # 构建命令参数
    cmd = [script_path, "analyze"]
    
    # 添加选项参数
    if options.get("verbose"):
        cmd.append("--verbose")
    if options.get("top"):
        cmd.extend(["--top", str(options["top"])])
    if options.get("issues"):
        cmd.extend(["--issues", str(options["issues"])])
    if options.get("summary"):
        cmd.append("--summary")
    if options.get("markdown"):
        cmd.append("--markdown")
    if options.get("lang"):
        cmd.extend(["--lang", options["lang"]])
    if options.get("exclude"):
        cmd.extend(["--exclude", options["exclude"]])
    if options.get("skipindex"):
        cmd.append("--skipindex")
    
    try:
        # 执行脚本并获取输出
        result = subprocess.run(
            cmd, 
            capture_output=True, 
            text=True, 
            cwd=os.path.dirname(script_path),
            timeout=60  # 设置超时时间
        )
        
        if result.returncode == 0:
            return result.stdout
        else:
            return f"错误: 脚本执行失败\n{result.stderr}"
    except subprocess.TimeoutExpired:
        return "错误: 脚本执行超时"
    except Exception as e:
        return f"执行脚本时发生异常: {str(e)}"

# 使用示例
if __name__ == "__main__":
    print("=== 屎山代码质量分析工具使用示例 ===\n")
    
    # 示例1: 基本分析
    print("1. 基本分析:")
    result = analyze_code()
    print(result[:500] + "..." if len(result) > 500 else result)
    print("\n" + "="*50 + "\n")
    
    # 示例2: 详细分析
    print("2. 详细分析:")
    result = analyze_code({"verbose": True})
    print(result[:500] + "..." if len(result) > 500 else result)
    print("\n" + "="*50 + "\n")
    
    # 示例3: 只看总结
    print("3. 只看总结:")
    result = analyze_code({"summary": True})
    print(result[:500] + "..." if len(result) > 500 else result)
    print("\n" + "="*50 + "\n")
    
    # 示例4: Markdown格式报告
    print("4. Markdown格式报告:")
    result = analyze_code({"markdown": True, "top": 3})
    print(result[:500] + "..." if len(result) > 500 else result)
    print("\n" + "="*50 + "\n")
    
    # 示例5: 英文报告
    print("5. 英文报告:")
    result = analyze_code({"lang": "en-US", "summary": True})
    print(result[:500] + "..." if len(result) > 500 else result)