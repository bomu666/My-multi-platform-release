# -*- coding: utf-8 -*-
"""
多平台自媒体一键发布工具
支持：抖音、小红书、微信公众号、微博、快手、B站
"""

import asyncio
import os
import sys
from pathlib import Path

# 设置控制台编码
if sys.platform == 'win32':
    import io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8')

from playwright.async_api import async_playwright

# 配置文件路径
CONFIG_DIR = Path(__file__).parent / "browser_data"
CONFIG_DIR.mkdir(exist_ok=True)

# 文案内容
CONTENT = {
    "douyin": {
        "title": "2002年的歌现在听依然戳心",
        "body": """柴田淳《星の余韻》真的太温柔了

"幾千の愛の言葉くれるのなら、その言葉を言い終えるまでの時間、默ってただ鄰りに座っててくれるほうが今はずっと嬉しいけど"

比起千言万语，我更想要你安静地坐在我身边...

这首歌收录在专辑《オールトの雲》里，整整20多年了，现在听还是会被治愈

你们听过吗？评论区告诉我！

#柴田淳 #星の余韻 #日语歌 #老歌新听 #治愈 #宝藏歌曲""",
        "image": str(Path(__file__).parent / "星の余韻_封面.jpg"),
    },
    "xiaohongshu": {
        "title": "挖到宝！这首20年前的日语歌，听完想抬头看星星",
        "body": """今天被这首《星の余韻》狠狠治愈了

柴田淳的声音真的太温柔了，像月光一样轻轻洒下来～

这首歌收录在她2002年的专辑《オルトの雲》里，整整20多年过去了，现在听依然能感受到那种细腻的情感。

歌词里写着：

"もし今見てる星が存在しないなら、あなたが見てる星はあるのかな"

如果我此刻看见的星星已经不存在了，那你看见的那颗还在吗？

这种关于时空、思念的浪漫，真的太戳人了！

还有这句：

"幾千の愛の言葉くれるのなら、その言葉を言い終えるまでの時間、默ってただ鄰りに座っててくれるほうが今はずっと嬉しいけど"

比起千言万语，我更想要你安静地坐在我身边...

推荐大家在夜晚戴着耳机听，看着窗外的星空，感觉整个人都被温柔包围了～

你们还有什么私藏的日语老歌吗？评论区告诉我呀！

#柴田淳 #星の余韻 #日语老歌 #治愈系音乐 #私藏歌单 #夜晚听歌 #音乐分享 #宝藏歌曲""",
        "image": str(Path(__file__).parent / "星の余韻_封面.jpg"),
    },
    "wechat": {
        "title": "《星の余韻》：柴田淳用20年时光，写给星空的温柔情书",
        "body": """2002年，柴田淳发行了专辑《オルトの雲》，以荷兰天文学家命名的神秘星云为意象，构建出一个徘徊于生命终极命题的诗意宇宙。其中这首《星の余韻》，就像一颗被时光温柔包裹的星星，至今仍在夜空闪烁。

"もし今見てる星が存在しないなら、あなたが見てる星はあるのかな"

如果我此刻仰望的星星早已消逝，那你所见的那颗还在吗？

柴田淳的歌声里，总有一种透明的忧伤。她用"月""夜""梦""星"这些意象，编织出一个又一个关于思念与等待的故事。出道20多年，她依然用这种独特的温柔，打动着每一个听众的心。

"幾千の愛の言葉くれるのなら、その言葉を言い終えるまでの時間、默ってただ鄰りに座っててくれるほうが今はずっと嬉しいけど"

比起千言万语的爱语，我更想要你安静地坐在我身边。

这种克制的温柔，这种不言而喻的陪伴，或许才是最动人的告白。

在这个快节奏的时代，偶尔停下脚步，听听这首《星の余韻》吧。让那颗20年前的星星，照亮你此刻的心情。

戴上耳机，抬头看看夜空，也许你会发现，那些你以为已经消失的星星，其实一直都在。""",
        "image": str(Path(__file__).parent / "星の余韻_封面.jpg"),
    },
    "weibo": {
        "body": """如果此刻看见的星星早已消逝，那你看见的那颗还在吗？

柴田淳《星の余韻》，2002年发行至今，依然能温柔地击中人心。她的歌声像月光洒在海面，透明又忧伤。

"比起千言万语，我更想要你安静地坐在我身边。"

今晚，戴上耳机，抬头看看星星吧

#柴田淳# #星の余韻# #日语老歌# #治愈系音乐#""",
        "image": str(Path(__file__).parent / "星の余韻_封面.jpg"),
    },
    "kuaishou": {
        "body": """2002年的老歌了，现在听还是想哭。

柴田淳的《星の余韻》，歌词里说：如果我看见的星星已经不存在了，那你看见的那颗还在吗？

以前听不懂，现在懂了。有些东西，看不见了，但还在心里。

老歌就是有这种力量，越听越有味道。你们有那种听了很多年的老歌吗？评论区聊聊。

#老歌 #日语歌 #柴田淳 #星の余韻""",
        "image": str(Path(__file__).parent / "星の余韻_封面.jpg"),
    },
    "bilibili": {
        "title": "这首20年前的日语歌，听完想抬头看星星",
        "body": """今天被这首《星の余韻》狠狠治愈了

柴田淳的声音真的太温柔了，像月光一样轻轻洒下来～

这首歌收录在她2002年的专辑《オルトの雲》里，整整20多年过去了，现在听依然能感受到那种细腻的情感。

歌词里写着：

"もし今見てる星が存在しないなら、あなたが見てる星はあるのかな"

如果我此刻看见的星星已经不存在了，那你看见的那颗还在吗？

这种关于时空、思念的浪漫，真的太戳人了！

还有这句：

"幾千の愛の言葉くれるのなら、その言葉を言い終えるまでの時間、默ってただ鄰りに座っててくれるほうが今はずっと嬉しいけど"

比起千言万语，我更想要你安静地坐在我身边...

推荐大家在夜晚戴着耳机听，看着窗外的星空，感觉整个人都被温柔包围了～

你们还有什么私藏的日语老歌吗？评论区告诉我呀！

#柴田淳 #星の余韻 #日语老歌 #治愈系音乐 #私藏歌单 #夜晚听歌 #音乐分享 #宝藏歌曲""",
        "image": str(Path(__file__).parent / "星の余韻_封面.jpg"),
    },
}

