# OW1 社区服助手 2.0

Windows x64 中文客户端安装向导，基于 OpenWatch 1.0.8 修改。由社区独立制作，仅限非商业使用，与暴雪、网易及 OpenWatch 团队没有隶属关系。仓库仅提供源码与构建材料，不含游戏文件、私人账号和打包好的启动程序。

## 玩家使用

2.0 首发文件 OW1-Setup-2.0.exe 的 SHA-256 为 21F12687D417408BEC82DCCE02111FB99B027DDA397F77E4BD83A19CFE772E25。请只使用可信来源的文件。如群文件与此摘要不同，请停止并向发布者核实。

1. 使用 Windows 10 或 11 x64 和 .NET Framework 4.8。打开 OW1-Setup-2.0.exe，先选择与好友相同的社区服。地址和公开邀请码来自[作者图文](https://www.bilibili.com/read/cv54637500)，可能已经变更。可以查询所选服的大厅状态，或用自定义地址。
2. 注册请使用独立密码。已有账号可直接登录。仅安装模式无需账号，不会尝试登录。各服数据不互通。
3. 可选择已有的 1.74.0.0.104319 客户端、导入兼容的 7z，或在有权使用时下载第三方存档。下载约 27.7 GB，解压约 28.5 GB，建议预留 65 GB。请将 OW1 与其他游戏分开存放。
4. 使用相同目录可续传。注册和登录前请完全退出战网。若服务器要求检查游戏完整性，请阅读其具体范围，自行决定是否继续。未能查询到状态并不一定表示停服。

## 来源及风险

程序未进行商业代码签名。第三方存档和社区服由各自的运营者提供。文件大小和摘要用于检测传输错误，不能保证文件或服务器安全。遇到安全软件警报请停止并核实。助手不关闭安全软件，不会强制结束战网。OpenWatch 运行时会把社区组件加载到兼容游戏进程中。

密码不会出现在启动参数中。下载期间助手使用当前 Windows 用户的 DPAPI 临时保护密码，启动时经匿名管道交给本机启动器。自动流程不会保存密码。启动器会保存用户名、游戏路径、设置和日志。账号凭据请勿与战网或其他平台共用。

## 完整源码与构建

- [OpenWatch-source.zip](./OpenWatch-source.zip) 含对应的修改后启动器、原生组件和上游工程源码及测试。基于 [公开上游](https://seed.radicle.at/z4S2XbwjZoabBeiEaVqxuB4Ukvbp9.git) 的 `ffd2076ff9d93c7f8299b8f214c089dad3b71b36`。ZIP 的 SHA-256 为 `b57cbe0852dab8c273c907ae8d690c10257ac0fa3afa26f2eb35aba6488c9a1c`。
- [changes.diff](./changes.diff) 展示对上游已有文件的修改。新增回环测试在源码包内的 `cmd/openwatch/wizard_windows_test.go`。本版本通过匿名管道接收一次性输入，注册成功后调用原有登录流程，并进入保留完整性提示的 Play 流程。
- [Setup.cs](./Setup.cs) 和 [Art.cs](./Art.cs) 为中文前端、断点续传、解压、选服及图标生成代码。Harbor.png 是本项目生成的原创界面插画。
- 将仓库下载到较短、可写的英文目录。构建需要 Windows x64、.NET Framework 4.8、Visual Studio 2022 C++ x64 工具、Go 1.27.5 和 Python 3.13。把 [7zr.exe 26.04](https://www.7-zip.org/a/7zr.exe) 放在 Rebuild.py 旁。该工具由 Igor Pavlov 发布为 Public domain。脚本核对特定版本的 SHA-256，如果官网换版，请取得匹配的 26.04 文件。
- 在该目录执行 `python -X utf8 Rebuild.py`。首次构建需联网获取 go.mod 依赖。脚本在新的 build-local 目录编译组件、运行本机回环测试并生成 OW1-Setup-2.0.exe。不应将 build-local 上传到仓库。构建工具版本及时间戳可能使文件摘要不同。

OpenWatch © 2026 OpenWatch Team 与贡献者。项目依据 [OpenWatch Snapshot License 1.0](./LICENSE) 提供，另见 [NOTICE](./NOTICE)、[CREDITS.md](./CREDITS.md)、REUSE.toml 和源码包中的第三方许可。分发二进制时，须按许可第 2 条提供该版本公开可访问的完整源码链接。
