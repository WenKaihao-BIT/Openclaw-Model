# Email Skill - QQ邮箱 SMTP 发送

## 功能
- 使用 Python smtplib 发送邮件
- 支持 SSL/TLS 加密
- 敏感信息加密存储

## 配置
- SMTP 服务器: smtp.qq.com
- 端口: 465 (SSL)
- 发件邮箱: 2466173929@qq.com

## 使用方式
调用 `scripts/send_email.py` 脚本发送邮件：
```bash
python scripts/send_email.py --to "收件人邮箱" --subject "主题" --body "正文"
```

## 安全提示
- 授权码已加密存储在 `config/email_credentials.enc`
- 请勿在公开场合分享授权码