# 平台登录地址
PLATFORM_URLS = {
    "douyin": "https://creator.douyin.com",
    "xiaohongshu": "https://creator.xiaohongshu.com",
    "wechat": "https://mp.weixin.qq.com",
    "weibo": "https://weibo.com",
    "kuaishou": "https://cp.kuaishou.com",
    "bilibili": "https://member.bilibili.com",
}


class MultiPlatformPublisher:
    def __init__(self):
        self.browser = None
        self.playwright = None

    async def init(self):
        self.playwright = await async_playwright().start()
        self.browser = await self.playwright.chromium.launch_persistent_context(
            user_data_dir=str(CONFIG_DIR / "browser_profile"),
            headless=False,
            viewport={"width": 1280, "height": 800},
            locale="zh-CN",
        )

    async def close(self):
        if self.browser:
            await self.browser.close()
        if self.playwright:
            await self.playwright.stop()

    async def open_all_platforms_for_login(self):
        print("\n" + "=" * 50)
        print("  浏览器登录模式")
        print("=" * 50)
        print("\n正在打开所有平台登录页面...")
        
        platforms = [
            ("抖音", PLATFORM_URLS["douyin"]),
            ("小红书", PLATFORM_URLS["xiaohongshu"]),
            ("微信公众号", PLATFORM_URLS["wechat"]),
            ("微博", PLATFORM_URLS["weibo"]),
            ("快手", PLATFORM_URLS["kuaishou"]),
            ("B站", PLATFORM_URLS["bilibili"]),
        ]
        
        for name, url in platforms:
            try:
                page = await self.browser.new_page()
                await page.goto(url, timeout=60000)
                print(f"  [OK] {name}: {url}")
            except Exception as e:
                print(f"  [失败] {name}: {e}")
        
        print("\n" + "=" * 50)
        print("所有平台已打开！请在各标签页中登录账号。")
        print("登录完成后，按回车返回主菜单。")
        print("=" * 50)
        input("\n按回车返回主菜单...")

    async def publish_to_douyin(self):
        print("\n" + "=" * 50)
        print("  抖音发布")
        print("=" * 50)
        
        page = await self.browser.new_page()
        
        try:
            print("正在打开抖音创作者中心...")
            await page.goto("https://creator.douyin.com/creator-micro/content/publish", timeout=60000)
            await page.wait_for_timeout(3000)
            
            print("\n请确保已登录抖音账号！")
            print("如果未登录，请在浏览器中扫码登录...")
            
            input("\n登录完成后按回车继续...")
            
            content = CONTENT["douyin"]
            
            print("\n正在填写内容...")
            
            print("内容已准备就绪！")
            print(f"\n标题: {content['title']}")
            print(f"正文: {content['body'][:50]}...")
            
            print("\n请在浏览器中手动完成发布操作。")
            input("\n发布完成后按回车继续...")
            
        except Exception as e:
            print(f"错误: {e}")
        finally:
            await page.close()

    async def publish_to_xiaohongshu(self):
        print("\n" + "=" * 50)
        print("  小红书发布")
        print("=" * 50)
        
        page = await self.browser.new_page()
        
        try:
            print("正在打开小红书创作者中心...")
            await page.goto("https://creator.xiaohongshu.com/publish/publish", timeout=60000)
            await page.wait_for_timeout(3000)
            
            print("\n请确保已登录小红书账号！")
            print("如果未登录，请在浏览器中扫码登录...")
            
            input("\n登录完成后按回车继续...")
            
            content = CONTENT["xiaohongshu"]
            
            print("\n正在填写内容...")
            
            try:
                upload_input = await page.query_selector('input[type="file"]')
                if upload_input and os.path.exists(content["image"]):
                    await upload_input.set_input_files(content["image"])
                    print("图片上传成功")
                    await page.wait_for_timeout(2000)
            except Exception as e:
                print(f"图片上传失败: {e}")
            
            try:
                title_input = await page.query_selector('input[placeholder*="标题"]')
                if title_input:
                    await title_input.fill(content["title"])
                    print("标题填写成功")
            except Exception as e:
                print(f"标题填写失败: {e}")
            
            try:
                body_input = await page.query_selector('div[contenteditable="true"]')
                if body_input:
                    await body_input.fill(content["body"])
                    print("正文填写成功")
            except Exception as e:
                print(f"正文填写失败: {e}")
            
            print("\n内容已自动填写！")
            print("请在浏览器中检查并点击发布按钮。")
            input("\n发布完成后按回车继续...")
            
        except Exception as e:
            print(f"错误: {e}")
        finally:
            await page.close()

    async def publish_to_wechat(self):
        print("\n" + "=" * 50)
        print("  微信公众号发布")
        print("=" * 50)
        
        page = await self.browser.new_page()
        
        try:
            print("正在打开微信公众号后台...")
            await page.goto("https://mp.weixin.qq.com", timeout=60000)
            await page.wait_for_timeout(3000)
            
            print("\n请确保已登录微信公众号！")
            print("如果未登录，请在浏览器中扫码登录...")
            
            input("\n登录完成后按回车继续...")
            
            print("\n正在新建图文...")
            
            try:
                new_article_btn = await page.query_selector('a:has-text("新建图文")')
                if new_article_btn:
                    await new_article_btn.click()
                    await page.wait_for_timeout(3000)
                    print("已打开图文编辑器")
            except Exception as e:
                print(f"打开编辑器失败: {e}")
                input("请手动点击'新建图文'，然后按回车继续...")
            
            content = CONTENT["wechat"]
            
            print("\n正在填写内容...")
            
            try:
                title_input = await page.query_selector('#title')
                if title_input:
                    await title_input.fill(content["title"])
                    print("标题填写成功")
            except Exception as e:
                print(f"标题填写失败: {e}")
            
            try:
                author_input = await page.query_selector('#author')
                if author_input:
                    await author_input.fill("音乐分享")
                    print("作者填写成功")
            except:
                pass
            
            try:
                frame = page.frame_locator('#ueditor_0')
                body_input = await frame.locator('body').element_handle()
                if body_input:
                    await body_input.fill(content["body"])
                    print("正文填写成功")
            except Exception as e:
                print(f"正文填写失败: {e}")
            
            print("\n内容已自动填写！")
            print("请在浏览器中检查、添加封面图，并保存或发布。")
            input("\n发布完成后按回车继续...")
            
        except Exception as e:
            print(f"错误: {e}")
        finally:
            await page.close()

    async def publish_to_weibo(self):
        print("\n" + "=" * 50)
        print("  微博发布")
        print("=" * 50)
        
        page = await self.browser.new_page()
        
        try:
            print("正在打开微博...")
            await page.goto("https://weibo.com", timeout=60000)
            await page.wait_for_timeout(3000)
            
            print("\n请确保已登录微博账号！")
            print("如果未登录，请在浏览器中登录...")
            
            input("\n登录完成后按回车继续...")
            
            content = CONTENT["weibo"]
            
            print("\n正在填写内容...")
            
            try:
                textarea = await page.query_selector('textarea[aria-label*="发布"]')
                if not textarea:
                    textarea = await page.query_selector('textarea')
                if textarea:
                    await textarea.fill(content["body"])
                    print("内容填写成功")
            except Exception as e:
                print(f"内容填写失败: {e}")
            
            print("\n内容已自动填写！")
            print("请在浏览器中检查并点击发布按钮。")
            input("\n发布完成后按回车继续...")
            
        except Exception as e:
            print(f"错误: {e}")
        finally:
            await page.close()

    async def publish_to_kuaishou(self):
        print("\n" + "=" * 50)
        print("  快手发布")
        print("=" * 50)
        
        page = await self.browser.new_page()
        
        try:
            print("正在打开快手创作者中心...")
            await page.goto("https://cp.kuaishou.com/article/publish/video", timeout=60000)
            await page.wait_for_timeout(3000)
            
            print("\n请确保已登录快手账号！")
            print("如果未登录，请在浏览器中登录...")
            
            input("\n登录完成后按回车继续...")
            
            content = CONTENT["kuaishou"]
            
            print("\n正在填写内容...")
            
            print("\n内容已准备就绪！")
            print(f"正文: {content['body'][:50]}...")
            
            print("\n请在浏览器中手动完成发布操作。")
            input("\n发布完成后按回车继续...")
            
        except Exception as e:
            print(f"错误: {e}")
        finally:
            await page.close()

    async def publish_to_bilibili(self):
        print("\n" + "=" * 50)
        print("  B站发布")
        print("=" * 50)
        
        page = await self.browser.new_page()
        
        try:
            print("正在打开B站创作中心...")
            await page.goto("https://member.bilibili.com/platform/home", timeout=60000)
            await page.wait_for_timeout(3000)
            
            print("\n请确保已登录B站账号！")
            print("如果未登录，请在浏览器中登录...")
            
            input("\n登录完成后按回车继续...")
            
            content = CONTENT["bilibili"]
            
            print("\n正在填写内容...")
            
            print("内容已准备就绪！")
            print(f"\n标题: {content['title']}")
            print(f"正文: {content['body'][:50]}...")
            
            print("\n请在浏览器中手动完成发布操作。")
            print("提示：B站需要上传视频文件，请手动操作。")
            input("\n发布完成后按回车继续...")
            
        except Exception as e:
            print(f"错误: {e}")
        finally:
            await page.close()


