"""檢查 Anthropic 是否推出比目前使用版本更新的 Sonnet 模型。

只查詢模型清單，不產生任何內容，因此不花 token 費用。
有新模型時把 Issue 的標題與內容寫入檔案，由 workflow 建立 Issue 通知。
"""
import os
import re
import sys
from pathlib import Path

import anthropic

POST_SCRIPT = Path("scripts/generate_post.py")


def current_model():
    m = re.search(r'^MODEL = "([^"]+)"', POST_SCRIPT.read_text(encoding="utf-8"), re.MULTILINE)
    if not m:
        print("錯誤：在 generate_post.py 找不到 MODEL 設定")
        sys.exit(1)
    return m.group(1)


def find_newer(models, current):
    """回傳 (比目前模型更新的 Sonnet 清單（新到舊）, 目前模型是否仍在清單中)"""
    sonnets = sorted(
        (m for m in models if m.id.startswith("claude-sonnet-")),
        key=lambda m: m.created_at,
        reverse=True,
    )
    using = next((m for m in sonnets if m.id == current), None)
    if using is None:
        return sonnets[:1], False
    return [m for m in sonnets if m.created_at > using.created_at], True


def main():
    current = current_model()
    client = anthropic.Anthropic(api_key=os.environ["ANTHROPIC_API_KEY"])
    newer, available = find_newer(list(client.models.list(limit=100)), current)

    if not newer:
        print(f"目前使用 {current}，沒有更新的 Sonnet 模型")
        return

    latest = newer[0]
    print(f"目前使用 {current}，發現新模型 {latest.id}")
    warning = "" if available else f"\n**注意：`{current}` 已不在可用模型清單中，每日文章可能會產生失敗，請盡快更換。**\n"
    body = f"""目前使用：`{current}`
最新 Sonnet：`{latest.id}`（{latest.display_name}，{latest.created_at:%Y-%m-%d} 推出）
{warning}
### 更新前先確認
- 價格：https://platform.claude.com/docs/en/about-claude/pricing
- 遷移指南（有沒有不相容的改動）：https://platform.claude.com/docs/en/about-claude/models/overview

### 要更新
把 `scripts/generate_post.py` 的 `MODEL` 改成 `"{latest.id}"`，commit 並 push，隔天的文章就會使用新模型。

### 不更新
直接關閉這個 Issue，同一個模型不會再通知。
"""
    Path("issue_title.txt").write_text(f"有新的 Sonnet 模型：{latest.id}", encoding="utf-8")
    Path("issue_body.md").write_text(body, encoding="utf-8")


if __name__ == "__main__":
    main()
