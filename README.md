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
