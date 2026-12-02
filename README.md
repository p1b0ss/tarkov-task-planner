# 规划塔科夫任务截图标点工具（Tarkov Task Planner）

Windows 本地工具：把《逃离塔科夫》的任务列表截图拖进来 → OCR 识别任务 → 在地图上标出该去的点位 → 选出生位置和撤离点，生成一局的建议路线。

免费、无账号、截图不上传；数据只存在本机。

> 非官方粉丝工具，与 Battlestate Games 无关。
> 本项目基于 [xxtra1112/eft-task-assistant](https://github.com/xxtra1112/eft-task-assistant)（MIT）修改，主要增加了中文“全部任务列表”识别、单局路线规划、Boss 刷点聚合、便携 exe 和网络容错。

![界面](docs/images/fork-header.png)

## 下载

到 [Releases](https://github.com/p1b0ss/tarkov-task-planner/releases) 下载 `TarkovTasks-1.4.2-portable.zip`，解压后双击 `TarkovTasks.exe`。

- Windows 10 / 11 64 位；
- 建议安装 Google Chrome（界面以独立窗口打开），没有 Chrome 时用默认浏览器；
- 首次使用需联网同步任务和地图资料，之后会缓存，断网也能看已缓存的地图。

## 功能

- **截图识别**：支持“全部任务列表”整页和单个商人任务页；拖图、`Ctrl + V` 粘贴或点“导入任务截图”。
- **地图标点**：任务点位、地点、PMC/SCAV 撤离点、转移点、Boss 可能刷新点，支持楼层切换与逐层过滤。
- **建议路线**：选地图 → 在地图上点出生位置 → 选撤离点，自动纳入本图所有有坐标的未完成任务并排序；缺少钥匙的任务自动跳过。
- **Boss 刷点聚合**：相近的刷新点合并成一个图标，单击散开并显示首领名，再点或点空白处收起。
- **指南图悬停预览**：鼠标移到任务点位，直接列出该任务的指南图（地图位置、实景照片）。图片放在本机 `data\guides\<任务名>\images\*.png`，程序不附带第三方图片。
- **本地优先**：任务、地图缓存和日志写在程序目录的 `data\`，不注册账号、不把截图发到云端。

![Boss 聚合](docs/images/fork-boss.png)

![路线](docs/images/fork-route.png)

## 使用

1. 解压整个文件夹，双击 `TarkovTasks.exe`。
2. 游戏里打开任务列表，截图后拖进窗口。
3. 选本局地图，在地图上点出生位置，选撤离点，生成建议路线。

路线是**访问顺序示意**，不包含绕墙、过桥、上下楼判断，请结合游戏内实际情况核对。

### 指南图（可选）

把同一任务的图片放进 `data\guides\<任务名>\images\`（文件名随意，按名称排序显示），鼠标悬停任务点位即可预览、点击放大。图片只存本机，不会上传或打包；请自行确认图片的使用许可。

## 与上游的区别

- 增加“全部任务列表”整页识别，按列定位并匹配中文任务名。
- 增加单局路线规划：出生点 + 撤离点 + 最近邻访问顺序，荧光绿黑边线。
- 增加 Boss 可能刷新点与聚合展开。
- 增加 Windows 网络容错：`curl`/schannel 握手失败时改用 Python 的 TLS 栈重试。
- 改为 PyInstaller 便携 exe + 独立 Chrome 窗口启动器；个人数据、缓存和构建产物不进仓库。

## 从源码运行

```powershell
.\.venv\Scripts\python.exe main.py --data-dir "<仓库目录>\data" --no-browser --port 8765
```

或开发模式下用启动器：

```powershell
.\.venv\Scripts\python.exe portable.py
```

依赖见 `requirements.txt`（RapidOCR、OpenCV、NumPy、Pillow、qrcode）。

## 测试

```powershell
.\.venv\Scripts\python.exe -m pytest -q
```

## 数据来源与许可

- **代码**：MIT，见 [LICENSE](LICENSE)。
- **地图底图、坐标**：Tarkov.dev / Shebuka，[CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)，**禁止商业使用**；转载/改编需署名并以相同方式共享。
- **RE3MR 参考图**：仅限本机个人非商业查看，不在手机/LAN 再托管。
- **EFT 商标与游戏素材**：归 Battlestate Games 所有；本项目不提供游戏文件，也不代表官方。

因此本项目**只做免费分发，不得售卖或变相收费**。第三方声明见 [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md)。

## 致谢

- 上游项目：[xxtra1112/eft-task-assistant](https://github.com/xxtra1112/eft-task-assistant)
- 地图与任务资料：[Tarkov.dev](https://tarkov.dev)、[the-hideout/tarkov-dev-svg-maps](https://github.com/the-hideout/tarkov-dev-svg-maps)（Shebuka）
- OCR：[RapidOCR](https://github.com/RapidAI/RapidOCR)
