# 🤖 QQ 机器人配置指南

本指南帮助你配置 OneBot 实现，将推特内容转发到 QQ 群。

## 当前状态

✅ NoneBot2 服务器已启动：`http://0.0.0.0:8080`  
✅ ELF_RSS2 插件已加载  
✅ 订阅已配置（转发到群 **883234938**）

## 需要配置的 OneBot 实现

### 方案 1：NapCatQQ（推荐，最新维护）

NapCatQQ 是基于 NTQQ 的现代协议端实现，稳定可靠。

#### 下载地址
- **GitHub Releases**: https://github.com/NapNeko/NapCatQQ/releases
- **文档**: https://napneko.github.io/

#### macOS 安装步骤

1. **下载 NapCatQQ**
   - 访问 https://github.com/NapNeko/NapCatQQ/releases
   - 下载 `NapCat.Shell.zip`（通用版）

2. **安装 QQNT**
   - 下载安装最新版 QQ（QQNT 架构）
   - https://im.qq.com/download

3. **解压并运行 NapCatQQ**
   ```bash
   cd ~/Desktop/X/napcat
   unzip NapCat.Shell.zip
   # 按照解压后的 README 操作
   ```

4. **配置连接到 NoneBot**
   
   创建/编辑 `onebot11.json` 配置文件：
   ```json
   {
     "network": {
       "websocketServers": [],
       "websocketClients": [
         {
           "enable": true,
           "url": "ws://127.0.0.1:8080/onebot/v11/ws",
           "reconnectInterval": 5000,
           "heartInterval": 30000
         }
       ],
       "httpServers": [],
       "httpClients": []
     }
   }
   ```

5. **扫码登录 QQ**

---

### 方案 2：Docker 部署（适合服务器）

```bash
# 创建工作目录
mkdir -p ~/napcat && cd ~/napcat

# 使用 Docker 运行
docker run -d \
  --name napcat \
  -e NAPCAT_GID=$(id -g) \
  -e NAPCAT_UID=$(id -u) \
  -p 6099:6099 \
  -v ./config:/app/.config/QQ \
  -v ./data:/app/napcat \
  --restart always \
  mlikiowa/napcat-docker:latest
```

访问 `http://localhost:6099/webui` 进行配置。

---

### 方案 3：LLOneBot（QQ 插件方式）

如果你使用的是 Windows，可以考虑 LLOneBot：
- https://github.com/LLOneBot/LLOneBot

---

## 配置完成后

1. 确保 NoneBot2 服务器运行中（端口 8080）
2. 启动你选择的 OneBot 实现
3. QQ 登录成功后，机器人会自动连接

### 验证连接

当 OneBot 成功连接时，你会在 NoneBot 日志中看到：
```
[INFO] websocket | WebSocket Connection from xxx accepted
```

### 测试命令

在 QQ 中向机器人发送：
```
/rsshub
```

应该会返回订阅列表。

---

## 当前订阅列表

| 序号 | 名称 | Twitter | 群号 |
|------|------|---------|------|
| 1 | 佐々木李子 | @sasakirico | 883234938 |
| 2 | 渡瀬結月 | @Watase_Yuzuki | 883234938 |
| 3 | 岡田夢以 | @okada_mei0519 | 883234938 |
| 4 | 米澤茜 | @yonezawa_akane | 883234938 |
| 5 | 高尾奏音 | @Kanon_Takao | 883234938 |
| 6 | BanGDream官方 | @bang_dream_info | 883234938 |
| 7 | ガルパ官方 | @bang_dream_gbp | 883234938 |
| 8 | 反田葉月 | @tanda_hazuki | 883234938 |

---

## 常见问题

### Q: 代理配置在哪里？
A: 已在 `.env` 文件中配置：`RSS_PROXY="http://127.0.0.1:7890"`

### Q: 如何修改订阅？
A: 编辑 `data/rss.json` 文件，或使用 QQ 命令：
- 添加订阅：`/add 订阅名 twitter/user/用户名 -g 群号 -t -tl`
- 删除订阅：`/deldy 订阅名`
- 查看订阅：`/rsshub`

### Q: 翻译不工作？
A: 确保代理正常工作，Google 翻译需要能访问 Google 服务。

---

## 快速启动命令

```bash
# 启动 NoneBot 服务器
cd /Users/yanlin.zhu/Desktop/X/seiyuu-twitter-bot
source venv/bin/activate
python bot.py
```

服务将在 `http://0.0.0.0:8080` 运行。

