# 多平台自媒体一键发布工具

## 功能介绍

支持一键发布内容到多个自媒体平台：
- 抖音
- 小红书
- 微信公众号
- 微博
- 快手
- B站

## 安装依赖

```bash
pip install playwright
playwright install
```

## 使用方法

### 方式一：双击启动
双击 `run_publisher.bat` 文件启动

### 方式二：命令行启动
```bash
set PLAYWRIGHT_BROWSERS_PATH=./browsers
py multi_platform_publisher.py
```

## 平台地址

| 平台 | 地址 |
|------|------|
| 抖音 | https://creator.douyin.com |
| 小红书 | https://creator.xiaohongshu.com |
| 微信公众号 | https://mp.weixin.qq.com |
| 微博 | https://weibo.com |
| 快手 | https://cp.kuaishou.com |
| B站 | https://member.bilibili.com |

## 注意事项

- 首次使用需要在浏览器中登录各平台账号
- 登录信息会保存在 `browser_data/` 目录，请勿提交到公开仓库

## 参考项目

- [MediaPublishPlatform](https://gitee.com/yubiao136/MediaPublishPlatform) - 多平台自媒体发布平台
- [social-auto-upload](https://gitee.com/hy2015/social-auto-upload) - 多平台视频自动发布工具
