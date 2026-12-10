# 搭建一个基础agent

###

认识docker-compose

# docker-compose :/Users/upupup/Desktop/study/my-practice/ai-infrastructure/docker-compose.yml

容器之间如何通信：加入到同一个网络中
每个容器的环境变量不一样：手动设置
容器之间存在依赖：记住依赖先后顺序，依次启动。

docker-compose.yml 就是用来解决上面这些问题的，让用户更加方便的统一管理多个容器
assert/image.png ：docker-compose 里面 name + volumes = 最终docker上卷柜的名称

services: 里面每一个对应一个容器：assert/image-1.png

每个容器通过建立各自的数据库实例实现隔离

# 创建并在后台启动所有容器

docker compose up -d

应用新的环境变量：

# 重新创建并在后台启动所有容器

docker compose up -d --force-recreate

###

# AI网关服务选型。类似于百炼平台，直接用百炼平台就相当于和百炼平台绑定了

哪里便宜往哪里迁

为什么需要网关：

【
接口不统一
并发量超过供应商阈值 ： 模型最多支持同一时间有2500个请求正在处理，超过会报错
供应商服务挂了
供应商模型更新导致模型不可用了怎么办
成本超过上限怎么办
错误怎么重试
如何随意切换你想要的模型
】

模型服务商

客户端后面和网关打交道就行了，网关会去请求对应的模型

Ai网关服务：

个人/团队/第三方中转站

中转站:推荐 New API
codex切换模型：直接连个人网关，网关自己会去切 OmniRoute

企业级网关：
LiteLLM ： 完善、成熟
Bifrost : 高性能，轻量，还不太成熟，比较新
Higress ：阿里的通用型网关（不限于AI)，功能还不完善

还有托管的网关服务： 比如阿里云AI网关

### 兼容性问题

供应商 -> 请求非官方模型 -> 二次转换

langchain provider -> 网关（LitLLM) -> 上游供应商（百炼、火山引擎）-> 真正需要调用的模型（deepseek 、chatgpt)

这个过程中某个厂商更新了，但是请求的不知道，所以请求的时候就有问题等等。

约定：
统一接口风格。都用chat Completion
