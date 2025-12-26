# 🎙️ Seiyuu Twitter Bot（声优推特机器人）

[![GitHub](https://img.shields.io/badge/GitHub-Sayokia-blue?style=flat&logo=github)](https://github.com/Sayokia/seiyuu-twitter-bot)
[![License](https://img.shields.io/badge/license-GPL--3.0-green)](LICENSE)
[![NoneBot2](https://img.shields.io/badge/NoneBot2-2.0+-red)](https://nonebot.dev/)

> 🎯 专为订阅日本女声优推特而设计的 QQ 机器人
> 
> 基于 [ELF_RSS](https://github.com/Quan666/ELF_RSS) 二次开发

---

## ✨ 功能特性

- 📡 **推特订阅** - 实时监控声优推特更新
- 🖼️ **媒体转发** - 自动转发图片和视频预览
- 🌏 **自动翻译** - 日语推文自动翻译成中文
- 🚀 **无需 API** - 通过 RSSHub 获取推特数据，无需申请 Twitter API
- 📱 **多群支持** - 支持 QQ群、QQ频道、私聊

---

## 🚀 快速开始

### 1. 克隆项目

```bash
git clone https://github.com/Sayokia/seiyuu-twitter-bot.git
cd seiyuu-twitter-bot
```

### 2. 安装依赖

```bash
pip install -r requirements.txt
```

### 3. 配置环境

复制配置文件并修改：

```bash
cp .env.dev .env
```

编辑 `.env` 文件，配置以下内容：

```ini
SUPERUSERS=["你的QQ号"]
RSS_PROXY=http://127.0.0.1:7890
BAIDU_ID=你的百度翻译APP_ID
BAIDU_KEY=你的百度翻译密钥
```

### 4. 启动机器人

```bash
nb run
```

---

## 📖 使用方法

### 添加声优订阅

```
@机器人 add 花泽香菜 twitter/user/hanazawa_staff
```

### 开启翻译

```
@机器人 change 花泽香菜 -tl=1
```

### 查看订阅列表

```
@机器人 showall
```

### 删除订阅

```
@机器人 deldy 花泽香菜
```

---

## 🎯 热门声优订阅

| 声优 | 订阅命令 |
|------|---------|
| 花泽香菜 | `add 花泽香菜 twitter/user/hanazawa_staff` |
| 水濑祈 | `add 水濑祈 twitter/user/inoriminase` |
| 上坂堇 | `add 上坂堇 twitter/user/Uesaka_Official` |
| 雨宫天 | `add 雨宫天 twitter/user/amamiyastaff` |
| 小仓唯 | `add 小仓唯 twitter/user/YUI_STAFF_PR` |

> 更多声优账号请查看 [声优订阅配置指南](docs/声优订阅配置指南.md)

---

## 📚 详细文档

- [部署教程](docs/部署教程.md)
- [使用教程](docs/2.0%20使用教程.md)
- [声优订阅配置指南](docs/声优订阅配置指南.md)
- [常见问题](docs/常见问题.md)

---

## 🙏 致谢

- [ELF_RSS](https://github.com/Quan666/ELF_RSS) - 原项目
- [RSSHub](https://github.com/DIYgod/RSSHub) - RSS 订阅源
- [NoneBot2](https://github.com/nonebot/nonebot2) - 机器人框架

---

## 📄 许可证

本项目基于 [GPL-3.0](LICENSE) 许可证开源。

