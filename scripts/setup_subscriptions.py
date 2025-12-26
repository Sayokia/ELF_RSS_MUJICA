#!/usr/bin/env python3
"""
Ave Mujica 声优 & BanG Dream! 订阅配置脚本
自动添加订阅到 rss.json
"""
import json
from pathlib import Path

DATA_PATH = Path(__file__).parent.parent / "data"
JSON_PATH = DATA_PATH / "rss.json"

# ============================================================
# Ave Mujica 声优 5人 + BanG Dream! 官方 + 反田葉月
# ============================================================
SUBSCRIPTIONS = [
    # Ave Mujica 声优 5人
    {
        "name": "佐々木李子",  # 三角初華/ドロリス
        "url": "twitter/user/sasakirico",
        "group_id": [],  # 需要填写群号
        "user_id": [],
        "guild_channel_id": [],
        "time": "3",
        "translation": True,  # 开启翻译
        "img_proxy": True,
        "only_title": False,
        "only_pic": False,
        "only_has_pic": False,
        "download_pic": False,
        "cookies": "",
        "down_torrent": False,
        "down_torrent_keyword": "",
        "black_keyword": "",
        "is_open_upload_group": True,
        "duplicate_filter_mode": ["link"],
        "max_image_number": 9,
        "content_to_remove": None,
        "stop": False,
        "pikpak_offline": False,
        "pikpak_path_key": "",
        "send_forward_msg": False,
    },
    {
        "name": "渡瀬結月",  # 若葉睦/モーティス
        "url": "twitter/user/Watase_Yuzuki",
        "group_id": [],
        "user_id": [],
        "guild_channel_id": [],
        "time": "3",
        "translation": True,
        "img_proxy": True,
        "only_title": False,
        "only_pic": False,
        "only_has_pic": False,
        "download_pic": False,
        "cookies": "",
        "down_torrent": False,
        "down_torrent_keyword": "",
        "black_keyword": "",
        "is_open_upload_group": True,
        "duplicate_filter_mode": ["link"],
        "max_image_number": 9,
        "content_to_remove": None,
        "stop": False,
        "pikpak_offline": False,
        "pikpak_path_key": "",
        "send_forward_msg": False,
    },
    {
        "name": "岡田夢以",  # 八幡海鈴/ティモリス
        "url": "twitter/user/okada_mei0519",
        "group_id": [],
        "user_id": [],
        "guild_channel_id": [],
        "time": "3",
        "translation": True,
        "img_proxy": True,
        "only_title": False,
        "only_pic": False,
        "only_has_pic": False,
        "download_pic": False,
        "cookies": "",
        "down_torrent": False,
        "down_torrent_keyword": "",
        "black_keyword": "",
        "is_open_upload_group": True,
        "duplicate_filter_mode": ["link"],
        "max_image_number": 9,
        "content_to_remove": None,
        "stop": False,
        "pikpak_offline": False,
        "pikpak_path_key": "",
        "send_forward_msg": False,
    },
    {
        "name": "米澤茜",  # 祐天寺にゃむ/アモーリス
        "url": "twitter/user/yonezawa_akane",
        "group_id": [],
        "user_id": [],
        "guild_channel_id": [],
        "time": "3",
        "translation": True,
        "img_proxy": True,
        "only_title": False,
        "only_pic": False,
        "only_has_pic": False,
        "download_pic": False,
        "cookies": "",
        "down_torrent": False,
        "down_torrent_keyword": "",
        "black_keyword": "",
        "is_open_upload_group": True,
        "duplicate_filter_mode": ["link"],
        "max_image_number": 9,
        "content_to_remove": None,
        "stop": False,
        "pikpak_offline": False,
        "pikpak_path_key": "",
        "send_forward_msg": False,
    },
    {
        "name": "高尾奏音",  # 豊川祥子/オブリビオニス
        "url": "twitter/user/Kanon_Takao",
        "group_id": [],
        "user_id": [],
        "guild_channel_id": [],
        "time": "3",
        "translation": True,
        "img_proxy": True,
        "only_title": False,
        "only_pic": False,
        "only_has_pic": False,
        "download_pic": False,
        "cookies": "",
        "down_torrent": False,
        "down_torrent_keyword": "",
        "black_keyword": "",
        "is_open_upload_group": True,
        "duplicate_filter_mode": ["link"],
        "max_image_number": 9,
        "content_to_remove": None,
        "stop": False,
        "pikpak_offline": False,
        "pikpak_path_key": "",
        "send_forward_msg": False,
    },
    # BanG Dream! 官方账号
    {
        "name": "BanGDream官方",
        "url": "twitter/user/bang_dream_info",
        "group_id": [],
        "user_id": [],
        "guild_channel_id": [],
        "time": "5",
        "translation": True,
        "img_proxy": True,
        "only_title": False,
        "only_pic": False,
        "only_has_pic": False,
        "download_pic": False,
        "cookies": "",
        "down_torrent": False,
        "down_torrent_keyword": "",
        "black_keyword": "",
        "is_open_upload_group": True,
        "duplicate_filter_mode": ["link"],
        "max_image_number": 9,
        "content_to_remove": None,
        "stop": False,
        "pikpak_offline": False,
        "pikpak_path_key": "",
        "send_forward_msg": False,
    },
    {
        "name": "ガルパ官方",  # BanG Dream! GBP
        "url": "twitter/user/bang_dream_gbp",
        "group_id": [],
        "user_id": [],
        "guild_channel_id": [],
        "time": "5",
        "translation": True,
        "img_proxy": True,
        "only_title": False,
        "only_pic": False,
        "only_has_pic": False,
        "download_pic": False,
        "cookies": "",
        "down_torrent": False,
        "down_torrent_keyword": "",
        "black_keyword": "",
        "is_open_upload_group": True,
        "duplicate_filter_mode": ["link"],
        "max_image_number": 9,
        "content_to_remove": None,
        "stop": False,
        "pikpak_offline": False,
        "pikpak_path_key": "",
        "send_forward_msg": False,
    },
    # 反田葉月
    {
        "name": "反田葉月",
        "url": "twitter/user/tanda_hazuki",
        "group_id": [],
        "user_id": [],
        "guild_channel_id": [],
        "time": "3",
        "translation": True,
        "img_proxy": True,
        "only_title": False,
        "only_pic": False,
        "only_has_pic": False,
        "download_pic": False,
        "cookies": "",
        "down_torrent": False,
        "down_torrent_keyword": "",
        "black_keyword": "",
        "is_open_upload_group": True,
        "duplicate_filter_mode": ["link"],
        "max_image_number": 9,
        "content_to_remove": None,
        "stop": False,
        "pikpak_offline": False,
        "pikpak_path_key": "",
        "send_forward_msg": False,
    },
]


