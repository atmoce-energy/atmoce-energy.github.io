# 能源数字化每日简报

每日简报全文放在 `site/archive/YYYY-MM-DD.html`。推送到 main 后，GitHub Actions 运行 `build.py` 生成今日简报（index.html）和欧洲 / 亚太 / 澳新 / 中东非往期分页（取最近 7 天），再部署到 GitHub Pages。

## 全球能源事故（永久保存）

事故记录放在 `site/incidents/YYYY-MM-DD.html`，**不随 7 天清理删除**。`build.py` 把全部事故页按日期倒序汇总成 `incidents.html`（导航第 6 个标签"全球能源事故"）。
当天有值得播报的能源安全事故时，定时任务同时：① 在当天的 `site/archive/YYYY-MM-DD.html` 末尾加 `<h2 class="region">全球能源事故</h2>` 及对应条目；② 写入 `site/incidents/YYYY-MM-DD.html`（每条含原因、后果、影响、处置、行业意义）。没有事故的日子两处都不写。
