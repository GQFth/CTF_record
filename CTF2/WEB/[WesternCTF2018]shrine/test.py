import flask
import os

app = flask.Flask(__name__)
# 创建了一个 Flask 应用实例,  __name__ 当前模块名
app.config['FLAG'] = os.environ.pop('FLAG')
# 从环境变量中导出 FLAG 的值, 存入到 Flask 的配置字典 app.config['FLAG']

@app.route('/')
# 根路由, 把当前源码文件读取并返回
def index():
    return open(__file__).read()

@app.route('/shrine/')
# 定义路由, 函数参数为/shrine/

def shrine(shrine):
    def safe_jinja(s):
        # 把左右的括号过滤掉
        s = s.replace('(', '').replace(')', '')
        # 设置名单
        blacklist = ['config', 'self']
        # 在名单里面字符 的前面和后面添加 % 这样就注释掉了.
        # 这个名单肯定就是黑名单了
        return ''.join(['{{% set {}=None%}}'.format(c) for c in blacklist]) + s
    return flask.render_template_string(safe_jinja(shrine)) 

if __name__ == '__main__': 
    app.run(debug=True)