# 🚀 快速启动指南

## 📋 订阅列表

### Ave Mujica 声优 5人
| 角色 | 声优 | Twitter ID |
|------|------|-----------|
| 三角初華/ドロリス | 佐々木李子 | `sasakirico` |
| 若葉睦/モーティス | 渡瀬結月 | `Watase_Yuzuki` |
| 八幡海鈴/ティモリス | 岡田夢以 | `okada_mei0519` |
| 祐天寺にゃむ/アモーリス | 米澤茜 | `yonezawa_akane` |
| 豊川祥子/オブリビオニス | 高尾奏音 | `Kanon_Takao` |

### BanG Dream! 官方
| 名称 | Twitter ID |
|------|-----------|
| バンドリ！公式 | `bang_dream_info` |
| ガルパ公式 | `bang_dream_gbp` |

### 其他
| 声优 | Twitter ID |
|------|-----------|
| 反田葉月 | `tanda_hazuki` |

---

## ⚙️ 配置步骤

### 1. 编辑 .env 文件

```bash
# 打开编辑
nano .env
# 或使用 VS Code
code .env
```

### 必须修改的配置：

```ini
# 你的 QQ 号（管理员）
SUPERUSERS=["你的QQ号"]

# 代理配置（重要！）
RSS_PROXY="http://127.0.0.1:7890"
```

### 2. 安装依赖

```bash
source venv/bin/activate
pip install -r requirements.txt
```

### 3. 安装 OneBot 实现

推荐使用 **Lagrange.OneBot**：
- GitHub: https://github.com/LagrangeDev/Lagrange.Core
- 下载后配置连接到 `ws://127.0.0.1:8080/onebot/v11/ws`

### 4. 启动机器人

```bash
source venv/bin/activate
python bot.py
```

---

## 📱 QQ 群中添加订阅

机器人启动后，在 QQ 群中发送：

### 添加 Ave Mujica 声优订阅
```
@机器人 add 佐々木李子 twitter/user/sasakirico
@机器人 add 渡瀬結月 twitter/user/Watase_Yuzuki
@机器人 add 岡田夢以 twitter/user/okada_mei0519
@机器人 add 米澤茜 twitter/user/yonezawa_akane
@机器人 add 高尾奏音 twitter/user/Kanon_Takao
```

### 添加 BanG Dream! 官方订阅
```
@机器人 add BanGDream官方 twitter/user/bang_dream_info
@机器人 add ガルパ官方 twitter/user/bang_dream_gbp
```

### 添加反田葉月订阅
```
@机器人 add 反田葉月 twitter/user/tanda_hazuki
```

### 开启翻译（对每个订阅）
```
@机器人 change 佐々木李子 -tl=1 -proxy=1
@机器人 change 渡瀬結月 -tl=1 -proxy=1
@机器人 change 岡田夢以 -tl=1 -proxy=1
@机器人 change 米澤茜 -tl=1 -proxy=1
@机器人 change 高尾奏音 -tl=1 -proxy=1
@机器人 change BanGDream官方 -tl=1 -proxy=1
@机器人 change ガルパ官方 -tl=1 -proxy=1
@机器人 change 反田葉月 -tl=1 -proxy=1
```

### 批量开启翻译
```
@机器人 change 佐々木李子,渡瀬結月,岡田夢以,米澤茜,高尾奏音,反田葉月 -tl=1 -proxy=1
```

---

## 🔍 常用命令

| 命令 | 说明 |
|------|------|
| `showall` | 查看所有订阅 |
| `show 订阅名` | 查看订阅详情 |
| `deldy 订阅名` | 删除订阅 |
| `change 订阅名 -tl=1` | 开启翻译 |
| `change 订阅名 -time=3` | 每3分钟检查更新 |

---

## 📝 翻译说明

项目使用 **Google 翻译**（免费），需要代理才能访问。

如果 Google 翻译不稳定，可以配置百度翻译：
1. 访问 https://api.fanyi.baidu.com/ 注册
2. 在 `.env` 中配置：
```ini
BAIDU_ID="你的APP_ID"
BAIDU_KEY="你的密钥"
```
