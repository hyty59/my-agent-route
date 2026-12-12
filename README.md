# my-agent-route

个人跨端代理例外规则仓库，配合 [AgentRoute](https://github.com/ryuu-restart/agent-route) 使用，让 **Clash Verge Rev（Mihomo）**、**Loon**、**Shadowrocket（小火箭）** 三端共用同一份自定义直连/代理例外规则。

> 本仓库仅包含公开域名例外，不包含任何订阅链接、节点信息、凭据或证书。

## 日常怎么添加新域名？（10 秒三端同步）

只需要在 GitHub 网页直接编辑根目录的纯文本文件（每行一个域名，支持 `#` 注释）：
- **`direct.txt`**：个人强制直连域名（例如未收录的国内高校/教务网站）
- **`proxy.txt`**：个人强制代理域名（例如把原本直连的 `apple.com` 改走代理）
- **`reject.txt`**：个人屏蔽域名（可选）

保存提交后，GitHub Actions 会在约 10 秒内自动生成并更新 `mihomo/*.yaml` 和 `surge/*.list` 两套格式。

## 客户端订阅直链

### 1. Clash Verge Rev / Mihomo（`behavior: domain`, `format: yaml`）
- 个人代理：`https://raw.githubusercontent.com/hyty59/my-agent-route/main/mihomo/my-proxy.yaml`
- 个人直连：`https://raw.githubusercontent.com/hyty59/my-agent-route/main/mihomo/my-direct.yaml`
- 个人屏蔽：`https://raw.githubusercontent.com/hyty59/my-agent-route/main/mihomo/my-reject.yaml`

### 2. Loon & Shadowrocket / 小火箭（共用 Surge 格式 `.list`）
- 个人代理：`https://raw.githubusercontent.com/hyty59/my-agent-route/main/surge/my-proxy.list`
- 个人直连：`https://raw.githubusercontent.com/hyty59/my-agent-route/main/surge/my-direct.list`
- 个人屏蔽：`https://raw.githubusercontent.com/hyty59/my-agent-route/main/surge/my-reject.list`
