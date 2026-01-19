import requests
import json
from typing import Any, Dict

class ASRMETA_WAN22_API_Node:
    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "authorization": ("STRING", {"default": "","label": "授权码"}),
                "msg": ("STRING", {"multiline": True,"default": "","label": "用户输入"}),
            }
        }

    RETURN_TYPES = ("STRING",)
    RETURN_NAMES = ("result",)
    FUNCTION = "call_api"
    CATEGORY = "AsrMeta Wan22 API"

    def call_api(self, msg: str, authorization: str) -> tuple:
        url = "http://119.84.39.2:8817/api/tasks"
        headers = {
            "Authorization": authorization
        }
        files = {
            "id": (None, id),  # None 表示没有文件名，仅传递值
            "params": (None, json.dumps({  # 嵌套结构需要序列化为JSON字符串
                "msg": msg,
                "globalObj": {
                }
            }))
        }
        try:
            # 使用data参数发送表单数据，requests会自动处理Content-Type
            # 使用files参数发送表单数据，requests会自动处理Content-Type
            response = requests.post(url, headers=headers, files=files)
            response.raise_for_status()  # 检查HTTP请求是否成功

            # 解析JSON响应
            response_json = response.json()

            # 检查code字段
            if response_json.get("code") == 20000:
                # 提取data中的result字符串
                result = response_json.get("data", {}).get("result", "")
                return (result,)
            else:
                # 当code不是20000时抛出异常
                error_msg = response_json.get("err_msg", f"API error with code: {response_json.get('code')}")
                raise Exception(f"API调用失败: {error_msg}")
        except requests.exceptions.RequestException as e:
            raise Exception(f"网络请求错误: {str(e)}")
        except Exception as e:
            # 重新抛出其他异常，保持信息不变
            raise e


