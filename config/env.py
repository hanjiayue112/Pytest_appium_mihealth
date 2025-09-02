import os

# 判断环境变量是否存在
# 环境变量存在时，返回环境变量的值
# 环境变量不存在时，返回默认值
def get(key, default=None):
    return os.environ.get(key=key, default=default)

# 检查环境变量的值是否为"true"（不区分大小写）
# 环境变量存在时，判断环境变量的值是否为true
# 环境变量不存在时，使用默认值判断是否为true
def get_bool(key, default=None):
    value = get(key, default)
    # 将获取的值转换为小写字符串，然后判断是否等于"true"
    return f'{value}'.lower() == 'true'
