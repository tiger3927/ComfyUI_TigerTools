import requests
import json
from typing import Any, Dict


class ASRMETA_AGENT_API_Node:
    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "authorization": ("STRING", {"default": "", "label": "授权码"}),
                "id": ("STRING", {"default": "68", "label": "智能体ID号"}),
                "model": (
                    "COMBO",  # 类型改为COMBO
                    {
                        "options": ["qwen3-30b", "deepseek-r1", "qwen3-235b", "qwen-plus", "qwen-turbo"],  # 下拉选项
                        "default": "qwen3-30b",  # 默认选中项
                        "label": "模型选择"  # 中文标签
                    }
                ),
                "role_prompt": ("STRING", {"multiline": True, "default": "你是一个聊天助手，回答客户问题！\r\n",
                                           "label": "提示词"}),
                "msg": ("STRING", {"multiline": True, "default": "", "label": "用户输入"}),
            }
        }

    RETURN_TYPES = ("STRING",)
    RETURN_NAMES = ("result",)
    FUNCTION = "call_api"
    CATEGORY = "AsrMeta Agent API"

    def call_api(self, msg: str, id: str, authorization: str, model: str, role_prompt: str) -> tuple:
        url = "http://119.84.39.2:8817/api/tasks"
        headers = {
            "Authorization": authorization
        }
        files = {
            "id": (None, id),  # None 表示没有文件名，仅传递值
            "params": (None, json.dumps({  # 嵌套结构需要序列化为JSON字符串
                "msg": msg,
                "globalObj": {
                    "model": model,
                    "role_prompt": role_prompt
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
