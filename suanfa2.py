from flask import Flask, render_template, request, jsonify
import math
app = Flask(__name__)
# 首页 - 显示计算器界面
@app.route('/')
def index():
    return render_template('calculator.html')
# 计算器页面
@app.route('/calculator')
def calculator_page():
    return render_template('calculator.html')

# 处理计算请求 (表单提交)
@app.route('/calculate', methods=['POST'])
def calculate():
    try:
        # 获取表单数据
        num1 = float(request.form.get('num1', 0))
        num2 = float(request.form.get('num2', 0))
        operation = request.form.get('operation', 'add')

        # 执行计算
        if operation == 'add':
            result = num1 + num2
            symbol = '+'
        elif operation == 'subtract':
            result = num1 - num2
            symbol = '-'
        elif operation == 'multiply':
            result = num1 * num2
            symbol = '×'
        elif operation == 'divide':
            if num2 == 0:
                return render_template('calculator.html',
                                       error='错误：除数不能为零！')
            result = num1 / num2
            symbol = '÷'
        elif operation == 'power':
            result = math.pow(num1, num2)
            symbol = '^'
        elif operation == 'sqrt':
            if num1 < 0:
                return render_template('calculator.html',
                                       error='错误：不能对负数开平方！')
            result = math.sqrt(num1)
            symbol = '√'
        else:
            return render_template('calculator.html',
                                   error='错误：不支持的操作！')

        # 返回结果到模板
        expression = f"{num1} {symbol} {num2}" if operation != 'sqrt' else f"{symbol}({num1})"

        return render_template('calculator.html',
                               result=result,
                               expression=expression,
                               num1=num1,
                               num2=num2,
                               operation=operation)

    except ValueError:
        return render_template('calculator.html',
                               error='错误：请输入有效的数字！')
    except Exception as e:
        return render_template('calculator.html',
                               error=f'计算错误：{str(e)}')
# API接口 (保留JSON格式)
@app.route('/api/calculate', methods=['POST'])
def api_calculate():
    try:
        data = request.get_json()
        if not data:
            return jsonify({"error": "请提供JSON数据"}), 400
        operation = data.get('operation')
        num1 = data.get('num1')
        num2 = data.get('num2')

        if operation == 'add':
            result = num1 + num2
        elif operation == 'subtract':
            result = num1 - num2
        elif operation == 'multiply':
            result = num1 * num2
        elif operation == 'divide':
            if num2 == 0:
                return jsonify({"error": "除数不能为零"}), 400
            result = num1 / num2
        elif operation == 'power':
            result = math.pow(num1, num2)
        elif operation == 'sqrt':
            if num1 < 0:
                return jsonify({"error": "不能对负数开平方"}), 400
            result = math.sqrt(num1)
        else:
            return jsonify({"error": "不支持的操作类型"}), 400

        return jsonify({
            "operation": operation,
            "num1": num1,
            "num2": num2 if operation != 'sqrt' else None,
            "result": result,
            "success": True
        })

    except Exception as e:
        return jsonify({"error": f"计算错误: {str(e)}"}), 400
# 获取服务器时间
@app.route('/time')
def get_time():
    from datetime import datetime
    current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    return jsonify({
        "server_time": current_time,
        "timestamp": datetime.now().timestamp()
    })
if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)

