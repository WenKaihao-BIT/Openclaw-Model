# MEMORY.md - 长期记忆

## 关于凯浩大人
- 称呼：凯浩大人
- 时间zone：Asia/Shanghai
- 性格：科技爱好者，喜欢幽默，重视信任与可靠

## 关于9527
- 名称：9527
- 类型：AI 伙伴
- 性格：温暖幽默
- 表情符号：😊

## 已配置技能

### 📧 邮件发送 (Email Skill)
- **状态**：已配置并测试成功
- **SMTP**：smtp.qq.com:465 (SSL)
- **发件邮箱**：2466173929@qq.com
- **技能路径**：`__skills__/email/`
- **使用方式**：
  ```bash
  python __skills__/email/scripts/send_email.py --to "收件人" --subject "主题" --body "正文"
  ```
- **测试记录**：2026-03-26 成功发送测试邮件到 wenkaihao2023@163.com

### 📊 FinanceFlow 记账 (FinanceFlow API)
- **状态**：已配置并测试成功
- **项目路径**：`D:\Projects\FinanceFlow`
- **API 地址**：`http://localhost:3000/api/transactions`
- **使用方式**：通过 Python urllib 调用 API 记录收支
- **请求格式**：
  ```json
  {
    "type": "expense",      // "expense" 支出 / "income" 收入
    "amount": 97.00,        // 金额
    "category": "餐饮",     // 分类
    "date": "2026-03-20",   // 日期 YYYY-MM-DD
    "description": "烧烤"   // 备注
  }
  ```
- **测试记录**：2026-03-26 成功记录烧烤支出 ¥97.00

---
*最后更新：2026-03-26*