async def main():
    print("\n" + "=" * 50)
    print("  多平台自媒体一键发布工具")
    print("=" * 50)
    print("\n支持平台：")
    print("  1. 抖音")
    print("  2. 小红书")
    print("  3. 微信公众号")
    print("  4. 微博")
    print("  5. 快手")
    print("  6. B站")
    print("  7. 全部发布")
    print("  8. 浏览器登录模式（先登录各平台）")
    print("  0. 退出")
    print()
    
    publisher = MultiPlatformPublisher()
    
    try:
        await publisher.init()
        
        while True:
            choice = input("\n请选择要发布的平台 (0-8): ").strip()
            
            if choice == "0":
                break
            elif choice == "1":
                await publisher.publish_to_douyin()
            elif choice == "2":
                await publisher.publish_to_xiaohongshu()
            elif choice == "3":
                await publisher.publish_to_wechat()
            elif choice == "4":
                await publisher.publish_to_weibo()
            elif choice == "5":
                await publisher.publish_to_kuaishou()
            elif choice == "6":
                await publisher.publish_to_bilibili()
            elif choice == "7":
                await publisher.publish_to_douyin()
                await publisher.publish_to_xiaohongshu()
                await publisher.publish_to_wechat()
                await publisher.publish_to_weibo()
                await publisher.publish_to_kuaishou()
                await publisher.publish_to_bilibili()
            elif choice == "8":
                await publisher.open_all_platforms_for_login()
            else:
                print("无效选择，请重新输入")
        
        print("\n感谢使用！再见！")
        
    finally:
        await publisher.close()


if __name__ == "__main__":
    asyncio.run(main())