def setup_subscriptions(group_id: str = None, user_id: str = None):
    """设置订阅"""
    DATA_PATH.mkdir(parents=True, exist_ok=True)
    
    # 读取现有订阅
    existing = []
    if JSON_PATH.exists():
        with open(JSON_PATH, "r", encoding="utf-8") as f:
            try:
                data = json.load(f)
                existing = data.get("_default", {}).values() if "_default" in data else []
            except json.JSONDecodeError:
                existing = []
    
    existing_names = {sub.get("name") for sub in existing}
    
    # 添加新订阅
    new_subs = []
    for sub in SUBSCRIPTIONS:
        if sub["name"] not in existing_names:
            if group_id:
                sub["group_id"] = [group_id]
            if user_id:
                sub["user_id"] = [user_id]
            new_subs.append(sub)
            print(f"✅ 添加订阅: {sub['name']} ({sub['url']})")
        else:
            print(f"⏭️ 跳过已存在: {sub['name']}")
    
    if new_subs:
        # 合并订阅
        all_subs = list(existing) + new_subs
        
        # 写入 TinyDB 格式
        db_data = {"_default": {str(i+1): sub for i, sub in enumerate(all_subs)}}
        with open(JSON_PATH, "w", encoding="utf-8") as f:
            json.dump(db_data, f, ensure_ascii=False, indent=4)
        
        print(f"\n🎉 成功添加 {len(new_subs)} 个订阅！")
    else:
        print("\n📋 没有新订阅需要添加")
    
    return new_subs


def print_subscription_list():
    """打印订阅列表"""
    print("\n" + "=" * 60)
    print("📋 Ave Mujica & BanG Dream! 订阅列表")
    print("=" * 60)
    
    print("\n🎸 Ave Mujica 声优 5人:")
    for sub in SUBSCRIPTIONS[:5]:
        print(f"   • {sub['name']}: twitter/user/{sub['url'].split('/')[-1]}")
    
    print("\n🎵 BanG Dream! 官方:")
    for sub in SUBSCRIPTIONS[5:7]:
        print(f"   • {sub['name']}: twitter/user/{sub['url'].split('/')[-1]}")
    
    print("\n🎤 其他声优:")
    for sub in SUBSCRIPTIONS[7:]:
        print(f"   • {sub['name']}: twitter/user/{sub['url'].split('/')[-1]}")
    
    print("\n" + "=" * 60)


if __name__ == "__main__":
    print_subscription_list()
    
    print("\n请输入要订阅到的 QQ 群号 (留空则不设置群号):")
    group_id = input().strip() or None
    
    print("请输入要订阅到的 QQ 号 (留空则不设置):")
    user_id = input().strip() or None
    
    setup_subscriptions(group_id, user_id)
    
    print("\n💡 提示: 启动机器人后，可以在 QQ 中使用以下命令管理订阅:")
    print("   @机器人 showall  - 查看所有订阅")
    print("   @机器人 show 订阅名  - 查看订阅详情")
    print("   @机器人 change 订阅名 -qun=群号  - 添加群订阅")

