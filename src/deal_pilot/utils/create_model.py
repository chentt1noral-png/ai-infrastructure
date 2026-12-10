from langchain.chat_models import init_chat_model
from deal_pilot.config.openai_settings import openai_settings


def create_model(**kwargs):
    # 删除model_provider配置，这个值代码直接写死了 openai_reasoning
    kwargs.pop("model_provider", None)
    thinking = kwargs.get("thinking", True)
    kwargs.pop("thinking", None)

    config = {
        "model": openai_settings.default_model,
        # 这种写法是用于向 OpenAI 兼容接口传递平台自定义参数,thinking.type：不是 OpenAI 标准格式，而是具体模型平台规定的扩展格式
        "extra_body": {"thinking": {"type": "enabled" if thinking else "disabled"}},
        "model_provider": "openai_reasoning",
    }
    config.update(kwargs)

    model = init_chat_model(**config)
    return model
