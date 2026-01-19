# 功能一：ASRMETA_LLM_API推理节点
**Very easy to use. AsrMete 阿诗麦塔底座, OpenAI API compatible plugin**
## 
Because the vast majority of LLM APIs are compatible with OpenAI's API interface specifications, this plugin was created
Through triples, any LLM model compatible with the OpenAI interface can be accessed and called, such as deepseek, Qianwen, Doubao, GLM, MinMax, etc. API
- **baseurl**
- **apikey**
- **model**

# 功能二：Qwen3-VL model node
**加载本地的多种Qwen3-VL模型，接受多张图片输入，用户提示词和系统提示词，进行推理**

## 模型位置
models/prompt_generator 目录：
- Qwen3-VL-8B-Instruct
- Huihui-Qwen3-VL-8B-Instruct-abliterated

## 介绍

This is an implementation of Qwen3-VL-Instruct by ComfyUI（https://github.com/QwenLM/Qwen3-VL), which includes, but is not limited to, support for text-based queries, video queries, single-image queries, and multi-image queries to generate captions or responses.

添加了多图，分开了系统提示词。

# 功能三：indexTTS2服务调用节点
**indexTTS2在comfyui的其他三方节点中计算很慢，通常化几倍的时间，主要是vllm框架没有运行，可以单独部署indexTTS2，然后用本节点来调用其服务接口**




# Update

20260115

合并节点

20251027:

更新支持破限版模型：huihui-ai/Huihui-Qwen3-VL-8B-Instruct-abliterated
支持NSFW
模型下载地址：https://hf-mirror.com/huihui-ai/Huihui-Qwen3-VL-8B-Instruct-abliterated