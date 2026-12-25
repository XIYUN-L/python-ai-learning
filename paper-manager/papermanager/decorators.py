import functools
from typing import Any

def log_call(func:Any)-> Any:
    """记录函数调用（调试用）"""
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        print(f"[log]调用{func.__name__}")
        result = func(*args, **kwargs)
        print(f"[log]调用{func.__name__}完成")
        if isinstance(result, list):
            print(f"[log]{func.__name__}返回list({len(result)})条")
        else:
            print(f"[log]{func.__name__}返回{type(result).__name__}")
        return result
    return wrapper