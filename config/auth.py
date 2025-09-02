from . import env
# 管理测试账号信息，支持从环境变量读取
DEFAULT_LOGIN = env.get('DEFAULT_LOGIN', '2205558774')
DEFAULT_PASSWORD = env.get('DEFAULT_PASSWORD', '923121Jy@')

USERS = {
    'default': {
        'password': DEFAULT_PASSWORD,
        'email': DEFAULT_LOGIN,
    },
}


def get_user(user):
    _user = USERS.get(user)
    if not _user:
        raise ValueError('Undefined user name')
    return _user
