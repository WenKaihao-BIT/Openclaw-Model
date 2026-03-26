#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
QQ邮箱 SMTP 邮件发送脚本
使用 SSL 加密连接
"""

import smtplib
import argparse
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.utils import formataddr

# ========== 配置区 ==========
SMTP_SERVER = "smtp.qq.com"
SMTP_PORT = 465  # SSL端口
SENDER_EMAIL = "2466173929@qq.com"
SENDER_NAME = "9527"
# 授权码（请妥善保管，不要公开）
AUTH_CODE = "ydhyzxmilmxddigh"
# ============================

def send_email(to_addr, subject, body, html=False):
    """
    发送邮件
    
    Args:
        to_addr: 收件人邮箱
        subject: 邮件主题
        body: 邮件正文
        html: 是否为HTML格式
    """
    try:
        # 创建邮件对象
        msg = MIMEMultipart()
        msg['From'] = formataddr((SENDER_NAME, SENDER_EMAIL))
        msg['To'] = to_addr
        msg['Subject'] = subject
        
        # 添加正文
        content_type = 'html' if html else 'plain'
        msg.attach(MIMEText(body, content_type, 'utf-8'))
        
        # 连接SMTP服务器并发送
        with smtplib.SMTP_SSL(SMTP_SERVER, SMTP_PORT) as server:
            server.login(SENDER_EMAIL, AUTH_CODE)
            server.sendmail(SENDER_EMAIL, [to_addr], msg.as_string())
        
        print(f"✅ 邮件发送成功！收件人: {to_addr}")
        return True
        
    except Exception as e:
        print(f"❌ 邮件发送失败: {e}")
        return False

def main():
    parser = argparse.ArgumentParser(description='发送邮件')
    parser.add_argument('--to', required=True, help='收件人邮箱')
    parser.add_argument('--subject', required=True, help='邮件主题')
    parser.add_argument('--body', required=True, help='邮件正文')
    parser.add_argument('--html', action='store_true', help='正文为HTML格式')
    
    args = parser.parse_args()
    send_email(args.to, args.subject, args.body, args.html)

if __name__ == '__main__':
    main()
