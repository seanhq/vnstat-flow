# vnStat Flow

中文网络流量面板，适用于通过 Linux 出口转发 IPv4 流量的多个节点。页面支持按来源比较、下载和上传趋势、网卡视图与历史明细。使用 [vergoh/vnstat-docker](https://github.com/vergoh/vnstat-docker) 的镜像和 JSON 接口，独立提供面板和来源统计，不修改上游镜像。

## 面板预览

以下截图使用模拟数据生成，节点、时间和流量均为示例。

### 桌面端

![桌面端的来源占比、节点卡片与上传下载趋势](docs/desktop.png)

### 手机端

<img src="docs/mobile.png" alt="手机端的节点列表和流量趋势" width="360">

## 实时预览

当前分支每约 2 秒更新选中来源或网卡的收发速率。后台标签页暂停轮询，9 秒没有新快照则显示不可用。历史数据仍按分钟采集。速率需要两次连续采样，重启或计数器归零时会跳过无效区间。

## 安装

需要 Linux、Python 3.11+、systemd、nftables 和 Docker Compose v2.24+ 和系统时区数据库。首次部署请选用未占用的端口。主机需要能在 forward 链上看到各节点独立的隧道 IPv4 地址。

1. 复制配置，按实际网络编辑本地文件。示例中的地址属于文档网段。

   ```sh
   cp config.example.json config.json
   cp .env.example .env
   ```

2. 设置出口网卡 wan、隧道网卡 tunnel 和 peers。每个节点使用稳定的英文小写 ID 和唯一 IPv4 地址。local 为保留 ID。标签会出现在页面上。exclude_udp_port 可排除本机隧道的 UDP 端口，exclude_mark 为十进制掩码，用于排除匹配连接标记的入站包和匹配数据包标记的出站包。按网络实际情况配置，否则本机统计可能计入外层隧道流量。

3. 检查并安装。采集器只创建独立的 inet vnstat_flow 表，请先确认没有同名表。预览会显示本地地址，不要公开输出。

   ```sh
   python3 -m unittest
   python3 usage.py --preview | sudo nft -c -f -
   sudo install -m 600 config.json /etc/vnstat-flow.json
   sudo install -d /usr/local/lib/vnstat-flow
   sudo install -m 644 usage.py flowtime.py /usr/local/lib/vnstat-flow/
   sudo install -m 644 vnstat-flow.service vnstat-flow.timer /etc/systemd/system/
   sudo install -m 644 live.py /usr/local/lib/vnstat-flow-live.py
   sudo install -m 644 vnstat-flow-live.service /etc/systemd/system/
   sudo systemctl daemon-reload
   sudo systemctl enable --now vnstat-flow.timer
   sudo systemctl start vnstat-flow.service
   sudo systemctl enable --now vnstat-flow-live.service
   sudo docker compose up -d
   ```

4. 打开 http://127.0.0.1:8685/dashboard.cgi 。默认仅回环监听。服务没有内置登录，远程访问请使用受限内网或带认证的反向代理。原版页面和 JSON 接口可能显示主机名与网卡信息。

## 时区

默认使用宿主机的 /etc/localtime。面板按采集器返回的 IANA 时区显示，浏览器所在时区不会改变图表和明细。日、月从当地零点开始，历史 Unix 时间戳按对应日期的夏令时规则显示。

可选的 /etc/vnstat-flow.env 同时供 systemd 和 Docker Compose 读取。仅在需要覆盖时创建此文件，写入一行环境变量，例如 `TZ=Europe/Paris`。请使用系统支持的 IANA 区域名。删除这一行即可恢复跟随宿主机。更新环境文件或更换系统时区后执行以下命令。

```sh
sudo systemctl start vnstat-flow.service
sudo docker compose up -d --force-recreate
```

从旧版升级时请按安装步骤更新 usage.py、flowtime.py、vnstat-flow.service 和 compose.yaml，运行 systemctl daemon-reload 后再执行上面的命令。切换统计时区前请备份 state.json 和 vnStat 数据卷。已有的日、月汇总不会自动重新分配，跨时区切换期间可能出现不完整的统计周期。

## 镜像与更新

网页容器从 FLOW_IMAGE 加载，默认值为 ghcr.io/seanhq/vnstat-flow:v1.0.0。镜像未发布或暂时无法拉取时，在项目目录运行以下命令本地构建。

```sh
sudo docker build -t vnstat-flow:local .
sudo env FLOW_IMAGE=vnstat-flow:local docker compose up -d
```

首次从旧版迁移请先安装上述实时采集服务，并采用本分支 compose.yaml，去掉旧版 CGI 文件挂载。历史采样和实时采样都运行在宿主机，网页容器只读挂载快照，无需 NET_ADMIN。宿主机脚本有变化时需单独更新并重启对应服务。

GitHub Actions 在 dev 推送时构建 linux/amd64 开发镜像，在 main 分支更新 VERSION 或推送 v1.2.3 格式的版本标签时发布版本镜像和 latest。开发版不会覆盖 latest。首次发布需检查 GHCR 包可见性和 Actions 写入权限。更换已发布的网页镜像时，在 .env 修改 FLOW_IMAGE，然后执行以下命令。

```sh
sudo docker compose pull
sudo docker compose up -d
```

## 维护

- 来源计数每分钟写到 /var/lib/vnstat-flow/state.json，按设置的时区分桶。保留 720 个五分钟桶、96 个小时桶、62 个日桶和 25 个月桶。网卡历史由 vnStat 单独维护。采样跨越边界时增量计入采样结束的时间桶。
- 修改地址或接口时先停止 timer 并运行一次 service 保存计数。备份状态文件，更新 /etc/vnstat-flow.json 后仅删除本项目的表（sudo nft delete table inet vnstat_flow），再启动 service 和 timer。删除节点会移除该节点的历史。不要将已用 ID 分配给其他节点。
- 本地 config.json、.env、运行状态、数据库及备份均不应提交。不要在公开问题中粘贴真实配置和截图。

## 许可证与上游项目

本仓库的面板和采集代码采用 [MIT 许可证](LICENSE)。[vnStat](https://github.com/vergoh/vnstat) 与 [vnstat-docker](https://github.com/vergoh/vnstat-docker) 是独立的上游项目，分别适用各自的许可证。本仓库不包含它们的源码或镜像。
