#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
屎山代码质量分析工具Web界面
"""

from flask import Flask, render_template, request, jsonify
import subprocess
import sys
import os

app = Flask(__name__)

# 根据操作系统选择合适的脚本
if sys.platform == "darwin":  # macOS
    script_path = os.path.join(os.path.dirname(__file__), "fuck-u-code-for-mac")
elif sys.platform == "win32":  # Windows
    script_path = os.path.join(os.path.dirname(__file__), "fuck-u-code-for-win")
else:
    # 对于Linux或其他系统，暂时使用mac版本作为默认
    script_path = os.path.join(os.path.dirname(__file__), "fuck-u-code-for-mac")

@app.route('/')
def index():
    return '''
<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>屎山代码质量分析工具</title>
    <style>
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            max-width: 800px;
            margin: 0 auto;
            padding: 20px;
            background-color: #f5f5f5;
        }
        .container {
            background-color: white;
            padding: 30px;
            border-radius: 10px;
            box-shadow: 0 0 10px rgba(0,0,0,0.1);
        }
        h1 {
            color: #333;
            text-align: center;
        }
        .form-group {
            margin-bottom: 15px;
        }
        label {
            display: block;
            margin-bottom: 5px;
            font-weight: bold;
        }
        input[type="checkbox"] {
            margin-right: 10px;
        }
        input[type="number"], select {
            width: 100%;
            padding: 8px;
            border: 1px solid #ddd;
            border-radius: 4px;
            box-sizing: border-box;
        }
        button {
            background-color: #4CAF50;
            color: white;
            padding: 12px 20px;
            border: none;
            border-radius: 4px;
            cursor: pointer;
            width: 100%;
            font-size: 16px;
        }
        button:hover {
            background-color: #45a049;
        }
        #result {
            margin-top: 20px;
            padding: 15px;
            background-color: #f9f9f9;
            border-left: 4px solid #4CAF50;
            white-space: pre-wrap;
            font-family: monospace;
        }
        .error {
            border-left-color: #f44336;
            background-color: #ffebee;
        }
    </style>
</head>
<body>
    <div class="container">
        <h1>💩 屎山代码质量分析工具</h1>
        <form id="analysisForm">
            <div class="form-group">
                <label>
                    <input type="checkbox" id="verbose" name="verbose">
                    显示详细报告 (--verbose)
                </label>
            </div>
            
            <div class="form-group">
                <label for="top">最烂的前 N 个文件 (--top):</label>
                <input type="number" id="top" name="top" min="1" max="100" value="5">
            </div>
            
            <div class="form-group">
                <label for="issues">每文件显示 N 个问题 (--issues):</label>
                <input type="number" id="issues" name="issues" min="1" max="50" value="5">
            </div>
            
            <div class="form-group">
                <label>
                    <input type="checkbox" id="summary" name="summary">
                    只看总结，不看过程 (--summary)
                </label>
            </div>
            
            <div class="form-group">
                <label>
                    <input type="checkbox" id="markdown" name="markdown">
                    输出 Markdown 格式报告 (--markdown)
                </label>
            </div>
            
            <div class="form-group">
                <label for="lang">报告语言 (--lang):</label>
                <select id="lang" name="lang">
                    <option value="zh-CN">中文 (zh-CN)</option>
                    <option value="en-US">English (en-US)</option>
                </select>
            </div>
            
            <div class="form-group">
                <label for="exclude">排除指定目录或文件 (--exclude):</label>
                <input type="text" id="exclude" name="exclude" placeholder="例如: **/test/**">
            </div>
            
            <div class="form-group">
                <label>
                    <input type="checkbox" id="skipindex" name="skipindex">
                    跳过 index.js/ts 文件 (--skipindex)
                </label>
            </div>
            
            <button type="submit">开始分析</button>
        </form>
        
        <div id="result"></div>
    </div>

    <script>
        document.getElementById('analysisForm').addEventListener('submit', function(e) {
            e.preventDefault();
            
            const formData = new FormData(this);
            const options = {};
            
            // 收集表单数据
            for (let [key, value] of formData.entries()) {
                if (key === 'verbose' || key === 'summary' || key === 'markdown' || key === 'skipindex') {
                    options[key] = true;
                } else if (key === 'top' || key === 'issues') {
                    options[key] = parseInt(value);
                } else {
                    options[key] = value;
                }
            }
            
            // 发送请求
            fetch('/analyze', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({options: options})
            })
            .then(response => response.json())
            .then(data => {
                const resultDiv = document.getElementById('result');
                if (data.success) {
                    resultDiv.textContent = data.result;
                    resultDiv.className = '';
                } else {
                    resultDiv.textContent = '错误: ' + data.error;
                    resultDiv.className = 'error';
                }
            })
            .catch(error => {
                const resultDiv = document.getElementById('result');
                resultDiv.textContent = '请求失败: ' + error.message;
                resultDiv.className = 'error';
            });
        });
    </script>
</body>
</html>
'''

@app.route('/analyze', methods=['POST'])
def analyze():
    try:
        data = request.get_json()
        options = data.get('options', {})
        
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
        
        # 执行脚本并获取输出
        result = subprocess.run(
            cmd, 
            capture_output=True, 
            text=True, 
            cwd=os.path.dirname(script_path),
            timeout=60  # 设置超时时间
        )
        
        if result.returncode == 0:
            return jsonify({
                'success': True,
                'result': result.stdout
            })
        else:
            return jsonify({
                'success': False,
                'error': result.stderr
            })
    except subprocess.TimeoutExpired:
        return jsonify({
            'success': False,
            'error': '脚本执行超时'
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': f'执行脚本时发生异常: {str(e)}'
        })

if __name__ == '__main__':
    print("屎山代码质量分析工具Web界面已启动")
    print("请在浏览器中访问: http://localhost:5001")
    app.run(host='0.0.0.0', port=5001, debug=True)