---
name: "multi-platform-publisher"
description: "Publishes content to multiple social media platforms. Invoke when user needs to publish to multiple platforms or automate content distribution."
---

# Multi-Platform Publisher

Publishes content to multiple social media platforms including Douyin, Xiaohongshu, WeChat Official Account, Weibo, Kuaishou, and Bilibili.

## Features

- One-click publishing to 6 major platforms
- Browser automation with Playwright
- Login state persistence
- Platform-specific content formatting

## Usage

1. Run the publisher:
   ```bash
   py multi_platform_publisher.py
   ```

2. Select option 8 to log in to all platforms first
3. Then select platforms to publish

## Supported Platforms

| Platform | URL |
|----------|-----|
| 抖音 | https://creator.douyin.com |
| 小红书 | https://creator.xiaohongshu.com |
| 微信公众号 | https://mp.weixin.qq.com |
| 微博 | https://weibo.com |
| 快手 | https://cp.kuaishou.com |
| B站 | https://member.bilibili.com |
