"""OW1 社区服助手 3.2.1 · 完整源文件
从 GitHub 下载整个仓库后，运行 python -X utf8 OW1-Setup-3.2.1.py 还原 3.2.1 工程。
参阅新目录中的 README.md 和 Rebuild.py。根目录保留 2.0 工程和共享资源。
Windows x64, non-commercial. See LICENSE, NOTICE and PEER-NOTICES.txt.
"""
from pathlib import Path
import zlib, base64, hashlib
root = Path(__file__).resolve().parent
out = root / 'OW1-Setup-3.2.1'
out.mkdir(exist_ok=False)
def emit(name, sha256, data):
    if hashlib.sha256(data).hexdigest() != sha256:
        raise ValueError("Source verification failed for " + name)
    path = out / name
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data)

# Unchanged upstream snapshot, art and license files in the repository root.
emit('Harbor.png', 'dce4e1822ba4d7b18edd57f6a854e4d5fb3ebbf3be40f9883d9f915684553c67', (root/'Harbor.png').read_bytes())
emit('LICENSE', '5b0f9cf18e80971284f8a5987a1e25454da34a9a0e231f3831027e36be54badb', (root/'LICENSE').read_bytes())
emit('NOTICE', 'a4129877f314e1df7e0423c1ae397ac538792cac71f5f836e37d4a569675f23f', (root/'NOTICE').read_bytes())
emit('CREDITS.md', 'bd9ebcbed6fd9141a7db1567ac1a10ba4e6136e7bb139ef2d6a1421a7f485e4d', (root/'CREDITS.md').read_bytes())
emit('OpenWatch-source.zip', 'b57cbe0852dab8c273c907ae8d690c10257ac0fa3afa26f2eb35aba6488c9a1c', (root/'OpenWatch-source.zip').read_bytes())
emit('REUSE.toml', 'baaa5ecc3db5738a6374cc7578de9bae62fc7acaba6313f4c2f946714913708e', (root/'REUSE.toml').read_bytes())
emit('changes.diff', 'd56a07e6151bd3f358b971cc09cfd7702bf9a36a695c219c7024e27cf541f8f8', (root/'changes.diff').read_bytes())

# README.md
emit('README.md', '13dedeae8c8aa125e0b364345a5fe9b3de2f09f0c98262d6fed1b19cab66eb5e', r'''# OW1 社区服助手 3.2.1

面向 Windows 10 / 11 x64 的中文社区服助手，依赖 .NET Framework 4.8。非官方，限非商业用途，与暴雪、网易及 OpenWatch 团队无隶属关系。此仓库只提供源码和构建材料。请仅在有权使用游戏及相应服务时使用。

**群发版 OW1-Setup-3.2.1.exe 的 SHA-256** 为 `c8bd29cbd90cd4fe6b92ba1fa6d1af84605bf20a4a8c447256e80dcc63552b38`。程序没有商业代码签名。遇到安全警告请停止并核实，切勿关闭防护。

## 使用步骤

1. 双击 EXE。选服页每 30 秒并行查询七个预设的公开登录服务和大厅状态，也可点「立即刷新」。两项均回复且未发现版本不兼容时才显示「开放」，同时显示大厅查询耗时和服务端提供的人数。人数为 0 也可以开放。「仅登录」代表还没收到大厅的有效回复。「未确认」可能是网络超时，不能据此判定停服。状态不保证能注册或进入对局。预设地址和邀请码可能失效。

   默认依次选择已确认开放的新加坡、西伯利亚、大洋洲、法兰克福、欧洲 Coolertyp、北美 Glorp、北美 Logo。手动点选的开放服优先保留。想和朋友固定同服，请取消「自动选服」，再点选目标服。没有确认开放的服时可以手动尝试，或等待刷新。自定义地址用「检测此服」单独查询。进入账号页后锁定目标。自动模式在提交账号前复核，若原服不可用且存在已确认开放的备选服，会先询问。换服会清空账号与密码并更新邀请码。

   「直连检测」默认开启，通过本机 Wi-Fi 或以太网单独查询公开状态，找不到可用网卡时使用系统网络。可取消勾选。服务器可能看到该网络的出口 IP。此项仅本次运行有效，不更改系统网络、VPN、下载、登录或游戏线路。
2. 注册请使用独立密码，已有账号请选择登录。账号按服独立。也可以只安装。下载期间密码仅由当前 Windows 用户的 DPAPI 临时保护，经匿名管道交给本地启动器。助手不会将游戏密码交给网盘，不保存自动登录密码。启动器会保留用户名、设置、游戏路径和日志。
3. 新装默认选择「启动器内下载」。先查找可复用的原包，再检测 HTTPS 下载源。确认同意后，直链不可用或传输失败会自动尝试 BT。BT 通过 DHT 和节点交换发现同伴，节点可见 IP 和资源标识，文件上传与做种已禁用。也可以只用 HTTPS。两种方式分别缓存，建议预留 65 GB，切换方式可能需要更多空间。若都失败，可在窗口中重试，当前这次安装无需再次填写密码。返回设置或退出会清除本次密码。
4. 启动器内下载不会打开网盘。网络必须能连接至少一个下载源，无法保证所有网络均能直连。用户主动选择夸克或百度时才会打开分享页，按网盘要求登录并下载 25.8G 的 104319 压缩包。可保存至指定目录、系统下载目录或手动选择。套包建议预留 90 GB。
5. 自动下载、网盘和本地导入只接受已校验原包。原包为 27,710,552,582 字节，SHA-256 为 `53a353a3ee220bb88f4b30d9ced4f248b2d0417152c6cbdba2f319e3d7c7634f`。若有外层 7z，仅读取内层 7z 并核对摘要。不能直接使用其他重打包版本。已有安装可直接选择 1.74.0.0.104319 的 _retail_/Overwatch.exe，此模式仅检查版本和目录结构。
6. 启动前完全退出战网。社区组件将加载到兼容游戏进程中。请本人阅读服务器完整性和风险提示。若已取消，点 Play 可再次查看。大厅显示 No status 时也可能已登录。下载、账号连接和对局连接彼此独立。

## 源码和构建

本目录包含 3.2.1 前端 Setup.cs、Live.cs、Network.cs、Cloud.cs、Art.cs、测试 Tests.cs、原创插画、OpenWatch-source.zip、changes.diff、Localize.py、Rebuild.py、独立下载器 peer 及依赖声明 PEER-NOTICES.txt。OpenWatch-source.zip 为 2.0 使用的完整源快照。3.2.1 构建时由 Localize.py 应用新增的中文风险提示、按钮和版本标识。live_windows.go、live_windows_test.go 和 livepath.go 由 Localize.py 放入构建目录，用于公开状态查询和测试。上游版本 OpenWatch 1.0.8，提交 `ffd2076ff9d93c7f8299b8f214c089dad3b71b36`。独立下载器使用固定元数据 peer/client.info，仅含文件目录和校验信息。第三方模块版本及来源见 peer/go.mod、go.sum 和 PEER-NOTICES.txt。

1. 将源包解压到较短的英文路径。安装 Windows x64、.NET Framework 4.8、Visual Studio 2022 C++ x64 工具、Go 1.27.5、Python 3.13。将 [7zr.exe 26.04](https://www.7-zip.org/a/7zr.exe) 放在 Rebuild.py 旁。构建脚本会检查组件版本摘要。7zr 由 Igor Pavlov 发布，Public domain。
2. 网盘地址和提取码属于部署配置，未收入公开源码。可参考 shares.example.txt，在 Rebuild.py 同目录创建 UTF-8 的 shares.txt，逐行填写夸克 HTTPS 分享地址、夸克提取码、百度 HTTPS 分享地址、百度提取码。只能使用允许分发给接收者的信息，嵌入资源可被接收者读取。省略本文件仍可使用其他下载和导入方式。可选的 mirrors.txt 使用 UTF-8，每行一条允许分发且支持 Range 的 HTTPS 原包直链，最多四条。群发版未配置额外直链。请勿填入账号密钥、登录凭据或私人访问令牌。
3. 在该目录运行 `python -X utf8 Rebuild.py`。首次构建需要联网下载 Go 依赖。脚本在全新的 build-local 目录编译原生组件、运行回环测试、构建启动器和独立下载器，最后打包 OW1-Setup-3.2.1.exe。编译时间、原生工具链和部署配置可能使 SHA-256 不同。

OpenWatch © 2026 OpenWatch Team 与贡献者。修改版按 OpenWatch Snapshot License 1.0 许可分发，见 LICENSE、NOTICE、CREDITS.md、REUSE.toml 及内含第三方声明。分发二进制时须一并提供无需登录、免费可访问的完整对应源码链接。
'''.encode('utf8'))

# Rebuild.py
emit('Rebuild.py', '1a40d284438abe8a17f0ef71944a31fddf085bdd3d61d927fbeadef8cf82506d', r'''"""Rebuild the Windows frontend and OpenWatch from source on a Windows x64 development PC."""
import hashlib
import os
from pathlib import Path
import re
import subprocess
import sys
import zipfile

root = Path(__file__).resolve().parent
os.chdir(root)
out = root / "build-local"
def check(name, digest):
    if hashlib.sha256((root / name).read_bytes()).hexdigest() != digest:
        sys.exit("Unexpected file: " + name)

check("7zr.exe","256feca8e274e5da655e2a284fabafd9f554365eb164862089dacd4e8276d282")
check("OpenWatch-source.zip","b57cbe0852dab8c273c907ae8d690c10257ac0fa3afa26f2eb35aba6488c9a1c")
out.mkdir(exist_ok=False)
src = out / "source"
with zipfile.ZipFile(root / "OpenWatch-source.zip") as z:
    z.extractall(src)
sys.path.insert(0, str(root))
from Localize import localize
localize(src)
os.environ["CL"] = "/utf-8"
os.environ["VSLANG"] = "1033"
os.environ["CGO_ENABLED"] = "0"
sys.path.insert(0, str(src / "tools"))
import build
code, text, lib = build.build_dll(str(src), str(out), "ffd2076ff9d9+local")
if code:
    sys.exit(text)
build.prepare_launcher_payload(str(src), lib)
tags = "owclient,owportable"
flags = "-H=windowsgui -s -w -X openwatch/internal/version.Commit=ffd2076ff9d9+local -X openwatch/internal/version.Release=v1.0.8"
client = out / "OW1Client.exe"
subprocess.run(["go", "test", "-trimpath", "-ldflags","-X openwatch/internal/version.Release=v1.0.8", "-tags", tags, "./cmd/openwatch", "-run", "Test(LiveStatus|LocalWizard|LauncherIntegrityConsentGate|LauncherNoIntegrityWarning|PortableLauncher|LauncherSavesLaunch|LauncherSwitchingServers)", "-count=1", "-timeout", "90s"], check=True, cwd=src)
subprocess.run(["go", "build", "-trimpath", "-tags", tags, "-ldflags", flags, "-o", str(client), "./cmd/openwatch"], check=True, cwd=src)
sha = hashlib.sha256(client.read_bytes()).hexdigest()
setup = (root / "Setup.cs").read_text(encoding="utf-8-sig")
(out / "Setup.cs").write_text(re.sub('ClientHash="[0-9a-f]{64}"', 'ClientHash="'+sha+'"', setup), encoding="utf-8")
peer = out / "Peer.exe"
subprocess.run(["go","test","-trimpath","-count=1","."],cwd=root/"peer",check=True)
subprocess.run(["go","build","-trimpath","-ldflags","-s -w","-o",str(peer),"."],cwd=root/"peer",check=True)
network = (root / "Network.cs").read_text(encoding="utf-8-sig")
pin = hashlib.sha256(peer.read_bytes()).hexdigest()
(out / "Network.cs").write_text(re.sub('PeerHash="[0-9a-f]{64}"', 'PeerHash="'+pin+'"', network), encoding="utf-8")
csc = Path(os.environ["WINDIR"]) / "Microsoft.NET/Framework64/v4.0.30319/csc.exe"
compile_cs = [str(csc),"/nologo","/codepage:65001","/platform:x64","/optimize+"]
subprocess.run(compile_cs+["/main:Crest","/out:MakeIcon.exe",str(root/"Art.cs")], cwd=out, check=True)
subprocess.run([str(out / "MakeIcon.exe")], cwd=out, check=True)
files = [root / n for n in ["7zr.exe","Harbor.png","LICENSE","NOTICE","CREDITS.md","REUSE.toml","PEER-NOTICES.txt"]] + [client,peer]
share_file = root / "shares.txt"
if not share_file.exists():
    share_file = out / "shares.txt"
    share_file.write_text("", encoding="utf-8")
files.append(share_file)
if (root/"mirrors.txt").is_file():
    files.append(root/"mirrors.txt")
args = ["/target:winexe","/main:Setup","/r:System.Web.Extensions.dll","/r:System.Security.dll","/win32icon:Flight.ico"]
args += ["/resource:"+str(f)+","+f.name for f in files]
subprocess.run(compile_cs+args+["/out:OW1-Setup-3.2.1.exe","Setup.cs","Network.cs",str(root/"Cloud.cs"),str(root/"Live.cs"),str(root/"Art.cs")],cwd=out,check=True)
print(out/"OW1-Setup-3.2.1.exe")




'''.encode('utf8'))

# Localize.py
emit('Localize.py', 'e6d8d1f07ee76b422ab8757d1b00b1fa99ff91acbb47e2b306738c732540bb35', ''.join(v if i in [50, 51] else v.replace('\n','\r\n') for i,v in enumerate(r'''"""Localized additions to the included OpenWatch source snapshot."""
def localize(root):
    p = root / "cmd/openwatch"
    for name, terms in {
        "launcher_ui_windows.go": {
            "OW1 Community Setup 2.0": "OW1 Community Setup 3.2",
            "Launch cancelled.": "已取消启动，账号仍在线。点 Play 可再次查看提示。",
        },
        "launcher_layout_windows.go": {
            "No Server Integrity Checks": "服务器未启用完整性检查",
            "This server does not have integrity checks turned on. Understand the risks before joining:": "加入前请了解此服务器的风险。",
            "Other players on this server are not checked for cheats or modified game clients.": "服务器不会检查其他玩家是否作弊或修改了客户端。",
            "Match fairness cannot be verified while integrity checks are disabled.": "关闭完整性检查时，无法验证对局公平性。",
            "This community OpenWatch build still filters untrusted server traffic locally to protect your PC.": "本机启动器仍会过滤不受信任的服务器流量，无法保证绝对安全。",
            'noIntegrityCancel, "Cancel"': 'noIntegrityCancel, "取消"',
            'noIntegrityLaunch, "Launch anyway"': 'noIntegrityLaunch, "知悉风险，启动"',
            "Server integrity checks are off on this server": "本服未启用完整性检查",
            "No status": "暂无状态"
        }
    }.items():
        file = p / name
        text = file.read_text(encoding="utf8")
        for old,new in terms.items():text=text.replace(old,new)
        file.write_text(text,encoding="utf8")
    for file in p.glob("*_test.go"):
        text=file.read_text(encoding="utf8")
        if '"No Server Integrity Checks"' in text:
            file.write_text(text.replace("Server integrity checks are off on this server","本服未启用完整性检查").replace('"No Server Integrity Checks"','"服务器未启用完整性检查"').replace('"Cancel", "Launch anyway"','"取消", "知悉风险，启动"'),encoding="utf8")



    from pathlib import Path
    for name in ("live_windows.go","live_windows_test.go"):
        (p/name).write_bytes((Path(__file__).parent/name).read_bytes())
    ui = p/"launcher_ui_windows.go"
    text = ui.read_text(encoding="utf8")
    marker = 'case arg == "--local-status"'
    assert text.count(marker) == 1
    ui.write_text(text.replace(marker, 'case arg == "--local-list":\n\t\t\trunLiveList(os.Args[2:])\n\t\t\treturn\n\t\t'+marker), encoding="utf8")

    helper=root/"internal/livepath"
    helper.mkdir(exist_ok=True)
    (helper/"livepath.go").write_bytes((Path(__file__).parent/"livepath.go").read_bytes())
    for rel in ("signon/server_info.go","signon/lobby_port.go","jamhandshake/lobby_status.go"):
        file=root/"internal"/rel
        text=file.read_text(encoding="utf8")
        assert text.count("(&net.Dialer{}).DialContext")==1
        text=text.replace('import (','import (\n\t"openwatch/internal/livepath"',1)
        text=text.replace('(&net.Dialer{}).DialContext','livepath.Dialer(ctx).DialContext')
        text=text.replace('context.WithTimeout(ctx, time.Second)','context.WithTimeout(ctx, livepath.DiscoveryLimit(ctx))')
        if 'time.' not in text:
            text=text.replace('\n\t"time"','')
        if 'net.' not in text:
            text=text.replace('\n\t"net"','')
        file.write_text(text,encoding="utf8")


'''.splitlines(keepends=True))).encode('utf8'))

# Setup.cs
emit('Setup.cs', '11e390dbe973e782cba882b4e151e216d662d16b3ee77978fd589391ce6a3a7b', r'''// OW1 Community Setup 3.2 for Windows. OpenWatch Snapshot License 1.0, non-commercial.
using System;
using System.Collections.Generic;
using System.Drawing;
using System.Diagnostics;
using System.IO;
using System.Linq;
using System.Net;
using System.Reflection;
using System.Security.Cryptography;
using System.Text;
using System.Text.RegularExpressions;
using System.Threading;
using System.Threading.Tasks;
using System.Web.Script.Serialization;
using System.Windows.Forms;

[assembly: AssemblyTitle("OW1 社区服助手")]
[assembly: AssemblyDescription("OW1 Community Setup • 非官方社区工具")]
[assembly: AssemblyVersion("3.2.1.0")]
internal partial class Setup : Form {
    public const string GameUrl = "https://dn721805.ca.archive.org/0/items/overwatch.-multi.-1.74.0.0.104319-dev-hackers.-7z/Overwatch.MULTi.1.74.0.0.104319-DevHackers.7z";
    const string Fallback = "https://archive.org/download/overwatch.-multi.-1.74.0.0.104319-dev-hackers.-7z/Overwatch.MULTi.1.74.0.0.104319-DevHackers.7z";
    const string GameHash="53a353a3ee220bb88f4b30d9ced4f248b2d0417152c6cbdba2f319e3d7c7634f";
    const string ToolHash="256feca8e274e5da655e2a284fabafd9f554365eb164862089dacd4e8276d282";
    const string ClientHash="d3f9285924e96bb393ca5d1967a6e6108db5c0abb2be6be8c97c097dae200464";
    const long GameSize=27710552582L, GB=1073741824L;
    static readonly string home=Path.Combine(Environment.GetFolderPath(Environment.SpecialFolder.LocalApplicationData),"OW1-Local");
    static readonly string last=Path.Combine(home,"game-location.txt");
    static readonly string[][] servers={
        new[]{"新加坡","Triple Fault","35.213.172.108:13726","12bff186ee59a59f1a738550"},
        new[]{"西伯利亚","Triple Fault","188.186.15.103:13726","433a102186e16222aff145f6"},
        new[]{"法兰克福","Triple Fault","35.207.93.2:13726","53eeb88f93c33665ef9fbbda"},
        new[]{"欧洲","Coolertyp","62.83.128.108:13726","87616"},
        new[]{"北美东部","Glorp","glorpwatch.duckdns.org:13726","12345"},
        new[]{"北美东部","Logo","172.234.43.81:13726","east-d86196"},
        new[]{"大洋洲","OCE","203.84.232.104:13726","openwatch"},
        new[]{"自定义","手动添加","",""}
    };
    static readonly Color bg=Color.FromArgb(239,245,251),panel=Color.White,soft=Color.FromArgb(72,99,130),gold=Color.FromArgb(10,107,163),white=Color.FromArgb(21,48,79);
    const string Repository="https://github.com/rainbowdz/OW1-Community-Setup";
    Panel first,second,third;
    Scene art;
    Label heading,caption,selected,accountHint,info,progressLabel,detail,number,codeLabel,confirmLabel,passLabel,nameLabel,guide;
    TextBox server,account,password,confirm,code,path;
    CheckBox region,agree;
    RadioButton reg,login,only;
    Button[] tiles=new Button[8];
    Button next,go,stop,back,probe;
    ComboBox mode;
    ProgressBar bar;
    CancellationTokenSource cancel;
    bool active;
    string address="",autoRoot,known="";
    int chosen=-1;
    static string DefaultRoot(){
        string local=Path.Combine(home,"Install");
        try{
            var choices=DriveInfo.GetDrives().Where(d=>d.DriveType==DriveType.Fixed&&d.IsReady&&d.DriveFormat=="NTFS").OrderByDescending(d=>d.AvailableFreeSpace).ToList();
            foreach(var d in choices){
                string where=Path.Combine(d.Name,"Games","OW1-104319");
                if(File.Exists(Path.Combine(where,"client.7z.part"))||File.Exists(Path.Combine(where,"client.7z"))||Directory.Exists(Path.Combine(where,"Game")))return where;
            }
            var best=choices.FirstOrDefault();
            if(best!=null&&!best.Name.Equals(Path.GetPathRoot(home),StringComparison.OrdinalIgnoreCase))return Path.Combine(best.Name,"Games","OW1-104319");
        }catch{}
        return local;
    }
    T Add<T>(Control parent,T item,int x,int y,int w,int h,string text) where T:Control{
        item.Bounds=new Rectangle(x,y,w,h);item.Text=text;parent.Controls.Add(item);return item;
    }
    static Font F(float size,bool bold=false){return new Font("Microsoft YaHei UI",size,bold?FontStyle.Bold:FontStyle.Regular,GraphicsUnit.Pixel);}
    Label L(Control p,int x,int y,int w,int h,string t,int size=14,bool bold=false,Color? tint=null){
        return Add(p,new Label{ForeColor=tint??white,Font=F(size,bold),TextAlign=ContentAlignment.MiddleLeft,UseMnemonic=false},x,y,w,h,t);
    }
    Button B(Control p,int x,int y,int w,int h,string t,Action click,bool main=false){
        var b=Add(p,new Tile{Font=F(15,true),Kind=main?1:0},x,y,w,h,t);b.Click+=delegate{click();};return b;
    }
    TextBox Box(Control p,int x,int y,int width,bool secret=false){
        return Add(p,new TextBox{Font=F(17),ForeColor=white,BackColor=panel,BorderStyle=BorderStyle.FixedSingle,UseSystemPasswordChar=secret,MaxLength=1024},x,y,width,30,"");
    }
    void Stage(int i){
        stage=i;automatic.Visible=i==1;
        first.Visible=i==1;second.Visible=i==2;third.Visible=i==3;
        art.Step=i;art.Invalidate();number.Text="0"+i+"   /   03";
        heading.Text=new[]{"选择服务器","账号与安装","准备游戏"}[i-1];
        caption.Text=i==1?"优先亚洲，其次大洋洲、欧洲、北美。想固定某服，请关闭自动选服。":(i==2?servers[chosen][0]+"   /   "+address:"请保留此窗口。文件准备好后，助手会自动继续。");
        AcceptButton=i==1?next:i==2?go:null;
        if(i==1&&started){if((DateTime.UtcNow-checkedAt).TotalSeconds>15)RefreshLive();else ChooseLive();}
        if(i==2){RefreshMode();if(only.Checked)mode.Focus();else account.Focus();}
    }
    public Setup(){
        Text="OW1 社区服助手    /    v3.2.1";BackColor=bg;ForeColor=white;Font=F(14);AutoScaleMode=AutoScaleMode.None;DoubleBuffered=true;
        Icon=Icon.ExtractAssociatedIcon(Application.ExecutablePath);
        ClientSize=new Size(1020,660);MaximizeBox=false;FormBorderStyle=FormBorderStyle.FixedSingle;StartPosition=FormStartPosition.CenterScreen;
        art=Add(this,new Scene(),0,0,370,660,"");
        L(this,404,18,420,23,"OW1    /    服务器     ›     账号与安装     ›     启动",13,true,gold);
        number=L(this,905,18,88,23,"",14,true,soft);number.TextAlign=ContentAlignment.MiddleRight;
        heading=L(this,402,45,351,47,"",33,true);
        automatic=Add(this,new CheckBox{Checked=true,Font=F(15,true),ForeColor=gold},787,54,209,34,"自动选服  ·  亚洲优先");
        automatic.CheckedChanged+=delegate{AutoChanged();};
        caption=L(this,405,93,588,28,"",15,false,soft);
        first=Add(this,new Panel(),405,136,582,466,"");
        second=Add(this,new Panel(),405,136,582,466,"");
        third=Add(this,new Panel(),405,136,582,466,"");
        string[] tags={"SG","RU","DE","EU","NA","NA","OC","+"};
        for(int n=0;n<8;n++){
            int i=n==7?7:Priority[n];var v=servers[i];
            var b=Add(first,new Tile{Kind=2,Name2=v[1],Code=tags[i],Font=F(15,true),AccessibleName=v[0]+" "+v[1]},n%2*295,n/2*73,286,66,v[0]);
            b.Click+=delegate{ClickServer(i);};tiles[i]=b;
        }
        selected=L(first,0,300,582,25,"请先选择服务器，也可以添加群主提供的地址。",14,true,gold);
        server=Box(first,0,332,405);server.ReadOnly=true;
        server.TextChanged+=delegate{if(chosen==7){
            var tile=(Tile)tiles[7];tile.Signal=tile.Speed=tile.Metric="";tile.Reachable=false;tile.Invalidate();
            selected.Text="填写域名或 IPv4 地址，默认端口 13726。点击右侧按钮检测。";
        }};
        probe=B(first,414,327,167,38,"检测此服",Query);probe.Enabled=false;
        lineHint=L(first,0,369,582,23,status,13,false,soft);
        refresh=B(first,0,409,111,48,"立即刷新",RefreshLive);
        B(first,117,409,99,48,"帮助",Sources);
        directCheck=Add(first,new CheckBox{Font=F(14,true),ForeColor=gold},232,411,117,44,"直连检测");
        directCheck.CheckedChanged+=delegate{ChangeRoute();};
        next=B(first,350,409,231,48,"下一步     ›",Next,true);next.Enabled=false;
        reg=Add(second,new RadioButton{Checked=true,Font=F(16,true)},0,0,160,28,"注册新账号");
        login=Add(second,new RadioButton{Font=F(16,true)},193,0,157,28,"已有账号");
        only=Add(second,new RadioButton{Font=F(16,true)},380,0,198,28,"仅安装游戏");
        nameLabel=L(second,0,37,263,24,"用户名",14,true);account=Box(second,0,64,278);
        codeLabel=L(second,299,37,280,24,"邀请码  ·  可更改",14,true);code=Box(second,299,64,280);code.Font=F(15);
        passLabel=L(second,0,100,270,24,"独立密码",14,true);password=Box(second,0,127,278,true);
        confirmLabel=L(second,299,100,278,24,"再次输入密码",14,true);confirm=Box(second,299,127,280,true);
        accountHint=L(second,0,163,582,25,"",13,false,soft);
        guide=L(second,0,38,576,118,"",15,true,gold);
        L(second,0,202,98,30,"游戏来源",15,true);
        mode=Add(second,new ComboBox{DropDownStyle=ComboBoxStyle.DropDownList,Font=F(15),FlatStyle=FlatStyle.Flat,BackColor=panel,ForeColor=white},96,202,346,32,"");
        mode.Items.AddRange(new object[]{"启动器内下载    /    自动选源","使用已有的 Overwatch.exe","导入教程中的 7z 原包","点对点下载    /    BT 免装客户端","自定义 HTTPS 原包直链","夸克网盘   /   手动确认","百度网盘   /   手动确认","仅 HTTPS 下载    /    不用 BT"});
        B(second,450,198,131,36,"选择位置…",Browse);
        path=Box(second,0,241,580);path.Font=F(15);
        info=L(second,0,269,582,25,"",13,false,soft);
        region=Add(second,new CheckBox{Checked=true},0,299,580,26,"使用教程中的黑屏修复参数   --tank_Region=US");
        agree=Add(second,new CheckBox(),0,330,580,28,"");
        notice=L(second,0,362,582,28,"",13,false,soft);linkBox=Box(second,0,364,580);linkBox.Font=F(14);linkBox.MaxLength=8192;linkBox.Visible=false;linkBox.TextChanged+=delegate{agree.Checked=false;};
        B(second,0,409,125,48,"‹   重新选服",delegate{ClearSecret();agree.Checked=false;Stage(1);});
        B(second,133,409,132,48,"使用帮助",Sources);
        go=B(second,298,409,283,48,"",StartWizard,true);
        autoRoot=DefaultRoot();
        try{var saved=File.ReadAllText(Path.Combine(home,"install-location.txt")).Trim();CheckPath(saved);if(Directory.Exists(saved))autoRoot=saved;}catch{}
        try{if(File.Exists(last))known=File.ReadAllText(last).Trim();}catch{}
        var nearby=Compatible(known)?"":Adjacent(Application.StartupPath);
        mode.SelectedIndexChanged+=delegate{
            path.Text=(mode.SelectedIndex==0||mode.SelectedIndex>=3)?autoRoot:mode.SelectedIndex==1?known:nearby;agree.Checked=false;RefreshMode();
        };
        path.TextChanged+=delegate{SpaceHint();};
        mode.SelectedIndex=DefaultSource(Compatible(known),nearby);
        if(mode.SelectedIndex==1)login.Checked=true;
        foreach(var btn in new[]{reg,login,only})btn.CheckedChanged+=delegate{if(btn.Checked){ClearSecret();agree.Checked=false;RefreshMode();}};
        progressLabel=L(third,0,45,581,48,"",23,true,gold);
        bar=Add(third,new ProgressBar{Maximum=1000},0,113,578,16,"");
        detail=L(third,0,139,579,156,"",16,false,white);
        tip=L(third,0,273,579,93,"登录前请从系统托盘完全退出战网。若连接失败，可检查地址和邀请码。\r\n仅安装模式不会登录，也不会启动游戏。",14,false,soft);
        BuildCloud();
        back=B(third,0,409,190,48,"返回设置",delegate{Stage(2);});
        stop=B(third,364,409,215,48,"暂停并返回",delegate{if(active){stop.Enabled=false;cancel.Cancel();}else Close();},true);
        var link=L(this,405,613,593,29,"完整源码    "+Repository,13,true,gold);
        link.Cursor=Cursors.Hand;link.Click+=delegate{OpenWeb(Repository);};
        FormClosing+=delegate(object o,FormClosingEventArgs e){if(active){e.Cancel=true;if(stop.Enabled)cancel.Cancel();}};
        Stage(1);Shown+=delegate{StartLive();};FormClosed+=delegate{StopLive();};
        using(var g=CreateGraphics()){
            var scale=Math.Min(g.DpiX/96f,Math.Min((Screen.FromControl(this).WorkingArea.Height-55)/660f,(Screen.FromControl(this).WorkingArea.Width-35)/1020f));
            if(Math.Abs(scale-1)>0.01) {ScaleFonts(this,scale);Scale(new SizeF(scale,scale));}
        }
    }
    static void ScaleFonts(Control p,float k){foreach(Control c in p.Controls){if(c is Panel){ScaleFonts(c,k);continue;}c.Font=F(c.Font.Size*k,c.Font.Bold);}}
    void SpaceHint(){
        if(info==null||mode.SelectedIndex<0)return;
        info.Text=new[]{"游戏包 27.7 GB，解压后约 28.5 GB，建议预留 65 GB。","请选择 OW1 1.74.0.0.104319 的 _retail_\\Overwatch.exe。","原包将解压到同级 OW1-104319 文件夹，建议预留 33 GB。","BT 下载约 27.7 GB，建议预留 65 GB，速度取决于在线节点。","在下框粘贴允许使用的 HTTPS 原包直链，建议预留 65 GB。","开始后打开夸克，下载 25.8G 的 7z。建议预留 90 GB。","备用分享未核验，请核对版本。建议预留 90 GB。","仅使用 HTTPS 下载，直链不可用时暂停。建议预留 65 GB。"}[mode.SelectedIndex];
        if(mode.SelectedIndex==1)return;
        if(mode.SelectedIndex==0)info.Text=status.Contains("暂不可用")?"直链暂不可用，将自动尝试 BT。建议预留 65 GB。":"优先 HTTPS，失败自动尝试 BT。建议预留 65 GB。";
        try{var d=new DriveInfo(Path.GetPathRoot(path.Text.Trim().Trim('"')));info.Text+="   "+d.Name.Substring(0,1)+" 盘剩余 "+(d.AvailableFreeSpace/1e9).ToString("F1")+" GB";}catch{}
    }
    void RefreshMode(){
        nameLabel.Visible=account.Visible=passLabel.Visible=password.Visible=!only.Checked;
        codeLabel.Visible=confirmLabel.Visible=confirm.Visible=code.Visible=reg.Checked;
        region.Visible=!only.Checked;
        guide.Visible=only.Checked;guide.Text="只下载和安装，不需要账号。\r\n\r\n安装完成后，重新打开助手选服，再注册或登录即可。";
        accountHint.Text=only.Checked?"助手会记住游戏位置。":reg.Checked?"用户名用 3–12 位字母或数字，以字母开头。邀请码失效时请联系服主。":"请填写所选社区服的账号和密码。已有安装会自动识别。";
        agree.Text=only.Checked?"我有权使用该游戏客户端，并了解文件来自第三方存档。":"我有权使用此客户端，了解这是第三方社区服，并同意连接所选服。";
        SpaceHint();Extra();
        if(IsCloud(mode.SelectedIndex))notice.Text="网盘需自行确认下载，完成后助手会自动校验和解压。请勿使用战网密码。";
        go.Text=only.Checked?(mode.SelectedIndex==1?"检查并保存位置":"开始安装"):(mode.SelectedIndex==0||mode.SelectedIndex>=3?"下载、":mode.SelectedIndex==2?"解压、":"")+(reg.Checked?"注册并启动":"登录并启动");
        if(mode.SelectedIndex==0)go.Text=only.Checked?"一键下载并安装":reg.Checked?"一键安装、注册并启动":"一键安装、登录并启动";
    }
    void ClearSecret(){password.Clear();password.ClearUndo();confirm.Clear();confirm.ClearUndo();}
    static string ClientPath(){return UnpackTool(Path.Combine(home,"Client-"+ClientHash.Substring(0,12)),"OW1Client.exe",ClientHash);}
    void Pick(int i){
        if(chosen!=i){account.Clear();ClearSecret();agree.Checked=false;code.Text=servers[i][3];}
        probe.Enabled=true;chosen=i;
        for(int j=0;j<8;j++){((Tile)tiles[j]).Picked=j==i;tiles[j].Invalidate();}
        selected.Text=i==7?"输入服务器地址  ·  默认端口 13726":"已选  "+servers[i][0]+"   /   "+servers[i][1];
        server.ReadOnly=i!=7;server.Text=servers[i][2];if(i==7)server.Focus();next.Enabled=true;
    }
    internal static string Normalize(string s){
        string[] a=s.Trim().ToLowerInvariant().Split(':');int port=13726;
        if(a.Length>2||a[0].Length>253||a[0].Split('.').Any(x=>!Regex.IsMatch(x,@"^[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?$"))||(a.Length==2&&(!Regex.IsMatch(a[1],@"^\d{1,5}$")||!int.TryParse(a[1],out port)||port<1||port>65535)))throw new Exception("请填写合法的服务器域名或 IPv4 地址，端口范围为 1–65535。");
        IPAddress ip;
        if(Regex.IsMatch(a[0],@"^[\d.]+$") && (!IPAddress.TryParse(a[0],out ip)||ip.ToString()!=a[0]))throw new Exception("请检查 IPv4 地址。");
        return a[0]+":"+port;
    }
    void Next(){
        if(chosen<0)return;
        if(automatic.Checked&&chosen<7&&(DateTime.UtcNow-checkedAt).TotalSeconds>42)RefreshLive();
        if(automatic.Checked&&chosen<7&&busyLive&&(latest==null||(DateTime.UtcNow-checkedAt).TotalSeconds>42)){selected.Text="正在确认服务器是否开放，请稍候。关闭自动选服可手动继续。";return;}
        try{var v=Normalize(server.Text);if(v!=address&&chosen==7){code.Clear();account.Clear();}address=v;Stage(2);}catch(Exception e){Warn(e.Message);}
    }
    void Warn(string s){MessageBox.Show(this,s,"OW1 社区服助手",MessageBoxButtons.OK,MessageBoxIcon.Information);}
    void OpenWeb(string link){
        try{Process.Start(new ProcessStartInfo("microsoft-edge:"+link){UseShellExecute=true});}catch{Warn("无法打开 Edge，请访问 "+link);}
    }
    void Sources(){
        var s="OW1 社区服助手 3.2.1    /    Windows x64\r\n\r\n"+
            "选服页每 30 秒查询一次。开放表示登录服务和大厅都回应了，人数为 0 也可开放。未确认不代表停服。邀请码、注册名额及实际对局需进服确认。自动顺序为新加坡、西伯利亚、大洋洲、法兰克福、欧洲、北美 Glorp、北美 Logo。手选的开放服优先，关闭自动选服可固定服务器。自定义地址请点检测此服。默认直连检测仅影响状态查询，服务器可能看到直连出口 IP。取消勾选可改用系统网络。\r\n\r\n"+
            "默认先尝试 HTTPS，失败后尝试 BT。只用直链可选「仅 HTTPS 下载」。手动选择夸克或百度时需要自行确认下载。请只下载 25.8G 的 104319 游戏包，放到安装目录或系统下载目录，助手会自动检查。若有两层 7z，建议共预留 90 GB。下载中断请选原目录，解压中断需重新解压。战网需从托盘完全退出。\r\n\r\n"+
            "基于 OpenWatch 1.0.8 的非官方修改版。启动器会在游戏进程中加载社区组件。来源为教程存档或自填直链，SHA-256 仅核对文件一致性。BT 使用 DHT 和节点交换，其他节点可见 IP 和资源标识，已禁用文件上传。若安全软件拦截，请停止并核实来源。\r\n\r\n"+
            "OpenWatch © 2026 OpenWatch Team · Snapshot License 1.0。\r\n仅限非商业使用。7zr 26.04 © Igor Pavlov，Public domain。\r\n\r\nBT 组件及第三方声明见源码 PEER-NOTICES.txt。点击「是」查看源码与许可。";
        if(MessageBox.Show(this,s,"使用帮助与许可",MessageBoxButtons.YesNo,MessageBoxIcon.Information)==DialogResult.Yes)OpenWeb(Repository);
    }
    void Browse(){
        if(mode.SelectedIndex==0||mode.SelectedIndex>=3){using(var d=new FolderBrowserDialog{Description="选择父目录，将新建或续用 OW1-104319 文件夹。"}){
            if(d.ShowDialog(this)==DialogResult.OK)path.Text=Path.GetFileName(d.SelectedPath)=="OW1-104319"?d.SelectedPath:Path.Combine(d.SelectedPath,"OW1-104319");
        }}else using(var d=new OpenFileDialog{Filter=mode.SelectedIndex==1?"OW1 |Overwatch.exe":"7-Zip |*.7z"}){if(d.ShowDialog(this)==DialogResult.OK)path.Text=d.FileName;}
    }
    internal static bool Compatible(string exe){
        try{
            if(!File.Exists(exe)||!Path.GetFileName(exe).Equals("Overwatch.exe",StringComparison.OrdinalIgnoreCase))return false;
            var d=new FileInfo(exe).Directory;
            if(!d.Name.Equals("_retail_",StringComparison.OrdinalIgnoreCase)||d.Parent==null)return false;
            var root=d.Parent.FullName;
            if(!Directory.Exists(Path.Combine(root,"Data")))return false;
            var lines=File.ReadAllLines(Path.Combine(root,".build.info"));
            var head=lines[0].Split('|').Select(c=>c.Split('!')[0]).ToArray();
            int a=Array.IndexOf(head,"Active"),v=Array.IndexOf(head,"Version"),p=Array.IndexOf(head,"Product");
            var activeRows=lines.Skip(1).Select(z=>z.Split('|')).Where(r=>a>=0&&v>=0&&r.Length>Math.Max(Math.Max(a,v),p)&&r[a]=="1").ToList();
            var row=activeRows.LastOrDefault(r=>p>=0&&r[p]=="pro")??activeRows.FirstOrDefault();
            return row!=null&&row[v]=="1.74.0.0.104319";
        }catch{return false;}
    }
    internal static string FindGame(string root,int depth=4){
        if(!Directory.Exists(root)||depth<0||(File.GetAttributes(root)&FileAttributes.ReparsePoint)!=0)return "";
        var file=Path.Combine(root,"_retail_","Overwatch.exe");
        if(Compatible(file))return file;
        foreach(var d in Directory.EnumerateDirectories(root)){
            string n=Path.GetFileName(d).ToLowerInvariant();if(n=="data"||n=="_retail_")continue;
            var result=FindGame(d,depth-1);if(result!="")return result;
        }
        return "";
    }
    internal static void CheckPath(string root){
        if(!Path.IsPathRooted(root)||root.StartsWith(@"\\")||root.Length>154||root.Length<4)throw new Exception("请选择一个较短的本地目录，例如 D:\\Games\\OW1-104319。");
        for(var d=new DirectoryInfo(root);d!=null;d=d.Parent){
            if(d.Exists && ((d.Attributes&FileAttributes.ReparsePoint)!=0 || File.Exists(Path.Combine(d.FullName,".build.info")) || Directory.Exists(Path.Combine(d.FullName,"_retail_"))))throw new Exception("请选择独立的文件夹，不能放在已有游戏或目录链接中。");
        }
    }
    void Report(string title,string msg,int value=-1){
        if(!IsHandleCreated || IsDisposed || !active)return;
        BeginInvoke((Action)delegate{if(!active||cancel==null||cancel.IsCancellationRequested)return;progressLabel.Text=title;detail.Text=msg;bar.Style=value<0?ProgressBarStyle.Marquee:ProgressBarStyle.Continuous;bar.Value=Math.Max(0,Math.Min(1000,value));});
    }
    static string Hex(byte[] b){return BitConverter.ToString(b).Replace("-","").ToLowerInvariant();}
    internal static string UnpackTool(string folder,string name,string expected){
        Directory.CreateDirectory(folder);
        string dest=Path.Combine(folder,name);
        using(var src=Assembly.GetExecutingAssembly().GetManifestResourceStream(name))
        using(var alg=SHA256.Create()){
            if(src==null||Hex(alg.ComputeHash(src))!=expected)throw new Exception(name+" 内置资源损坏，请重新获取助手。");
            src.Position=0;
            if(!File.Exists(dest)){
                string tmp=dest+"."+Guid.NewGuid().ToString("N")+".tmp";
                try{
                    using(var f=new FileStream(tmp,FileMode.CreateNew,FileAccess.Write,FileShare.None))src.CopyTo(f);
                    try{File.Move(tmp,dest);}catch(IOException){if(!File.Exists(dest))throw;}
                }finally{if(File.Exists(tmp))File.Delete(tmp);}
            }
            using(var f=File.OpenRead(dest))if(Hex(alg.ComputeHash(f))!=expected)throw new Exception("本地组件校验失败，请检查文件或安全软件记录。\r\n"+dest);
        }
        return dest;
    }
    static void Space(string dir,long bytes){
        var drive=new DriveInfo(Path.GetPathRoot(dir));
        if(drive.DriveType!=DriveType.Fixed||drive.DriveFormat=="FAT32")throw new Exception("请使用可存放大文件的本地磁盘。");
        if(drive.AvailableFreeSpace<bytes)throw new Exception(String.Format("磁盘剩余 {0:F1} GiB，本步骤至少需要 {1:F1} GiB。请换盘或清理空间后再试。",drive.AvailableFreeSpace/(double)GB,bytes/(double)GB));
    }
    internal static void Transfer(string url,string dest,long total,CancellationToken token,Action<long,double> update){
        long start=File.Exists(dest)?new FileInfo(dest).Length:0;
        if(start==total)return;
        if(start>total)throw new InvalidDataException("临时文件过大，请将它移出后重试。");
        var request=(HttpWebRequest)WebRequest.Create(url);
        request.AllowAutoRedirect=false;request.Timeout=22000;request.ReadWriteTimeout=35000;request.UserAgent="OW1CommunitySetup/3.2.1";request.AutomaticDecompression=DecompressionMethods.None;
        request.Headers[HttpRequestHeader.AcceptEncoding]="identity";
        if(start>0)request.AddRange(start);
        using(token.Register(request.Abort))
        using(var response=(HttpWebResponse)request.GetResponse()){
            if(response.ResponseUri.Scheme!="https" || response.ContentLength!=total-start ||
               (start>0 && (response.StatusCode!=HttpStatusCode.PartialContent || response.Headers["Content-Range"]!="bytes "+start+"-"+(total-1)+"/"+total))||
               (start==0 && response.StatusCode!=HttpStatusCode.OK))throw new InvalidDataException("下载源返回的文件大小或续传范围不匹配。");
            using(var input=response.GetResponseStream())
            using(var f=new FileStream(dest,FileMode.Append,FileAccess.Write,FileShare.Read,1024*1024)){
                if(f.Length!=start)throw new IOException("文件已被其他程序更改。");
                var buf=new byte[262144];long amount=0;int n;var sw=Stopwatch.StartNew();
                while((n=input.Read(buf,0,buf.Length))>0){
                    token.ThrowIfCancellationRequested();
                    f.Write(buf,0,n);amount+=n;
                    if(sw.ElapsedMilliseconds>=500){update(f.Position,amount/1048576.0/sw.Elapsed.TotalSeconds);sw.Restart();amount=0;}
                }
                if(f.Length!=total)throw new IOException("下载连接中断。");
            }
        }
    }
    static readonly string[] Mirrors=ConfiguredMirrors(new string[]{
        GameUrl,GameUrl.Replace("dn721805.ca.archive.org/0/","ia600801.us.archive.org/2/"),
        GameUrl.Replace("dn721805.ca.archive.org/0/","ia800801.us.archive.org/2/"),Fallback});
    internal static byte[] Piece(string url,long pos,int len,long total,CancellationToken token,int timeout=16500){
        var r=(HttpWebRequest)WebRequest.Create(url);r.Timeout=timeout;r.ReadWriteTimeout=timeout;r.AllowAutoRedirect=false;
        r.UserAgent="OW1CommunitySetup/3.2.1";r.AddRange(pos,pos+len-1);r.Headers[HttpRequestHeader.AcceptEncoding]="identity";
        using(token.Register(r.Abort))using(var response=(HttpWebResponse)r.GetResponse()){
            string range="bytes "+pos+"-"+(pos+len-1)+"/"+total;
            if(response.ResponseUri.Scheme!="https"||response.StatusCode!=HttpStatusCode.PartialContent||
                response.ContentLength!=len||response.Headers["Content-Range"]!=range)throw new InvalidDataException("节点未正确支持分段下载。");
            byte[] data=new byte[len];int bytes=0;
            using(var input=response.GetResponseStream()){
                while(bytes<len){
                    token.ThrowIfCancellationRequested();int n=input.Read(data,bytes,len-bytes);
                    if(n==0)throw new IOException("连接提前关闭。");bytes+=n;
                }
            }
            return data;
        }
    }
    internal static void ParallelDownload(string[] urls,string dest,long size,int chunk,CancellationToken token,Action<long,double> update){
        using(var group=CancellationTokenSource.CreateLinkedTokenSource(token))
        using(var file=new FileStream(dest,FileMode.Append,FileAccess.Write,FileShare.Read,262144)){
            long start=file.Length,next=start;
            if(next>size)throw new IOException("临时文件过大，请移走后重试。");
            var watch=Stopwatch.StartNew();var pending=new Queue<Task<byte[]>>();int serial=0;
            update(start,0);
            try{
                while(file.Length<size){
                    token.ThrowIfCancellationRequested();
                    while(pending.Count<3&&next<size){
                        long offset=next;int len=(int)Math.Min(chunk,size-next),first=serial++%urls.Length;next+=len;
                        var ct=group.Token;
                        pending.Enqueue(Task.Run(delegate{
                            for(int i=0;;i++){
                                ct.ThrowIfCancellationRequested();
                                try{return Piece(urls[(first+i)%urls.Length],offset,len,size,ct);}
                                catch{if(i+1>=urls.Length)throw;ct.WaitHandle.WaitOne(350);}
                            }
                        },ct));
                    }
                    var piece=pending.Dequeue().GetAwaiter().GetResult();
                    token.ThrowIfCancellationRequested();file.Write(piece,0,piece.Length);file.Flush();
                    update(file.Length,(file.Length-start)/1048576.0/Math.Max(.01,watch.Elapsed.TotalSeconds));
                }
            }finally{
                group.Cancel();
                foreach(var job in pending)try{job.GetAwaiter().GetResult();}catch{}
            }
        }
    }
    string Fetch(string file,CancellationToken token,int which){
        var partial=file+".part";
        if(File.Exists(file))return file;
        if(File.Exists(partial)&&(File.GetAttributes(partial)&FileAttributes.ReparsePoint)!=0)throw new Exception("不能使用链接文件续传。");
        long has=File.Exists(partial)?new FileInfo(partial).Length:0;
        if(has>GameSize)throw new Exception("临时文件过大，请移走 client.7z.part 后重试。");
        if(has==GameSize)return partial;
        var root=Path.GetDirectoryName(file);
        if(IsCloud(which))return Cloud(root,which,token);
        if(which==3){PeerFetch(file,token);return file;}
        if(which==0){
            foreach(var folder in new[]{root,Application.StartupPath,Downloads()}){
                var local=Adjacent(folder);
                if(local!="")return local;
            }
        }
        return InApp(which,token,()=>DownloadHttps(file,token,which),
            delegate{PeerFetch(file,token);return file;}, RetryInApp);
    }
    string DownloadHttps(string file,CancellationToken token,int which){
        var partial=file+".part";
        long has=File.Exists(partial)?new FileInfo(partial).Length:0;
        if(has==GameSize)return partial;
        Report("正在优选下载源","在启动器内检查分段响应、原包大小和 7z 文件头。");
        var urls=Available(which==4?new[]{custom}:Mirrors,token);
        if(urls.Length==0){
            if(which==4)throw new Exception("直链未通过检测。请核对有效期、版本与分段支持。分享页面请使用网盘模式。");
            throw new SourceUnavailable("HTTPS 下载地址均未通过分段检测。");
        }
        Space(file,GameSize-has+30000000000L);
        var ticker=Stopwatch.StartNew();
        Action<long,double> draw=(pos,speed)=>{
            if(speed>0&&ticker.ElapsedMilliseconds<450&&pos<GameSize)return;
            ticker.Restart();
            string stats=speed>0?String.Format("{0:F1} MiB/s    ·    预计剩余 {1:N0} 分钟",speed,Math.Ceiling((GameSize-pos)/1048576.0/speed/60)):"正在连接下载节点…";
            Report("下载游戏    "+(pos*100.0/GameSize).ToString("F1")+"%",String.Format("{0:F2} / 27.71 GB     ·     {1}\r\n\r\n{2}",pos/1e9,stats,partial),(int)(pos*1000/GameSize));
        };
        try{ParallelDownload(urls,partial,GameSize,4*1024*1024,token,draw);return partial;}
        catch(UnauthorizedAccessException){throw;}
        catch{token.ThrowIfCancellationRequested();}
        for(int attempt=0;attempt<urls.Length;attempt++){
            token.ThrowIfCancellationRequested();
            Report("正在切换下载线路","已保留下载进度，正在尝试单连接续传。");
            try{Transfer(urls[attempt],partial,GameSize,token,draw);return partial;}
            catch(Exception ex){
                token.ThrowIfCancellationRequested();
                if(ex is UnauthorizedAccessException || (ex.HResult & 65535)==112)throw;
                if(attempt==urls.Length-1)throw new SourceUnavailable("HTTPS 下载中断，已保留进度。");
                token.WaitHandle.WaitOne(1200);
            }
        }
        throw new IOException("下载未完成。");
    }
    internal static string Digest(string file,CancellationToken token,Action<int> show){
        using(var s=File.OpenRead(file))using(var hash=SHA256.Create()){
            var b=new byte[1048576];int n;int prev=-1;
            while((n=s.Read(b,0,b.Length))>0){
                token.ThrowIfCancellationRequested();hash.TransformBlock(b,0,n,null,0);
                int pc=(int)(s.Position*100/s.Length);
                if(pc!=prev){show(pc);prev=pc;}
            }
            hash.TransformFinalBlock(b,0,0);return Hex(hash.Hash);
        }
    }
    internal static string Extract(string tool,string package,string target,CancellationToken token,Action<int> notify){
        var start=new ProcessStartInfo(tool,"x -y -x!Launcher.exe -aos -bsp1 -bso0 -bse1 -o\""+target+"\" -- \""+package+"\""){
            UseShellExecute=false,CreateNoWindow=true,RedirectStandardOutput=true,RedirectStandardInput=true,WorkingDirectory=Path.GetDirectoryName(tool)};
        using(var p=Process.Start(start)){
            p.StandardInput.Close();
            using(token.Register(delegate{try{if(!p.HasExited)p.Kill();}catch{}})){
                var buf=new char[512];int n,old=-1;string tail="";
                while((n=p.StandardOutput.Read(buf,0,buf.Length))>0){
                    string line=tail+new string(buf,0,n);
                    var hits=Regex.Matches(line,@"\b(\d{1,3})%");
                    if(hits.Count>0){int pc=int.Parse(hits[hits.Count-1].Groups[1].Value);if(pc>old&&pc<=100){notify(pc);old=pc;}}
                    tail=line.Substring(Math.Max(0,line.Length-6));
                }
                p.WaitForExit();token.ThrowIfCancellationRequested();
                if(p.ExitCode!=0)throw new Exception("解压失败，7-Zip 退出码 "+p.ExitCode+"。请检查磁盘空间或安全软件记录。");
            }
        }
        string game=FindGame(target);
        if(game=="")throw new Exception("未找到匹配的 OW1 安装。请检查 .build.info、Data 和 _retail_ 文件夹。");
        return game;
    }
    string Prepare(int choice,string file,string root,CancellationToken token){
        if(choice==1){if(!Compatible(file))throw new Exception("所选程序不属于 OW1 1.74.0.0.104319，或缺少 Data / .build.info。");return file;}
        CheckPath(root);Directory.CreateDirectory(root);
        var target=Path.Combine(root,"Game");
        if(Directory.Exists(target)){
            var found=FindGame(target);if(found!="")return found;
            throw new Exception("Game 目录已存在但版本不匹配，请另选安装位置。不会覆盖原有文件。");
        }
        if(choice==0||choice>=3)file=Fetch(Path.Combine(root,"client.7z"),token,choice);
        bool wrapped=false;
        if((choice==2||IsCloud(choice))&&!file.EndsWith(".part")){
            string original=file;file=UnwrapIfNeeded(file,root,token);wrapped=file!=original;
        }
        if(!File.Exists(file)||new FileInfo(file).Length!=GameSize)throw new Exception("请选择教程中的原始 7z 文件，大小应为 27,710,552,582 字节。");
        if(!wrapped&&Digest(file,token,pc=>Report("校验游戏包   "+pc+"%","对照原包的 SHA-256 摘要，校验完成后自动解压。",pc*10))!=GameHash){
            if((choice==0||choice>=3)&&file.EndsWith(".part")){var bad=file+".invalid-"+DateTime.Now.ToString("yyyyMMddHHmmss"); File.Move(file,bad);}
            throw new Exception("游戏包校验失败，已停止解压。请重新下载教程原包。");
        }
        if((choice==0||choice>=3)&&file.EndsWith(".part")){var end=file.Substring(0,file.Length-5);File.Move(file,end);file=end;}
        token.ThrowIfCancellationRequested();
        Space(target,30000000000L);
        var tool=UnpackTool(Path.Combine(home,"Tools-26.04"),"7zr.exe",ToolHash);
        var stage=Path.Combine(root,"extract-"+Guid.NewGuid().ToString("N").Substring(0,10));
        Directory.CreateDirectory(stage);
        Report("正在解压","正在解压到独立目录，机械硬盘上可能需要较长时间。");
        string exe;
        try{
            exe=Extract(tool,file,stage,token,pc=>Report("正在解压   "+pc+"%","等待版本检查，原压缩包将保留。",pc*10));
            token.ThrowIfCancellationRequested();
            Directory.Move(stage,target);
        }finally{
            if(Directory.Exists(stage)&&Path.GetDirectoryName(stage)==root&&Path.GetFileName(stage).StartsWith("extract-")){
                try{Directory.Delete(stage,true);}catch{}
            }
        }
        return target+exe.Substring(stage.Length);
    }
    static bool Running(string name){
        var all=Process.GetProcessesByName(name);foreach(var p in all)p.Dispose();return all.Length!=0;
    }
    internal static void RunClient(string client,string host,string user,byte[] secret,string invite,bool create,string exe,bool fix){
        var pi=new ProcessStartInfo(client,"--local-join"){WorkingDirectory=Path.GetDirectoryName(client),UseShellExecute=false,RedirectStandardInput=true};
        using(var held=File.OpenRead(client))using(var sha=SHA256.Create()){
            if(Hex(sha.ComputeHash(held))!=ClientHash)throw new Exception("启动器校验失败。");
            using(var proc=Process.Start(pi)){
                var plain=ProtectedData.Unprotect(secret,null,DataProtectionScope.CurrentUser);
                byte[] payload=null;
                try{
                    var json=new JavaScriptSerializer().Serialize(new {Server=host,Account=user,Password=Encoding.UTF8.GetString(plain),Code=create?invite:"",Register=create,Game=exe,Args=fix?"--tank_Region=US":""});
                    payload=Encoding.UTF8.GetBytes(json);
                    using(var pipe=proc.StandardInput.BaseStream){pipe.Write(payload,0,payload.Length);pipe.Flush();}
                }finally{
                    Array.Clear(plain,0,plain.Length);if(payload!=null)Array.Clear(payload,0,payload.Length);
                }
                if(proc.WaitForExit(1350))throw new Exception("启动器已提前退出，请关闭重复的 OpenWatch 或检查安全软件记录。");
            }
        }
    }
    async void StartWizard(){
        if(active)return;
        string user=account.Text.Trim(),invite=code.Text.Trim(),host=address, file=path.Text.Trim().Trim('"');
        int choice=mode.SelectedIndex;bool installOnly=only.Checked,create=reg.Checked,fix=region.Checked;
        byte[] secret=null;
        try{
            if(!installOnly && (user==""||Encoding.UTF8.GetByteCount(user)>255||password.Text.Length==0||Encoding.UTF8.GetByteCount(password.Text)>1024))throw new Exception("请填写社区服用户名和密码，密码最多 1024 个 UTF-8 字节。");
            if(create&&(!Regex.IsMatch(user,@"^\p{L}[\p{L}0-9]{2,11}$")||Regex.IsMatch(user,"^(bot|nul|con|prn|aux|com[1-9]|lpt[1-9])$",RegexOptions.IgnoreCase)))throw new Exception("新用户名请用 3–12 位字母或数字，以字母开头，避开 Bot 等保留名称。");
            if(create&&(password.Text!=confirm.Text||invite==""||Encoding.UTF8.GetByteCount(invite)>1024))throw new Exception("请确保两次密码一致，并填写此服务器的邀请码。");
            if(!agree.Checked)throw new Exception("请先阅读并勾选使用授权和下载方式。");
            if(!Regex.IsMatch(file,@"^[A-Za-z]:\\")||file.IndexOf('"')>=0)throw new Exception("请选择本机磁盘上的路径。");
            file=Path.GetFullPath(file).TrimEnd('\\');
            custom=choice==4?Direct(linkBox.Text):"";
            string root=(choice==0||choice>=3)?file:choice==2?Path.Combine(Path.GetDirectoryName(file),"OW1-104319"):"";
            if(!installOnly){var bytes=Encoding.UTF8.GetBytes(password.Text);
            try{secret=ProtectedData.Protect(bytes,null,DataProtectionScope.CurrentUser);}finally{Array.Clear(bytes,0,bytes.Length);}}
            ClearSecret();active=true;cancel=new CancellationTokenSource();var token=cancel.Token;
            stop.Enabled=true;stop.Text="暂停并返回";back.Visible=false;Stage(3);
            progressLabel.Text="检查安装位置";detail.Text="准备游戏文件…";bar.Value=0;
            Directory.CreateDirectory(home);
            if(choice==0||choice>=3){CheckPath(root);autoRoot=root;File.WriteAllText(Path.Combine(home,"install-location.txt"),root);}
            string exe=await Task.Run(()=>Prepare(choice,file,root,token));
            token.ThrowIfCancellationRequested();
            if(!Compatible(exe))throw new Exception("客户端版本检查失败。");
            File.WriteAllText(last,exe);known=exe;mode.SelectedIndex=1;path.Text=exe;
            if(installOnly){
                progressLabel.Text="游戏已就绪";bar.Style=ProgressBarStyle.Continuous;bar.Value=1000;
                detail.Text="已识别 OW1 版本 1.74.0.0.104319，位置已保存。选择返回设置可注册或登录。\r\n\r\n"+exe;
                login.Checked=true;back.Visible=true;stop.Text="完成";stop.Enabled=true;return;
            }
            var client=ClientPath();
            while(Running("Battle.net")||Running("Overwatch")||Running("OpenWatchLauncher")||Running("OW1Client")){
                Report("等待关闭战网或游戏","请在托盘中完全退出战网，并关闭其他守望先锋或 OpenWatch 窗口。关闭后将自动继续，无需重新输入密码。",1000);
                await Task.Delay(1600,token);
            }
            token.ThrowIfCancellationRequested();
            if(!await CheckBeforeJoin(client,host,token))return;
            token.ThrowIfCancellationRequested();stop.Enabled=false;
            Report(create?"正在交给启动器注册并登录":"正在交给启动器登录","即将连接 "+host+"。请在 OpenWatch 中查看登录结果和检查提示。",1000);
            await Task.Run(()=>RunClient(client,host,user,secret,invite,create,exe,fix));
            active=false;Close();
        }catch(Exception e){
            if(!active)Warn(e.Message);
            else if(cancel.IsCancellationRequested){Stage(2);agree.Checked=false;}
            else{
                progressLabel.Text="准备未完成";detail.Text=e is UnauthorizedAccessException?"当前目录无法写入，请改选自己有权限的文件夹。":e.Message;bar.Style=ProgressBarStyle.Continuous;bar.Value=0;
                back.Visible=true;stop.Text="关闭";stop.Enabled=true;
            }
        }finally{
            custom="";if(secret!=null)Array.Clear(secret,0,secret.Length);
            if(cancel!=null){cancel.Dispose();cancel=null;}active=false;
        }
    }
    [System.Runtime.InteropServices.DllImport("user32.dll")]static extern bool SetProcessDPIAware();
    [STAThread]static void Main(){
        SetProcessDPIAware();
        ThreadPool.SetMinThreads(24,24);Application.EnableVisualStyles();Application.SetCompatibleTextRenderingDefault(false);
        ServicePointManager.SecurityProtocol=SecurityProtocolType.Tls12;ServicePointManager.DefaultConnectionLimit=8;
        bool fresh;
        using(var gate=new Mutex(true,@"Local\OW1LocalSetup_104319",out fresh)){
            if(!fresh){MessageBox.Show("助手已开启，请查看现有窗口。");return;}
            try{Application.Run(new Setup());}catch(Exception ex){MessageBox.Show(ex.Message,"OW1 社区服助手");}
        }
    }
}

'''.encode('utf8'))

# Cloud.cs
emit('Cloud.cs', '51de985846a5b534dc512a27e4853600f9c72771555ab8a2670d25bb5e60b319', r'''// OW1 Community Setup 3.1. See LICENSE.
using System;
using System.IO;
using System.Linq;
using System.Reflection;
using System.Windows.Forms;
using System.Collections.Generic;
using System.Threading;
using System.Diagnostics;
using Microsoft.Win32;

internal partial class Setup {
    static readonly string[] shares=ReadShares();
    static string[] ReadShares(){
        using(var s=Assembly.GetExecutingAssembly().GetManifestResourceStream("shares.txt")){
            if(s!=null)using(var r=new StreamReader(s)){
                var a=r.ReadToEnd().Trim().Split(new[]{'\r','\n'},StringSplitOptions.RemoveEmptyEntries);
                if(a.Length==4&&a[0].StartsWith("https://pan.quark.cn/s/")&&a[2].StartsWith("https://pan.baidu.com/s/"))return a;
            }
        }
        return new[]{"","","",""};
    }
    Button copyCode,copyDir,pickFile,again;
    Label tip;
    string cloudRoot="",manual="";
    int disk;
    void BuildCloud(){
        copyCode=B(third,0,302,133,43,"复制提取码",delegate{CopyValue(shares[disk+1]);});
        copyDir=B(third,140,302,144,43,"复制保存路径",delegate{CopyValue(cloudRoot);});
        again=B(third,291,302,136,43,"重开网盘",delegate{OpenWeb(shares[disk]);});
        pickFile=B(third,434,302,145,43,"手动选包…",delegate{
            using(var d=new OpenFileDialog{Filter="7-Zip |*.7z",Title="选择下载好的 OW1 原包"}){
                if(d.ShowDialog(this)==DialogResult.OK)Interlocked.Exchange(ref manual,d.FileName);
            }
        });
        ShowCloud(false);
    }
    void CopyValue(string v){
        try{Clipboard.SetText(v);}catch{Warn("无法写入剪贴板，请手动复制。");}
    }
    void ShowCloud(bool on){tip.Visible=!on;foreach(var b in new[]{copyCode,copyDir,again,pickFile})b.Visible=on;}
    static string Downloads(){
        try{
            string s=Registry.GetValue(@"HKEY_CURRENT_USER\Software\Microsoft\Windows\CurrentVersion\Explorer\User Shell Folders","{374DE290-123F-4565-9164-39C4925E467B}",null) as string;
            if(!String.IsNullOrEmpty(s))return Environment.ExpandEnvironmentVariables(s);
        }catch{}
        return Path.Combine(Environment.GetFolderPath(Environment.SpecialFolder.UserProfile),"Downloads");
    }
    internal static string InFolder(string d){
        try{
            if(string.IsNullOrEmpty(d)||d.StartsWith(@"\\")||!Directory.Exists(d)||new DriveInfo(Path.GetPathRoot(d)).DriveType==DriveType.Network||
                (File.GetAttributes(d)&FileAttributes.ReparsePoint)!=0)return "";
            string match=Adjacent(d);if(match!="")return match;
            foreach(string f in Directory.EnumerateFiles(d,"*104319*.7z").Take(16)){
                if((File.GetAttributes(f)&FileAttributes.ReparsePoint)!=0)continue;
                using(var input=File.Open(f,FileMode.Open,FileAccess.Read,FileShare.Read)){
                    if(input.Length<27000000000L||input.Length>28500000000L)continue;
                    byte[] h=new byte[6];if(input.Read(h,0,6)==6&&Hex(h)=="377abcaf271c")return f;
                }
            }
        }catch{}
        return "";
    }
    internal static string Locate(IEnumerable<string> dirs){
        foreach(var d in dirs.Distinct(StringComparer.OrdinalIgnoreCase)){
            string f=InFolder(d);if(f!="")return f;
            try{
                if(String.IsNullOrEmpty(d)||d.StartsWith(@"\\")||!Directory.Exists(d)||new DriveInfo(Path.GetPathRoot(d)).DriveType==DriveType.Network)continue;
                foreach(var sub in Directory.EnumerateDirectories(d,"OpenWatch*").Take(8)){
                    f=InFolder(sub);if(f!="")return f;
                }
            }catch{}
        }
        return "";
    }
    void CloudScreen(string root){
        ShowCloud(true);
        progressLabel.Text=(disk==0?"夸克网盘":"百度网盘")+"    /    提取码  "+shares[disk+1];
        bar.Style=ProgressBarStyle.Marquee;
        detail.Text="在网盘里只下载文件名含 104319 的 25.8G 压缩包。按提示登录或打开网盘客户端，无需下载其他启动器。\r\n\r\n保存到下方目录或系统「下载」后将自动继续。其他目录请点「手动选包」。\r\n"+root;
    }
    // Only stream the inner archive into a newly created file. No entry paths or executables
    // from an outer wrapper are used. Verify the original digest before installation.
    internal static void Unwrap(string tool,string package,string dest,long expected,CancellationToken ct,Action<int> notify){
        var start=new ProcessStartInfo(tool,"e -so -r -bse0 -bsp0 -- \""+package+"\" *.7z"){
            UseShellExecute=false,CreateNoWindow=true,RedirectStandardOutput=true,RedirectStandardInput=true,WorkingDirectory=Path.GetDirectoryName(tool)};
        using(var p=Process.Start(start)){
            try{
                p.StandardInput.Close();
                using(ct.Register(delegate{try{if(!p.HasExited)p.Kill();}catch{}}))
                using(var f=new FileStream(dest,FileMode.CreateNew,FileAccess.Write,FileShare.None)){
                    byte[] buf=new byte[262144];int n,old=-1;
                    while((n=p.StandardOutput.BaseStream.Read(buf,0,buf.Length))>0){
                        ct.ThrowIfCancellationRequested();
                        if(n+f.Position>expected)throw new InvalidDataException("内层文件超出原包大小。");
                        f.Write(buf,0,n);int pc=(int)(f.Position*100/expected);
                        if(pc!=old){notify(pc);old=pc;}
                    }
                    p.WaitForExit();ct.ThrowIfCancellationRequested();
                    if(p.ExitCode!=0||f.Length!=expected)throw new InvalidDataException("未找到匹配的内层原包，请确认下载的是教程中 104319 版本的完整 7z。");
                }
            }finally{try{if(!p.HasExited)p.Kill();}catch{}}
        }
    }
    string UnwrapIfNeeded(string file,string root,CancellationToken ct){
        using(var f=File.OpenRead(file)){
            byte[] hdr=new byte[32];
            if(f.Read(hdr,0,32)!=32||!Hex(hdr).StartsWith("377abcaf271c"))throw new InvalidDataException("请选择下载完成的 7z 压缩包。");
            if(Hex(hdr)==FirstBlock)return file;
            if(f.Length<27000000000L||f.Length>28500000000L)throw new InvalidDataException("大小不匹配，请只选 25.8G 的 104319 游戏包。");
        }
        Space(root,GameSize+30000000000L);
        string tmp=Path.Combine(root,"inner-"+Guid.NewGuid().ToString("N")+".tmp");
        var dest=Path.Combine(root,"client.7z");
        if(File.Exists(dest))throw new Exception("目录内已有 client.7z，请选择它导入或更换目录。");
        try{
            var tool=UnpackTool(Path.Combine(home,"Tools-26.04"),"7zr.exe",ToolHash);
            Unwrap(tool,file,tmp,GameSize,ct,pc=>Report("正在读取网盘外层包    "+pc+"%","仅提取内层游戏包，随后检查文件摘要。",pc*10));
            if(Digest(tmp,ct,pc=>Report("校验内层原包    "+pc+"%","核对 SHA-256 摘要。",pc*10))!=GameHash)
                throw new InvalidDataException("内层游戏包摘要不符，已停止。");
            File.Move(tmp,dest);return dest;
        }finally{if(File.Exists(tmp))File.Delete(tmp);}
    }
    string Cloud(string root,int choice,CancellationToken ct){
        disk=choice==6?2:0;
        string down=Downloads();
        var dirs=new[]{root,down,Application.StartupPath,Path.Combine(down,"QuarkDownloads"),Path.Combine(down,"BaiduNetdiskDownload")};
        string found=Locate(dirs);if(found!="")return found;
        if(shares[disk]=="")throw new Exception("此构建未配置网盘。可改为导入本地 7z 原包或使用其他下载方式。");
        Space(root,30000000000L);ct.ThrowIfCancellationRequested();
        cloudRoot=root;Interlocked.Exchange(ref manual,"");
        Invoke((Action)delegate{CloudScreen(root);OpenWeb(shares[disk]);});
        try{
            while(true){
                ct.ThrowIfCancellationRequested();
                var picked=Interlocked.Exchange(ref manual,"");
                if(picked!=""){
                    if(!System.Text.RegularExpressions.Regex.IsMatch(picked,@"^[A-Za-z]:\\")||!picked.EndsWith(".7z",StringComparison.OrdinalIgnoreCase))throw new Exception("请选择本机的 7z 文件。");
                    return picked;
                }
                found=Locate(dirs);if(found!="")return found;
                ct.WaitHandle.WaitOne(2400);
            }
        }finally{Invoke((Action)delegate{ShowCloud(false);});}
    }
}
'''.encode('utf8'))

# Live.cs
emit('Live.cs', 'df81e0cc01fa2d03f55b4523f5a969521ef0f60827aa114a9af6097814fcea3c', r'''// OW1 Community Setup 3.2. See LICENSE.
using System;
using System.IO;
using System.Net.NetworkInformation;
using System.Linq;
using System.Drawing;
using System.Diagnostics;
using System.Threading;
using System.Threading.Tasks;
using System.Windows.Forms;

internal partial class Setup {
    // Server indices are stable across versions so that addresses and invite codes stay paired.
    internal static readonly int[] Priority={0,1,6,2,3,4,5};
    internal sealed class Live {
        internal string State="unknown", Title="未确认", Detail="未收到有效状态回复，可手动尝试登录";
        internal int Ms=-1,Players=-1;
        internal bool Open {get{return State=="open";}}
        internal string Metric {
            get{return !Open?"":Ms+" ms"+(Players>=0?" · "+Players+" 人":"");}
        }
        internal static Live Parse(string row){
            var s=new Live();string[] a=row.Trim().Split(' ');int ms,count;
            if(a.Length==3&&a[0]=="open"&&int.TryParse(a[1],out ms)&&ms>=0&&ms<=30000&&int.TryParse(a[2],out count)&&count>=-1){
                s.State="open";s.Title="开放";s.Ms=ms;s.Players=count;
                s.Detail="登录服务和大厅均在线   ·   "+s.Metric;
            }else if(row=="signin"){s.State=row;s.Title="仅登录";s.Detail="登录服务有回应，大厅未确认";}
            else if(row=="refused"){s.State=row;s.Title="连接被拒";s.Detail="登录连接被拒绝，可能尚未开放";}
            else if(row=="version"){s.State=row;s.Title="版本差异";s.Detail="服务端版本或协议有差异，暂不自动选择";}
            else if(row=="lobby"){s.State=row;s.Title="仅大厅";s.Detail="大厅在线，登录服务未确认";}
            else if(row=="error"){s.State=row;s.Title="检测失败";s.Detail="本机状态组件未能正常完成，请重新检测";}
            return s;
        }
    }
    static string ServerName(int i){return servers[i][0]+" / "+servers[i][1];}
    internal static int Best(Live[] rows,int preferred){
        if(preferred>=0&&preferred<7&&rows[preferred].Open)return preferred;
        foreach(var i in Priority)if(rows[i].Open)return i;
        return -1;
    }
    static string[] Presets(){return servers.Take(7).Select(x=>x[2]).ToArray();}
    internal static Live[] ReadLive(string exe,string[] hosts,CancellationToken token,int nic=0){
        token.ThrowIfCancellationRequested();
        string args="--local-list "+(nic>0?"if="+nic+" ":"")+String.Join(" ",hosts.Select(Normalize));
        var opts=new ProcessStartInfo(exe,args){UseShellExecute=false,RedirectStandardOutput=true,CreateNoWindow=true,WorkingDirectory=Path.GetDirectoryName(exe)};
        using(var p=Process.Start(opts))
        using(token.Register(delegate{try{if(!p.HasExited)p.Kill();}catch{}})){
            if(!p.WaitForExit(12000)){try{p.Kill();}catch{}throw new TimeoutException();}
            token.ThrowIfCancellationRequested();
            var rows=p.StandardOutput.ReadToEnd().Split(new[]{'\n','\r'},StringSplitOptions.RemoveEmptyEntries);
            if(p.ExitCode!=0||rows.Length!=hosts.Length)throw new IOException("查询进程没有返回完整状态。");
            return rows.Select(Live.Parse).ToArray();
        }
    }

    CheckBox automatic,directCheck;
    int routeId;
    string routeName="系统网络";
    bool changingRoute;
    void ChangeRoute(){
        if(changingRoute)return;
        changingRoute=true;
        try{
            routeId=0;routeName="系统网络";
            if(directCheck.Checked){
                var nic=NetworkInterface.GetAllNetworkInterfaces().Where(x=>
                    x.OperationalStatus==OperationalStatus.Up &&
                    (x.NetworkInterfaceType==NetworkInterfaceType.Wireless80211||x.NetworkInterfaceType==NetworkInterfaceType.Ethernet)&&
                    x.Supports(NetworkInterfaceComponent.IPv4)&&
                    x.GetIPProperties().GatewayAddresses.Any(g=>g.Address.AddressFamily==System.Net.Sockets.AddressFamily.InterNetwork&&g.Address.ToString()!="0.0.0.0"))
                    .OrderByDescending(x=>x.NetworkInterfaceType==NetworkInterfaceType.Wireless80211).FirstOrDefault();
                if(nic==null)throw new Exception("没有找到可用的 Wi-Fi 或以太网网卡。");
                if(started&&MessageBox.Show(this,"将用 "+nic.Name+" 直接查询公开状态，服务器可能看到该网络的出口 IP。仅影响本次助手的状态查询，登录、下载和游戏仍使用系统网络。是否继续？","直连检测",MessageBoxButtons.YesNo,MessageBoxIcon.Information,MessageBoxDefaultButton.Button2)!=DialogResult.Yes){
                    directCheck.Checked=false;return;
                }
                routeId=nic.GetIPProperties().GetIPv4Properties().Index;
                routeName="直连检测";
            }
            latest=null;checkedAt=DateTime.MinValue;
            foreach(Tile b in tiles){b.Signal=b.Speed=b.Metric="";b.Reachable=false;b.Invalidate();}
            if(chosen>=0)selected.Text="已更换检测线路，正在更新状态…";
            RefreshLive();
        }catch(Exception e){directCheck.Checked=false;routeId=0;routeName="系统网络";if(started)Warn(e.Message);}
        finally{changingRoute=false;}
    }
    readonly System.Windows.Forms.Timer pulse=new System.Windows.Forms.Timer{Interval=30000};
    Live[] latest;
    DateTime checkedAt=DateTime.MinValue;
    bool busyLive,started;
    int stage,preferred=-1;
    string stamp="";
    void StartLive(){
        directCheck.Checked=true;
        started=true;
        pulse.Tick+=delegate{if(!changingRoute&&stage==1&&WindowState!=FormWindowState.Minimized)RefreshLive();};
        pulse.Start();
        RefreshNetwork();
    }
    void StopLive(){pulse.Stop();pulse.Dispose();checks.Cancel();}
    void UpdateCards(Live[] data){
        latest=data;checkedAt=DateTime.UtcNow;
        stamp=DateTime.Now.ToString("HH:mm:ss");
        int total=data.Count(x=>x.Open);
        lineHint.Text=stamp+"   ·   "+routeName+"   ·   "+total+" / 7 开放   ·   30 秒刷新   ·   "+(routeId>0?"登录仍用系统网络":total==0?"可尝试直连检测":"人数以大厅回复为准");
        for(int i=0;i<7;i++){
            var t=(Tile)tiles[i];var v=data[i];
            t.Speed=v.Title;t.Metric=v.Metric;t.Reachable=v.Open;t.Signal=v.State;
            t.AccessibleDescription=v.Title+" "+v.Detail;t.Invalidate();
        }
        if(stage==1)ChooseLive();
    }
    void ChooseLive(){
        if(stage!=1||latest==null||chosen==7)return;
        if((DateTime.UtcNow-checkedAt).TotalSeconds>42){RefreshLive();return;}
        int winner=automatic.Checked?Best(latest,preferred):-1;
        if(winner>=0&&winner!=chosen){
            string from=chosen>=0?servers[chosen][0]:"";
            Pick(winner);
            selected.Text=(from==""?"已自动选择  ":"已切换至  ")+ServerName(winner)+"   ·   "+latest[winner].Metric;
        }else if(chosen>=0){
            selected.Text=ServerName(chosen)+"   ·   "+latest[chosen].Detail;
        }else selected.Text=automatic.Checked?"暂无确认开放的服务器，可手动选服或等待刷新。":"自动选服已关闭，请点击服务器卡片。";
    }
    void ClickServer(int i){
        if(i==7)automatic.Checked=false;
        preferred=i;
        Pick(i);
        if(i!=7)ChooseLive();
    }
    void AutoChanged(){
        if(automatic.Checked&&chosen==7){
            chosen=-1;preferred=-1;server.Clear();server.ReadOnly=true;
            account.Clear();code.Clear();ClearSecret();agree.Checked=false;
            var customTile=(Tile)tiles[7];customTile.Picked=false;customTile.Signal=customTile.Speed=customTile.Metric="";customTile.Reachable=false;customTile.Invalidate();
            probe.Enabled=false;next.Enabled=false;
        }
        if(automatic.Checked)preferred=-1;
        if(chosen<0&&latest==null)selected.Text="正在查询公开状态，请稍候…";
        ChooseLive();
    }
    async void RefreshLive(){
        if(!started||busyLive||stage!=1||IsDisposed)return;
        busyLive=true;directCheck.Enabled=false;refresh.Enabled=false;refresh.Text="检测中…";probe.Enabled=chosen==7;
        if(latest==null){
            foreach(var b in tiles.Take(7)){((Tile)b).Speed="查询中";b.Invalidate();}
            lineHint.Text=routeId>0?"默认直连查询状态，服务器可见出口 IP。取消勾选可改用系统网络。":"正在通过系统网络查询登录服务和大厅…";
        }
        var token=checks.Token;
        try{
            var rows=await Task.Run(()=>ReadLive(ClientPath(),Presets(),token,routeId));
            if(!IsDisposed&&!token.IsCancellationRequested)UpdateCards(rows);
        }catch(OperationCanceledException){}
        catch(Exception){
            if(!IsDisposed&&!token.IsCancellationRequested)UpdateCards(Enumerable.Range(0,7).Select(x=>Live.Parse("error")).ToArray());
        }finally{
            busyLive=false;
            if(!IsDisposed){directCheck.Enabled=true;refresh.Enabled=true;refresh.Text="立即刷新";probe.Enabled=chosen>=0;}
        }
    }
    async void Query(){
        if(chosen<0||stage!=1)return;
        if(chosen!=7){RefreshLive();return;}
        int index=chosen,route=routeId;string raw=server.Text;
        try{
            string addr=Normalize(raw);var token=checks.Token;
            probe.Enabled=false;selected.Text="正在查询登录与大厅状态…";
            var row=(await Task.Run(()=>ReadLive(ClientPath(),new[]{addr},token,route)))[0];
            if(route!=routeId||IsDisposed||stage!=1||chosen!=index||server.Text!=raw)return;
            selected.Text=servers[index][0]+"   /   "+row.Title+"   ·   "+row.Detail;
            if(index==7){
                var b=(Tile)tiles[7];b.Signal=row.State;b.Speed=row.Title;b.Metric=row.Metric;b.Reachable=row.Open;b.Invalidate();
            }else RefreshLive();
        }catch(OperationCanceledException){}
        catch(Exception e){if(!IsDisposed)Warn("无法确认状态。"+e.Message);}
        finally{if(!IsDisposed)probe.Enabled=chosen>=0;}
    }
    async Task<bool> CheckBeforeJoin(string client,string host,CancellationToken ct){
        if(!automatic.Checked||chosen<0||chosen>=7||servers[chosen][2]!=host)return true;
        Report("正在复核服务器","再次检查 "+ServerName(chosen)+" 的登录服务和大厅，不发送密码。",1000);
        Live[] rows;
        try{rows=await Task.Run(()=>ReadLive(client,Presets(),ct,routeId));}
        catch(OperationCanceledException){throw;}
        catch{ct.ThrowIfCancellationRequested();return true;}
        ct.ThrowIfCancellationRequested();
        UpdateCards(rows);
        int better=Best(rows,chosen);
        if(better<0||better==chosen)return true;
        string note=ServerName(chosen)+" 当前为「"+rows[chosen].Title+"」。\r\n\r\n已确认开放  "+ServerName(better)+"   ·   "+rows[better].Metric+
            "\r\n\r\n选择「是」切换并重新填写该服账号。原密码不会转发。\r\n选择「否」仍尝试原服务器，取消则返回选服。";
        var answer=MessageBox.Show(this,note,"服务器状态已变化",MessageBoxButtons.YesNoCancel,MessageBoxIcon.Information,MessageBoxDefaultButton.Button1);
        if(answer==DialogResult.No)return true;
        agree.Checked=false;account.Clear();ClearSecret();preferred=-1;
        Pick(better);
        if(answer==DialogResult.Yes){address=servers[better][2];Stage(2);}
        else Stage(1);
        return false;
    }
}
'''.encode('utf8'))

# live_windows.go
emit('live_windows.go', '8107a1377ced6d9e7bff129cc33969aa8cf83a95ce44ea660b2de5ad2404102d', r'''// SPDX-License-Identifier: LicenseRef-OpenWatch-Snapshot-1.0
//go:build owclient

package main

import (
	"context"
	"errors"
	"fmt"
	"math/bits"
	"net"
	"openwatch/internal/livepath"
	"os"
	"strconv"
	"strings"
	"sync"
	"syscall"
	"time"

	"openwatch/internal/jamhandshake"
	"openwatch/internal/signon"
	"openwatch/internal/version"
)

// Public OpenWatch requests only. No account, invitation or session is sent.
func liveStatus(ctx context.Context, address string) string {
	lobby, info, err := signon.DiscoverServerInfo(ctx, address)
	registered := err == nil
	known := registered
	if lobby == "" {
		discovered, oldErr := signon.DiscoverLobby(ctx, address)
		if oldErr == nil {
			lobby, registered = discovered, true
		} else if !registered {
			if errors.Is(err, syscall.ECONNREFUSED) && errors.Is(oldErr, syscall.ECONNREFUSED) {
				return "refused"
			}
			return "unknown"
		}
	}
	if lobby == "" {
		host, port, e := net.SplitHostPort(address)
		if e != nil || port != strconv.Itoa(signon.DefaultPort) {
			return "signin"
		}
		lobby = net.JoinHostPort(host, strconv.Itoa(signon.DefaultLobbyPort))
	}
	if known && (info.Protocol != signon.CurrentServerProtocol || classifyServerVersion(info.Version, info.Commit, info.Protocol, true, version.Release, "").State != serverVersionOK) {
		return "version"
	}
	result, err := jamhandshake.GetLobbyStatus(ctx, lobby)
	if err != nil {
		return "signin"
	}
	players := -1
	if result.HasPlayers {
		players = result.Players
	}
	return fmt.Sprintf("open %d %d", max(1, result.Latency.Milliseconds()), players)
}

func runLiveList(values []string) {
	d := &net.Dialer{}
	if len(values) > 0 && strings.HasPrefix(values[0], "if=") {
		idx, e := strconv.Atoi(strings.TrimPrefix(values[0], "if="))
		if e != nil || idx <= 0 {
			os.Exit(2)
		}
		nic, e := net.InterfaceByIndex(idx)
		if e != nil || nic.Flags&net.FlagUp == 0 {
			os.Exit(2)
		}
		ips, e := nic.Addrs()
		if e != nil {
			os.Exit(2)
		}
		for _, addr := range ips {
			if n, ok := addr.(*net.IPNet); ok && n.IP.To4() != nil && n.IP.IsGlobalUnicast() {
				d.LocalAddr = &net.TCPAddr{IP: n.IP.To4()}
				break
			}
		}
		if d.LocalAddr == nil {
			os.Exit(2)
		}
		d.Control = func(_, _ string, raw syscall.RawConn) error {
			var failure error
			err := raw.Control(func(fd uintptr) {
				const ipUnicastIf = 31
				failure = syscall.SetsockoptInt(syscall.Handle(fd), syscall.IPPROTO_IP, ipUnicastIf, int(bits.ReverseBytes32(uint32(idx))))
			})
			if err != nil {
				return err
			}
			return failure
		}
		values = values[1:]
	}
	if len(values) == 0 || len(values) > 7 {
		os.Exit(2)
	}
	ctx, cancel := context.WithTimeout(livepath.With(context.Background(), d), 9*time.Second)
	defer cancel()
	rows := make([]string, len(values))
	var wg sync.WaitGroup
	for i, original := range values {
		addr, err := launcherAddress(original)
		if err != nil || strings.Contains(addr, "/") {
			os.Exit(2)
		}
		wg.Add(1)
		go func(i int, a string) {
			defer wg.Done()
			rows[i] = liveStatus(ctx, a)
		}(i, addr)
	}
	wg.Wait()
	for _, row := range rows {
		fmt.Fprintln(os.Stdout, row)
	}
}
'''.encode('utf8'))

# live_windows_test.go
emit('live_windows_test.go', '64c12cb9db20835705ad470d0fdbc2978fa5e0c691ddb0758dd3c80443e33b73', r'''// SPDX-License-Identifier: LicenseRef-OpenWatch-Snapshot-1.0
//go:build owclient

package main

import (
	"context"
	"fmt"
	"net"
	"openwatch/internal/jamhandshake"
	"openwatch/internal/signon"
	"testing"
	"time"
)

func TestLiveStatus(t *testing.T) {
	for _, tc := range []struct {
		ver      string
		count    int
		expected string
	}{
		{"v1.0.8", 0, "open"}, {"v1.0.23", 42, "open"}, {"v1.0.8", -1, "signin"}, {"v2.0.0", -1, "version"},
	} {
		t.Run(fmt.Sprintf("%s-%d", tc.ver, tc.count), func(t *testing.T) {
			lobby, e := net.Listen("tcp4", "127.0.0.1:0")
			if e != nil {
				t.Fatal(e)
			}
			defer lobby.Close()
			port := uint16(lobby.Addr().(*net.TCPAddr).Port)
			if tc.count < 0 {
				lobby.Close()
			} else {
				go func() {
					c, err := lobby.Accept()
					if err != nil {
						return
					}
					defer c.Close()
					c.SetDeadline(time.Now().Add(2 * time.Second))
					jamhandshake.ReplyLobbyStatus(c, func() int { return tc.count })
				}()
			}
			users := &testSignUps{}
			srv, e := signon.NewServer(signon.Config{Records: users, Welcome: func(string, string) signon.Welcome { return signon.Welcome{} }, Channel: func(string, *signon.Channel) {}, LobbyPort: port, ServerVersion: tc.ver, ServerProtocol: signon.CurrentServerProtocol})
			if e != nil {
				t.Fatal(e)
			}
			gate, e := net.Listen("tcp4", "127.0.0.1:0")
			if e != nil {
				t.Fatal(e)
			}
			ctx, cancel := context.WithTimeout(context.Background(), 5*time.Second)
			defer cancel()
			go srv.Serve(ctx, gate)
			row := liveStatus(ctx, gate.Addr().String())
			if tc.expected == "open" {
				var ms, players int
				if n, _ := fmt.Sscanf(row, "open %d %d", &ms, &players); n != 2 || ms <= 0 || players != tc.count {
					t.Fatal(row)
				}
			} else if row != tc.expected {
				t.Fatal(row)
			}
			if users.calls != 0 {
				t.Fatal("status must not create accounts")
			}
		})
	}
}
'''.encode('utf8'))

# livepath.go
emit('livepath.go', '4ca9e8106c84d61cfc9404ebcacb7afd65eb86e166df97614a3cb4e60294669e', r'''// SPDX-License-Identifier: LicenseRef-OpenWatch-Snapshot-1.0
package livepath

import (
	"context"
	"net"
	"time"
)

type key struct{}

func With(ctx context.Context, d *net.Dialer) context.Context {
	return context.WithValue(ctx, key{}, d)
}
func Dialer(ctx context.Context) *net.Dialer {
	if d, ok := ctx.Value(key{}).(*net.Dialer); ok {
		return d
	}
	return &net.Dialer{}
}
func DiscoveryLimit(ctx context.Context) time.Duration {
	if _, ok := ctx.Value(key{}).(*net.Dialer); ok {
		return 2500 * time.Millisecond
	}
	return time.Second
}
'''.encode('utf8'))

# Network.cs
emit('Network.cs', '1f9030ba88f9e0f1b401012812f36519f9a5ed2f1425d31feb57225ecad150ad', r'''// OW1 Community Setup 3.2. See LICENSE.
using System;
using System.Drawing;
using System.Linq;
using System.Reflection;
using System.IO;
using System.Net;
using System.Net.Sockets;
using System.Threading;
using System.Threading.Tasks;
using System.Diagnostics;
using System.Windows.Forms;
using System.Security.Cryptography;
using System.Collections.Generic;

internal partial class Setup {
    const string PeerHash="8d6a2b6e1ec9977773e4395a63d83c2caf70e0e175c1c9fd2b7a2ef3bf0b8ac4";
    const string FirstBlock="377abcaf271c0003268a0873be79ad73060000002800000000000000940046b1";
    string custom="";
    Label lineHint,notice;
    Button refresh;
    TextBox linkBox;
    CancellationTokenSource checks=new CancellationTokenSource();
    string status="正在检测下载源…";
    internal static string Adjacent(string where){
        try{
            if(where.StartsWith(@"\")||new DriveInfo(Path.GetPathRoot(where)).DriveType==DriveType.Network)return "";
            foreach(string item in Directory.EnumerateFiles(where,"*.7z").Take(100)){
                if((File.GetAttributes(item)&FileAttributes.ReparsePoint)!=0||new FileInfo(item).Length!=GameSize)continue;
                using(var f=File.OpenRead(item)){var h=new byte[32];if(f.Read(h,0,32)==32&&Hex(h)==FirstBlock)return item;}
            }
        }catch{}
        return "";
    }
    internal static string Direct(string link){
        Uri uri;
        if(!Uri.TryCreate(link.Trim(),UriKind.Absolute,out uri)||uri.Scheme!="https"||
           uri.UserInfo!=""||uri.Fragment!=""||uri.IsLoopback||uri.Host==""||link.Contains("\\")||link.Any(char.IsControl))
            throw new Exception("请输入可信的 HTTPS 原包直链。网盘分享页请用浏览器下载后导入。");
        return uri.AbsoluteUri;
    }
    internal static long TestSource(string link,CancellationToken ct){
        try{
            var watch=Stopwatch.StartNew();
            byte[] header=Piece(Direct(link),0,32,GameSize,ct,6500);
            if(Hex(header)!=FirstBlock)return -1;
            return watch.ElapsedMilliseconds;
        }catch{return -1;}
    }
    internal static string[] Available(string[] urls,CancellationToken ct){
        var tasks=urls.Select(url=>Task.Run(()=>new KeyValuePair<string,long>(url,TestSource(url,ct)))).ToArray();
        Task.WaitAll(tasks);ct.ThrowIfCancellationRequested();
        return tasks.Select(t=>t.Result).Where(p=>p.Value>=0).OrderBy(p=>p.Value).Select(p=>p.Key).ToArray();
    }
    async void RefreshNetwork(){
        RefreshLive();
        var token=checks.Token;

        try{
            var matches=await Task.Run(()=>Available(Mirrors,token));
            if(IsDisposed)return;
            status=matches.Length==0?"直链暂不可用    ·    启动器内下载会尝试 BT，无需打开网盘":"直链检测  "+matches.Length+" / "+Mirrors.Length+"    ·    启动器内可直接下载，无需打开网盘";
            SpaceHint();
        }catch(OperationCanceledException){}

    }
    void Extra(){
        linkBox.Visible=mode.SelectedIndex==4;
        linkBox.Enabled=linkBox.Visible;
        notice.Visible=!linkBox.Visible;
        notice.Text=mode.SelectedIndex==3?"点对点会向节点公开 IP 和资源标识，不上传游戏文件。请使用独立密码。":"使用独立密码。首次启动需本人确认服务器提示。仅使用可信且有权使用的文件。";
        if(mode.SelectedIndex==0){
            agree.Text="我有权使用原包，同意直链失败后使用 BT"+(only.Checked?"。":"，并同意连接所选社区服。");
            notice.Text="BT 节点可见 IP 和资源标识，不上传游戏文件。不希望使用可选「仅 HTTPS」。";
        }
        if(mode.SelectedIndex==3)agree.Text="我有权使用原包，同意开启点对点下载"+(only.Checked?"。":"并连接所选社区服。");
    }
    void PeerFetch(string final,CancellationToken ct){
        var root=Path.GetDirectoryName(final);
        string dir=Path.Combine(root,"peer-cache"),stage=Path.Combine(dir,"client.bt");
        CheckPath(dir);Directory.CreateDirectory(dir);
        if(File.Exists(stage)&&(File.GetAttributes(stage)&FileAttributes.ReparsePoint)!=0)throw new Exception("不能使用链接文件。");
        long prior=File.Exists(stage)?new FileInfo(stage).Length:0;
        if(prior>GameSize)throw new Exception("点对点缓存大小异常，请更换目录。");
        Space(root,GameSize-prior+30000000000L);
        var bin=UnpackTool(Path.Combine(home,"Peer-"+PeerHash.Substring(0,12)),"Peer.exe",PeerHash);
        var pi=new ProcessStartInfo(bin){WorkingDirectory=dir,UseShellExecute=false,CreateNoWindow=true,RedirectStandardOutput=true,RedirectStandardInput=true};
        Report("正在寻找点对点节点","正在通过 DHT 发现在线节点。若持续无进度，3 分钟后将暂停并保留缓存。");
        using(var hold=File.OpenRead(bin))using(var h=SHA256.Create()){
            if(Hex(h.ComputeHash(hold))!=PeerHash)throw new Exception("下载组件文件摘要不符。");
            ct.ThrowIfCancellationRequested();
            using(var p=Process.Start(pi)){
                try{
                    p.StandardInput.Write("OW1-104319\n");p.StandardInput.Flush();
                    using(ct.Register(delegate{try{p.StandardInput.Close();Task.Run(delegate{try{if(!p.WaitForExit(2500))p.Kill();}catch{}});}catch{}} ,false)){
                        string line;long prev=0;
                        while((line=p.StandardOutput.ReadLine())!=null){
                            ct.ThrowIfCancellationRequested();
                            var a=line.Split(' ');long bytes;
                            if(a.Length!=4||!long.TryParse(a[0],out bytes))continue;
                            var check=a[3]!="0";
                            string text=check?"正在复核本地分块  ·  剩余 "+a[3]+" 块":String.Format("已连接 {0} 个节点    ·    已发现 {1} 个    ·    {2:F1} MiB/s",a[1],a[2],Math.Max(0,bytes-prev)/1048576.0);
                            prev=bytes;
                            Report("点对点下载    "+(bytes*100.0/GameSize).ToString("F1")+"%",String.Format("{0:F2} / 27.71 GB     ·     {1}\r\n\r\n同一目录可续传。无可用节点时，可改用原包导入或 HTTPS 直链。",bytes/1e9,text),(int)(bytes*1000/GameSize));
                        }
                        p.WaitForExit();ct.ThrowIfCancellationRequested();
                        if(p.ExitCode!=0||!File.Exists(stage)||new FileInfo(stage).Length!=GameSize)
                            throw new SourceUnavailable("BT 未完成，缓存已保留。请检查网络、在线节点和可用空间。");
                    }
                }finally{try{if(!p.HasExited)p.Kill();}catch{}}
            }
        }
        ct.ThrowIfCancellationRequested();File.Move(stage,final);
    }
    internal static int DefaultSource(bool installed,string nearby){
        return installed?1:!String.IsNullOrEmpty(nearby)?2:0;
    }
    internal static bool IsCloud(int choice){return choice==5||choice==6;}
    static string[] ConfiguredMirrors(string[] builtIn){
        var urls=new List<string>();
        using(var stream=Assembly.GetExecutingAssembly().GetManifestResourceStream("mirrors.txt")){
            if(stream!=null)using(var reader=new StreamReader(stream)){
                while(!reader.EndOfStream&&urls.Count<4){
                    string url=reader.ReadLine().Trim();
                    if(url.Length!=0)urls.Add(Direct(url));
                }
            }
        }
        return urls.Concat(builtIn).Distinct().ToArray();
    }
    internal class SourceUnavailable:IOException {
        internal SourceUnavailable(string msg):base(msg){}
    }
    // Keep account credentials in the calling wizard. Download attempts receive no credentials.
    internal static string InApp(int mode,CancellationToken ct,Func<string> web,
        Func<string> peer,Func<string,bool> retry){
        if(mode!=0&&mode!=4&&mode!=7)throw new ArgumentOutOfRangeException("mode");
        while(true){
            ct.ThrowIfCancellationRequested();
            try{return web();}
            catch(SourceUnavailable e){
                ct.ThrowIfCancellationRequested();
                if(mode!=0)throw;
                try{return peer();}
                catch(SourceUnavailable p){
                    ct.ThrowIfCancellationRequested();
                    if(!retry(e.Message+"\r\n"+p.Message))throw;
                }
            }
        }
    }
    bool RetryInApp(string reason){
        return (bool)Invoke((Func<bool>)delegate{
            if(cancel==null||cancel.IsCancellationRequested)return false;
            var answer=MessageBox.Show(this,reason+"\r\n\r\n网络恢复后点「重试」，无需重新输入账号。取消后可返回设置，更换来源或导入本地游戏包。",
                "暂时没有可用下载源",MessageBoxButtons.RetryCancel,MessageBoxIcon.Information);
            if(answer==DialogResult.Cancel)cancel.Cancel();
            return answer==DialogResult.Retry;
        });
    }
}


'''.encode('utf8'))

# Art.cs
emit('Art.cs', '32372375ed64c0600934c357a07a715324993541260acf3334bcfd60ae29c2d9', r'''using System;
using System.IO;
using System.Reflection;
using System.Drawing;
using System.Drawing.Drawing2D;
using System.Drawing.Imaging;
using System.Windows.Forms;

internal static class Crest {
    public static void Draw(Graphics g, float x, float y, float size) {
        var saved=g.Save();g.TranslateTransform(x,y);g.ScaleTransform(size/100,size/100);
        g.SmoothingMode=SmoothingMode.AntiAlias;
        using(var orange=new SolidBrush(Color.FromArgb(255,144,27)))
        using(var core=new SolidBrush(Color.FromArgb(15,47,79)))
        using(var light=new SolidBrush(Color.FromArgb(93,231,255))){
            g.FillPolygon(orange,new[]{new Point(0,19),new Point(39,28),new Point(50,19),new Point(61,28),new Point(100,19),new Point(86,46),new Point(58,60),new Point(42,60),new Point(14,46)});
            g.FillPolygon(Brushes.White,new[]{new Point(9,50),new Point(50,65),new Point(91,50),new Point(77,69),new Point(50,85),new Point(23,69)});
            g.FillEllipse(Brushes.White,24,23,52,52);g.FillEllipse(core,30,29,40,40);g.FillEllipse(light,39,38,22,22);
            g.FillEllipse(Brushes.White,43,40,9,8);
        }
        g.Restore(saved);
    }
    public static void Main(){
        int[] sizes={16,24,32,48,64,128,256};
        using(var f=new BinaryWriter(File.Create("Flight.ico"))){
            f.Write((short)0);f.Write((short)1);f.Write((short)sizes.Length);
            int start=6+sizes.Length*16;
            foreach(int n in sizes)using(var b=new Bitmap(n,n))using(var g=Graphics.FromImage(b))using(var ms=new MemoryStream()){
                g.SmoothingMode=SmoothingMode.AntiAlias;
                using(var bg=new SolidBrush(Color.FromArgb(20,52,85)))g.FillEllipse(bg,0,0,n,n);
                Draw(g,n*.05f,n*.04f,n*.9f); b.Save(ms,ImageFormat.Png);
                f.Write((byte)n);f.Write((byte)n);f.Write((short)0);f.Write((short)1);f.Write((short)32);f.Write((int)ms.Length);f.Write(start);
                var pos=f.BaseStream.Position;f.BaseStream.Position=start;f.Write(ms.ToArray());start+=(int)ms.Length;f.BaseStream.Position=pos;
            }
        }
    }
}
class Scene : Control {
    Image picture; public int Step;
    public Scene(){
        DoubleBuffered=true;
        using(var s=Assembly.GetExecutingAssembly().GetManifestResourceStream("Harbor.png"))
        using(var src=Image.FromStream(s))picture=new Bitmap(src);
    }
    protected override void Dispose(bool disposing){if(disposing&&picture!=null)picture.Dispose();base.Dispose(disposing);}
    protected override void OnPaint(PaintEventArgs e){
        var g=e.Graphics;g.SmoothingMode=SmoothingMode.AntiAlias;g.InterpolationMode=InterpolationMode.HighQualityBicubic;
        g.ScaleTransform(Width/370f,Height/660f);g.DrawImage(picture,0,0,370,660);
        using(var grad=new LinearGradientBrush(new Rectangle(0,0,370,225),Color.FromArgb(130,6,35,77),Color.Transparent,90f))g.FillRectangle(grad,0,0,370,225);
        using(var grad=new LinearGradientBrush(new Rectangle(0,460,370,204),Color.Transparent,Color.FromArgb(250,10,32,61),90f))g.FillRectangle(grad,0,460,370,201);
        Crest.Draw(g,26,21,45);
        using(var f=new Font("Segoe UI",13,FontStyle.Bold,GraphicsUnit.Pixel))g.DrawString("C O M M U N I T Y    /    0 1",f,Brushes.White,78,36);
        using(var h=new Font("Arial",71,FontStyle.Bold|FontStyle.Italic,GraphicsUnit.Pixel))
        using(var o=new SolidBrush(Color.FromArgb(255,175,47))){
            g.DrawString("OW",h,Brushes.White,21,56);g.DrawString("1",h,o,141,56);
            for(int i=0;i<3;i++){int p=203+12*i;g.FillPolygon(i==0?o:Brushes.White,new[]{new Point(p,116),new Point(p+8,116),new Point(p+20,84),new Point(p+12,84)});}
        }
        using(var t=new Font("Microsoft YaHei UI",24,FontStyle.Bold,GraphicsUnit.Pixel))g.DrawString("守望先锋  ·  社区服助手",t,Brushes.White,29,136);
        using(var f=new Font("Segoe UI",13,FontStyle.Bold,GraphicsUnit.Pixel))g.DrawString("OPENWATCH    /    1.0.8     +     SETUP    3.2.1",f,Brushes.White,29,579);
        using(var t=new Font("Microsoft YaHei UI",14,FontStyle.Regular,GraphicsUnit.Pixel))g.DrawString("非官方社区项目    ·    仅限非商业使用",t,Brushes.White,28,605);
        for(int i=0;i<3;i++)g.FillRectangle(i<Step?Brushes.Orange:Brushes.SlateGray,31+i*103,555,95,4);
    }
}
class Tile:Button{
    public int Kind;
    public bool Picked;
    public string Name2,Code,Speed=""; public bool Reachable; public string Metric="",Signal="";
    bool hot;
    public Tile(){FlatStyle=FlatStyle.Flat;FlatAppearance.BorderSize=0;Cursor=Cursors.Hand;DoubleBuffered=true;UseMnemonic=false;}
    protected override void OnMouseEnter(EventArgs e){hot=true;Invalidate();base.OnMouseEnter(e);}
    protected override void OnMouseLeave(EventArgs e){hot=false;Invalidate();base.OnMouseLeave(e);}
    protected override void OnPaint(PaintEventArgs e){
        Graphics g=e.Graphics; g.SmoothingMode=SmoothingMode.AntiAlias;g.Clear(Parent.BackColor);
        int w=Width,h=Height;float k=Font.Size/15f;
        var navy=Color.FromArgb(25,53,87);var orange=Color.FromArgb(255,154,27);
        Color fill=Kind==2?(Picked?navy:Color.White):Kind==1?orange:Color.FromArgb(216,230,243);
        if(hot&&!Picked&&Enabled)fill=Kind==1?Color.FromArgb(255,181,68):Color.FromArgb(199,235,255);
        if(!Enabled)fill=Color.FromArgb(213,224,234);
        int d=(int)(k*(Kind==2?6:8));
        var pts=new[]{new Point(d,1),new Point(w-2,1),new Point(w-d-1,h-2),new Point(1,h-2)};
        using(var paint=new SolidBrush(fill))g.FillPolygon(paint,pts);
        using(var pen=new Pen(Focused||hot?Color.FromArgb(37,149,214):Picked?orange:Kind==2?Color.FromArgb(196,216,234):fill,Focused||Picked?2:1))
            g.DrawPolygon(pen,pts);
        var fg=Enabled?(Picked?Color.White:navy):Color.FromArgb(90,111,132);
        if(Kind!=2){
            TextRenderer.DrawText(g,Text,Font,ClientRectangle,fg,TextFormatFlags.VerticalCenter|TextFormatFlags.HorizontalCenter|TextFormatFlags.NoPrefix);return;
        }
        using(var f=new Font("Segoe UI",15*k,FontStyle.Bold,GraphicsUnit.Pixel))
        using(var title=new Font("Microsoft YaHei UI",17*k,FontStyle.Bold,GraphicsUnit.Pixel))
        using(var small=new Font("Segoe UI",13*k,FontStyle.Regular,GraphicsUnit.Pixel))
        using(var badge=new SolidBrush(Picked?orange:Color.FromArgb(224,241,251))){
            int m=(int)(k*38),x=(int)(k*18),y=(h-m)/2;
            g.FillEllipse(badge,x,y,m,m);
            TextRenderer.DrawText(g,Code,f,new Rectangle(x,y,m,m),Picked?navy:Color.FromArgb(8,112,172),TextFormatFlags.HorizontalCenter|TextFormatFlags.VerticalCenter);
            TextRenderer.DrawText(g,Text,title,new Point((int)(k*66),(int)(k*10)),fg);
            TextRenderer.DrawText(g,Name2,small,new Point((int)(k*67),(int)(k*35)),Picked?Color.FromArgb(180,225,255):Color.FromArgb(79,107,137));
            if(!String.IsNullOrEmpty(Speed)){
                bool reject=Signal=="refused",partial=Signal=="signin"||Signal=="version"||Signal=="lobby";
                var ink=Reachable?(Picked?Color.FromArgb(108,244,184):Color.FromArgb(0,125,92)):
                    reject?(Picked?Color.LightSalmon:Color.FromArgb(177,54,47)):
                    partial?(Picked?Color.FromArgb(255,209,101):Color.FromArgb(166,93,0)):
                    Picked?Color.FromArgb(199,218,238):Color.FromArgb(95,116,141);
                using(var speed=new Font("Microsoft YaHei UI",13*k,FontStyle.Bold,GraphicsUnit.Pixel))
                using(var dot=new SolidBrush(ink)){
                    int end=w-(int)(46*k);
                    int len=TextRenderer.MeasureText(g,Speed,speed).Width;
                    int cy1=(int)(21*k);
                    g.FillEllipse(dot,end-len-10*k,cy1-3*k,6*k,6*k);
                    TextRenderer.DrawText(g,Speed,speed,new Rectangle(end-len,0,len,(int)(42*k)),ink,TextFormatFlags.Right|TextFormatFlags.VerticalCenter);
                    string bottom=Metric;
                    if(bottom=="")bottom=Signal=="refused"?"暂不可连":Signal=="signin"?"大厅未确认":Signal=="unknown"?"无有效回复":Signal=="version"?"需核实版本":"";
                    if(bottom!="")using(var sub=new Font("Microsoft YaHei UI",11.5f*k,FontStyle.Regular,GraphicsUnit.Pixel)){
                        if(TextRenderer.MeasureText(g,bottom,sub).Width>108*k)bottom=bottom.Split('·')[0].Trim();
                        TextRenderer.DrawText(g,bottom,sub,new Rectangle(end-(int)(110*k),(int)(32*k),(int)(110*k),(int)(24*k)),Picked?Color.FromArgb(200,227,251):Color.FromArgb(79,107,137),TextFormatFlags.Right|TextFormatFlags.VerticalCenter|TextFormatFlags.SingleLine);
                    }
                }
            }
            int cx=w-(int)(k*26),cy=h/2;
            using(var p=new Pen(Picked?orange:Color.FromArgb(175,195,215),2*k)){
                if(Picked)g.DrawLines(p,new PointF[]{new PointF(cx-7*k,cy),new PointF(cx-2*k,cy+5*k),new PointF(cx+7*k,cy-6*k)});
                else g.DrawEllipse(p,cx-6*k,cy-6*k,12*k,12*k);
            }
        }
    }
}
'''.encode('utf8'))

# Tests.cs
emit('Tests.cs', 'c0ef710c83ef25717e3969873ee104e2670ed1ec64e03470d708c806c6978a66', r'''using System;
using System.IO;
using System.Text;
using System.Reflection;
using System.Threading;
using System.Windows.Forms;
using System.Drawing;
using System.Net;
class Tests{
    static void Check(bool b,string name){if(!b)throw new Exception(name);Console.WriteLine("PASS " + name);}
    static void Snap(Form f,string name){using(var b=new Bitmap(f.Width,f.Height)){f.DrawToBitmap(b,new Rectangle(0,0,f.Width,f.Height));b.Save(name+".png");}}
    [System.Runtime.InteropServices.DllImport("user32.dll")]static extern bool SetProcessDPIAware();
    [STAThread] static void Main(){
        SetProcessDPIAware();
        var ct=CancellationToken.None;
        Check(Setup.DefaultSource(false,"")==0 && Setup.DefaultSource(true,"")==1 &&
            Setup.DefaultSource(false,"client.7z")==2,"fresh, installed and offline default sources");
        Check(Setup.IsCloud(5)&&Setup.IsCloud(6)&&!Setup.IsCloud(0)&&!Setup.IsCloud(7),"only explicit cloud choices");
        int attempts=0,peers=0;
        Func<string> web=()=>{attempts++;throw new Setup.SourceUnavailable("offline");};
        Func<string> bt=()=>{peers++;return "cached";};
        Check(Setup.InApp(0,ct,()=>"web",bt,msg=>false)=="web"&&peers==0,"working HTTPS never starts BT");
        Check(Setup.InApp(0,ct,web,bt,msg=>false)=="cached"&&peers==1,"automatic BT fallback without browser");
        bool failed=false;
        try{Setup.InApp(7,ct,web,bt,msg=>false);}catch(Setup.SourceUnavailable){failed=true;}
        Check(failed&&peers==1,"HTTPS only respects privacy selection");
        attempts=0;
        Check(Setup.InApp(0,ct,()=>{if(attempts==0)return web();return "ok";},web,msg=>true)=="ok"&&attempts==2,"retry after both providers fail");
        failed=false;
        try{Setup.InApp(0,ct,()=>{throw new UnauthorizedAccessException();},bt,msg=>true);}catch(UnauthorizedAccessException){failed=true;}
        Check(failed&&peers==1,"do not hide disk errors");
        using(var stopped=new CancellationTokenSource()){
            bool cancelled=false;
            try{Setup.InApp(0,stopped.Token,()=>{stopped.Cancel();return web();},bt,msg=>true);}
            catch(OperationCanceledException){cancelled=true;}
            Check(cancelled&&peers==1,"no BT on cancellation");
        }
        ThreadPool.SetMinThreads(24,24);ServicePointManager.SecurityProtocol=SecurityProtocolType.Tls12;ServicePointManager.DefaultConnectionLimit=8;
        Application.EnableVisualStyles();Application.SetCompatibleTextRenderingDefault(false);
        using(var f=new Setup()){
            var field=BindingFlags.Instance|BindingFlags.NonPublic;
            f.ShowInTaskbar=false; f.StartPosition=FormStartPosition.Manual;f.Location=new Point(-32000,-32000);f.Show();Application.DoEvents();
            for(int n=0;n<155&&(bool)typeof(Setup).GetField("busyLive",field).GetValue(f);n++){Application.DoEvents();Thread.Sleep(80);}
            Snap(f,"screen1");
            var auto=(CheckBox)typeof(Setup).GetField("automatic",field).GetValue(f);
            var invite=(TextBox)typeof(Setup).GetField("code",field).GetValue(f);
            var update=typeof(Setup).GetMethod("UpdateCards",field);
            Func<int> pick=()=>(int)typeof(Setup).GetField("chosen",field).GetValue(f);
            int nic;
            if(int.TryParse(Environment.GetEnvironmentVariable("TEST_NIC"),out nic)){
                var hosts=(string[])typeof(Setup).GetMethod("Presets",BindingFlags.NonPublic|BindingFlags.Static).Invoke(null,null);
                var real=Setup.ReadLive(Path.GetFullPath("OW1Client.exe"),hosts,ct,nic);
                typeof(Setup).GetField("changingRoute",field).SetValue(f,true);
                var direct=(CheckBox)typeof(Setup).GetField("directCheck",field).GetValue(f);
                typeof(Setup).GetField("routeId",field).SetValue(f,nic);direct.Checked=true;
                typeof(Setup).GetField("routeName",field).SetValue(f,"直连检测");
                update.Invoke(f,new object[]{real});
                Application.DoEvents();Snap(f,"live");
                for(int i=0;i<7;i++)Console.WriteLine(i+" "+real[i].State+" "+real[i].Ms+" "+real[i].Players);
                direct.Checked=false;typeof(Setup).GetField("routeId",field).SetValue(f,0);
                typeof(Setup).GetField("changingRoute",field).SetValue(f,false);
                typeof(Setup).GetField("routeName",field).SetValue(f,"系统网络");
            }
            var live=new Setup.Live[7];
            for(int i=0;i<7;i++)live[i]=Setup.Live.Parse("open 123 0");
            foreach(int i in new[]{0,1,6,2,3,4,5}){
                update.Invoke(f,new object[]{live});
                Check(pick()==i,"Asia-first fallback to "+i);
                if(i==1)Check(invite.Text=="433a102186e16222aff145f6","invite follows server");
                live[i]=Setup.Live.Parse("unknown");
            }
            live[0]=Setup.Live.Parse("signin");live[1]=Setup.Live.Parse("version");live[2]=Setup.Live.Parse("open -10 1");
            Check(Setup.Best(live,-1)==-1,"no unconfirmed or malformed candidate");
            auto.Checked=false;
            live[0]=Setup.Live.Parse("open 111 14");update.Invoke(f,new object[]{live});
            Check(pick()==5,"manual lock");
            auto.Checked=true;Check(pick()==0,"automatic recovery");
            typeof(Setup).GetMethod("ClickServer",field).Invoke(f,new object[]{7});
            update.Invoke(f,new object[]{live});Check(!auto.Checked&&pick()==7,"custom address lock");
            auto.Checked=true;Check(pick()==0,"return from custom");

            typeof(Setup).GetMethod("Pick",field).Invoke(f,new object[]{0});
            Application.DoEvents();Snap(f,"selected");typeof(Setup).GetMethod("Next",field).Invoke(f,null);
            live[0]=Setup.Live.Parse("refused");live[6]=Setup.Live.Parse("open 20 1");
            update.Invoke(f,new object[]{live});
            Check(pick()==0&&invite.Text=="12bff186ee59a59f1a738550","no account redirection after next");
            var modes=(ComboBox)typeof(Setup).GetField("mode",field).GetValue(f);
            modes.SelectedIndex=0;((RadioButton)typeof(Setup).GetField("reg",field).GetValue(f)).Checked=true;
            Application.DoEvents();Snap(f,"screen2");
            modes.SelectedIndex=6;Application.DoEvents();Snap(f,"baidu");
            modes.SelectedIndex=3;Application.DoEvents();Snap(f,"BT");
            modes.SelectedIndex=4;Application.DoEvents();Snap(f,"direct");
            modes.SelectedIndex=0;
            var code=(TextBox)typeof(Setup).GetField("code",field).GetValue(f);
            ((RadioButton)typeof(Setup).GetField("only",field).GetValue(f)).Checked=true;Application.DoEvents();Snap(f,"install");
            typeof(Setup).GetMethod("Stage",field).Invoke(f,new object[]{3});
            typeof(Setup).GetMethod("CloudScreen",field).Invoke(f,new object[]{@"D:\Games\OW1-104319"});
            Application.DoEvents();Snap(f,"cloud");
            Check(code.Text=="12bff186ee59a59f1a738550","Singapore invitation");
            typeof(Setup).GetMethod("Pick",field).Invoke(f,new object[]{7});
            Check(code.Text=="","reset invite on server change");
        }
        foreach(var raw in new[]{"http://example.org/a","file:///D:/a","https://localhost/","https://test@site.com/path"}){bool bad=false;try{Setup.Direct(raw);}catch{bad=true;}Check(bad,"reject "+raw);}
        Check(Setup.Normalize("Example.com")=="example.com:13726","port");
        foreach(var v in new[]{"bad/path:10","10.1.2.3:99999","-host","hello;world","1.2.3.999","a:0","http://a","", "a :2"}){bool bad=false;try{Setup.Normalize(v);}catch{bad=true;}Check(bad,"reject "+v);}
        Check(!Setup.ReadLive(Path.GetFullPath("OW1Client.exe"),new[]{"127.0.0.1:1"},ct)[0].Open,"offline response");string sample=Path.GetFullPath("sample.7z"); if(!File.Exists(sample))File.WriteAllBytes(sample,Convert.FromBase64String("N3q8ryccAARsjthr+QAAAAAAAAAiAAAAAAAAAMPcYXDgAFMAUF0AIJjKhqu6MyxQvDdzE1jiPgVGxTnr2B1sMoXSBbM3MFs3/4FiXoaLGuoLJ9vDNB2hTukHWZj1DgRZsmDVp3CL2lUWjRVJaC693L+1+FjYmIAAAACBMweuD9Moqf1AwJDS/31pTYciOnOIHKlZnASUj6FmPhYf80gqBrK7k5+7H6SOqfuTTdgynoUI2jLfsrqcK4Gf12rluooXbDWHG/KEVkuuN+z9egs7drIceNR6ceAFdiqqwhub0fW2jmgVQZ2gwqaIqiyUK+xc/zwYxs4BxxtdUNdUVa+xhpPKnuOpUXMYdyf5Kuy5gTEiVMIaY0X1pKoXBlgBCYChAAcLAQABIwMBAQVdABAAAAyBGgoBY4sqOgAA"));
        string target=Path.GetFullPath("sample-"+Guid.NewGuid().ToString("N").Substring(0,5));
        var tool=Setup.UnpackTool(target,"7zr.exe","256feca8e274e5da655e2a284fabafd9f554365eb164862089dacd4e8276d282");
        Setup.UnpackTool(target,"OW1Client.exe","d3f9285924e96bb393ca5d1967a6e6108db5c0abb2be6be8c97c097dae200464");
        if(File.Exists("wrapper.7z")){
            string inner=Path.Combine(target,"inner.7z");
            Setup.Unwrap(tool,Path.GetFullPath("wrapper.7z"),inner,new FileInfo(sample).Length,CancellationToken.None,pc=>{});
            Check(Setup.Digest(inner,CancellationToken.None,pc=>{})==Setup.Digest(sample,CancellationToken.None,pc=>{}),"nested archive");
        }
        Check(Setup.Digest(sample,CancellationToken.None,pc=>{}).Length==64,"SHA256");
        var x=Setup.Extract(tool,sample,target+@"\extracted",CancellationToken.None,pc=>{});
        Check(x.EndsWith(@"_retail_\Overwatch.exe"),"extract, find and check build");
        string game=Directory.GetParent(Path.GetDirectoryName(x)).FullName;
        bool blocked=false;try{Setup.CheckPath(Path.Combine(game,"other"));}catch{blocked=true;}
        Check(blocked,"avoid overwriting");
        File.WriteAllText(Path.Combine(game,".build.info"),"Active!DEC:1|Version!STRING:0|Product!STRING:0\r\n1|2.0.0.1|pro");
        Check(!Setup.Compatible(x),"reject newer game");
        ServicePointManager.SecurityProtocol=SecurityProtocolType.Tls12;
        if(Environment.GetEnvironmentVariable("SKIPWEB")=="1")return; string dl=Path.Combine(target,"probe");
        string url="https://www.7-zip.org/a/7zr.exe";
        Setup.ParallelDownload(new[]{url},dl+".pieces",602624,196608,CancellationToken.None,(p,s)=>{});
        Check(Setup.Digest(dl+".pieces",CancellationToken.None,p=>{})==Setup.Digest(tool,CancellationToken.None,p=>{}),"parallel download");
        try{Setup.Transfer(url,dl,602624,CancellationToken.None,(p,s)=>{});Check(File.ReadAllBytes(dl).Length==602624,"web download");
        using(var file=File.OpenWrite(dl))file.SetLength(12345);
        Setup.Transfer(url,dl,602624,CancellationToken.None,(p,s)=>{});
        Check(Setup.Digest(dl,CancellationToken.None,p=>{})==Setup.Digest(tool,CancellationToken.None,p=>{}),"resumed file");}catch(Exception ex){Console.WriteLine(ex.Message);}
    }
}







'''.encode('utf8'))

# peer/main.go
emit('peer/main.go', '01f288ca121d274580434377c9c7f865fd1b08661899a3f922d32e149dcb1d1d', r'''// Standalone download helper. No user-supplied torrents, trackers, paths or commands.
package main

import (
	"bufio"
	"context"
	_ "embed"
	"fmt"
	g "github.com/anacrolix/generics"
	"github.com/anacrolix/torrent"
	"github.com/anacrolix/torrent/metainfo"
	"github.com/anacrolix/torrent/storage"
	"os"
	"path/filepath"
	"time"
)

//go:embed client.info
var info []byte

const length = 27710552582
const digest = "439c904fc7283b4f0e8cde3ad76dbbcb648798b9"

func settings(dir string) *torrent.ClientConfig {
	c := torrent.NewDefaultClientConfig()
	c.DataDir = dir
	c.NoUpload = true
	c.Seed = false
	c.DisableAggressiveUpload = true
	c.NoDefaultPortForwarding = true
	c.AcceptPeerConnections = false
	c.DisableWebtorrent = true
	c.DisableWebseeds = true
	c.DisableTrackers = true
	c.ListenPort = 0
	c.DefaultStorage = storage.NewFileOpts(storage.NewFileClientOpts{ClientBaseDir: dir, DisableMmap: true, KeepFileModes: true, UsePartFiles: g.Some(false), PieceCompletion: storage.NewMapPieceCompletion(), FilePathMaker: func(o storage.FilePathMakerOpts) string {
		if o.File.Length == length {
			return "client.bt"
		}
		return filepath.Join(o.File.BestPath()...)
	}})
	return c
}
func run(ctx context.Context) error {
	mi := &metainfo.MetaInfo{InfoBytes: info}
	if mi.HashInfoBytes().HexString() != digest {
		return fmt.Errorf("metadata mismatch")
	}
	spec, e := torrent.TorrentSpecFromMetaInfoErr(mi)
	if e != nil {
		return e
	}
	dir, e := os.Getwd()
	if e != nil {
		return e
	}
	if filepath.Base(dir) != "peer-cache" {
		return fmt.Errorf("invalid directory")
	}
	c := settings(dir)
	cl, e := torrent.NewClient(c)
	if e != nil {
		return e
	}
	defer cl.Close()
	t, _, e := cl.AddTorrentSpec(spec)
	if e != nil {
		return e
	}
	f := t.Files()[0]
	if f.Length() != length || f.Offset() != 0 {
		return fmt.Errorf("wrong file")
	}
	f.Download()
	ticker := time.NewTicker(time.Second)
	defer ticker.Stop()
	last := int64(-1)
	since := time.Now()
	for {
		select {
		case <-ctx.Done():
			return ctx.Err()
		case <-ticker.C:
			st := t.Stats()
			n := f.BytesCompleted()
			q := st.PiecesQueuedForHash + st.PiecesHashing
			fmt.Println(n, st.ActivePeers, st.TotalPeers, q)
			if n == length {
				ok := true
				for _, p := range f.State() {
					if !p.Complete || p.Marking || p.Hashing {
						ok = false
						break
					}
				}
				if ok {
					return nil
				}
			}
			if n > last || q > 0 {
				since = time.Now()
				last = n
			}
			if time.Since(since) > 180*time.Second {
				return fmt.Errorf("stalled")
			}
		}
	}
}
func main() {
	r := bufio.NewReader(os.Stdin)
	if s, _ := r.ReadString('\n'); s != "OW1-104319\n" {
		os.Exit(2)
	}
	ctx, cancel := context.WithCancel(context.Background())
	go func() { r.ReadByte(); cancel() }()
	if e := run(ctx); e != nil {
		fmt.Fprintln(os.Stderr, e)
		os.Exit(1)
	}
}
'''.encode('utf8'))

# peer/main_test.go
emit('peer/main_test.go', '5798e437f6657c80a2c82d9749a369c5448ebc1e94bbb9ae47a74c25e7638464', r'''package main

import (
	"bytes"
	"github.com/anacrolix/torrent"
	"github.com/anacrolix/torrent/bencode"
	"github.com/anacrolix/torrent/metainfo"
	"os"
	"path/filepath"
	"testing"
	"time"
)

func TestPinnedMetadata(t *testing.T) {
	mi := &metainfo.MetaInfo{InfoBytes: info}
	inf, err := mi.UnmarshalInfo()
	if err != nil || mi.HashInfoBytes().HexString() != digest || inf.Files[0].Length != length || inf.PieceLength != 4194304 {
		t.Fatal("unexpected metadata")
	}
}
func TestLoopbackOnly(t *testing.T) {
	dir, local := t.TempDir(), t.TempDir()
	data := bytes.Repeat([]byte("OW1 TEST BLOCK"), 32768)
	name := "sample.bin"
	folder := filepath.Join(dir, "fixture")
	if err := os.Mkdir(folder, 0700); err != nil {
		t.Fatal(err)
	}
	path := filepath.Join(folder, name)
	if e := os.WriteFile(path, data, 0600); e != nil {
		t.Fatal(e)
	}
	if e := os.WriteFile(filepath.Join(local, name), data[:65536], 0600); e != nil {
		t.Fatal(e)
	}
	var inf metainfo.Info
	inf.PieceLength = 65536
	if e := inf.BuildFromFilePath(folder); e != nil {
		t.Fatal(e)
	}
	b, e := bencode.Marshal(inf)
	if e != nil {
		t.Fatal(e)
	}
	mi := &metainfo.MetaInfo{InfoBytes: b}
	open := func(dir string, seed bool) (*torrent.Client, *torrent.Torrent) {
		cfg := settings(dir)
		cfg.NoDHT = true
		cfg.DisableIPv6 = true
		cfg.DisableUTP = true
		cfg.ListenHost = func(string) string { return "127.0.0.1" }
		if seed {
			cfg.Seed = true
			cfg.NoUpload = false
			cfg.AcceptPeerConnections = true
			cfg.DisableAggressiveUpload = false
			cfg.DefaultStorage = nil
		} else if !cfg.NoUpload || cfg.Seed || cfg.AcceptPeerConnections {
			t.Fatal("unexpected sharing setting")
		}
		c, e := torrent.NewClient(cfg)
		if e != nil {
			t.Fatal(e)
		}
		t.Cleanup(func() { c.Close() })
		v, e := c.AddTorrent(mi)
		if e != nil {
			t.Fatal(e)
		}
		return c, v
	}
	seeder, s := open(dir, true)
	select {
	case <-s.Complete().On():
	case <-time.After(7 * time.Second):
		t.Fatal("seed timeout")
	}
	_, v := open(local, false)
	v.Files()[0].Download()
	v.AddClientPeer(seeder)
	select {
	case <-v.Complete().On():
	case <-time.After(12 * time.Second):
		t.Fatal("transfer timeout", v.Stats())
	}
	got, e := os.ReadFile(filepath.Join(local, name))
	if e != nil || !bytes.Equal(got, data) {
		t.Fatal("data mismatch", e)
	}
	st := v.Stats()
	if st.BytesWrittenData.Int64() != 0 {
		t.Fatal("unexpected upload")
	}
}
'''.encode('utf8'))

# peer/go.mod
emit('peer/go.mod', '5c4e1aa42b4f7c7cdae7b9c67424227bb3e7b66871050a25a016021cc7d5ced3', r'''module community/peer

go 1.27.5

require (
	github.com/RoaringBitmap/roaring/v2 v2.16.0 // indirect
	github.com/alecthomas/atomic v0.1.0-alpha2 // indirect
	github.com/anacrolix/btree v0.1.1 // indirect
	github.com/anacrolix/chansync v0.8.0 // indirect
	github.com/anacrolix/dht/v2 v2.23.1-0.20260525063928-ec3a9bd99456 // indirect
	github.com/anacrolix/envpprof v1.4.0 // indirect
	github.com/anacrolix/generics v0.3.0 // indirect
	github.com/anacrolix/go-libutp v1.5.2-0.20260908013213-836dd42cdde6 // indirect
	github.com/anacrolix/go-utp v0.0.0-20260908033909-9f1664acf866 // indirect
	github.com/anacrolix/log v0.17.1-0.20251118025802-918f1157b7bb // indirect
	github.com/anacrolix/missinggo v1.3.0 // indirect
	github.com/anacrolix/missinggo/perf v1.0.0 // indirect
	github.com/anacrolix/missinggo/v2 v2.13.0 // indirect
	github.com/anacrolix/mmsg v1.0.1 // indirect
	github.com/anacrolix/multiless v0.5.0 // indirect
	github.com/anacrolix/stm v0.5.0 // indirect
	github.com/anacrolix/sync v0.5.5-0.20251119100342-d78dd1f686f1 // indirect
	github.com/anacrolix/torrent v1.66.2 // indirect
	github.com/anacrolix/upnp v0.1.4 // indirect
	github.com/bahlo/generic-list-go v0.2.0 // indirect
	github.com/benbjohnson/immutable v0.4.1-0.20221220213129-8932b999621d // indirect
	github.com/bits-and-blooms/bitset v1.24.2 // indirect
	github.com/bradfitz/iter v0.0.0-20191230175014-e8f45d346db8 // indirect
	github.com/cespare/xxhash/v2 v2.3.0 // indirect
	github.com/coder/websocket v1.8.15 // indirect
	github.com/davecgh/go-spew v1.1.1 // indirect
	github.com/dustin/go-humanize v1.0.0 // indirect
	github.com/edsrzf/mmap-go v1.1.0 // indirect
	github.com/go-llsqlite/adapter v0.0.0-20230927005056-7f5ce7f0c916 // indirect
	github.com/go-llsqlite/crawshaw v0.5.6-0.20250312230104-194977a03421 // indirect
	github.com/go-logr/logr v1.4.4 // indirect
	github.com/go-logr/stdr v1.2.2 // indirect
	github.com/google/btree v1.1.2 // indirect
	github.com/google/uuid v1.6.0 // indirect
	github.com/huandu/xstrings v1.3.2 // indirect
	github.com/klauspost/cpuid/v2 v2.2.3 // indirect
	github.com/mattn/go-isatty v0.0.16 // indirect
	github.com/minio/sha256-simd v1.0.0 // indirect
	github.com/mr-tron/base58 v1.2.0 // indirect
	github.com/mschoch/smat v0.2.0 // indirect
	github.com/multiformats/go-multihash v0.2.3 // indirect
	github.com/multiformats/go-varint v0.0.6 // indirect
	github.com/pion/datachannel v1.5.9 // indirect
	github.com/pion/dtls/v3 v3.1.16 // indirect
	github.com/pion/ice/v4 v4.0.2 // indirect
	github.com/pion/interceptor v0.1.40 // indirect
	github.com/pion/logging v0.2.4 // indirect
	github.com/pion/mdns/v2 v2.0.7 // indirect
	github.com/pion/randutil v0.1.0 // indirect
	github.com/pion/rtcp v1.2.15 // indirect
	github.com/pion/rtp v1.8.18 // indirect
	github.com/pion/sctp v1.8.33 // indirect
	github.com/pion/sdp/v3 v3.0.9 // indirect
	github.com/pion/srtp/v3 v3.0.4 // indirect
	github.com/pion/stun/v3 v3.1.7 // indirect
	github.com/pion/transport/v3 v3.0.7 // indirect
	github.com/pion/transport/v4 v4.1.0 // indirect
	github.com/pion/transport/v5 v5.0.0 // indirect
	github.com/pion/turn/v4 v4.0.0 // indirect
	github.com/pion/webrtc/v4 v4.0.0 // indirect
	github.com/pkg/errors v0.9.1 // indirect
	github.com/protolambda/ctxlock v0.1.0 // indirect
	github.com/remyoudompheng/bigfft v0.0.0-20230129092748-24d4a6f8daec // indirect
	github.com/rs/dnscache v0.0.0-20211102005908-e0241e321417 // indirect
	github.com/spaolacci/murmur3 v1.1.0 // indirect
	github.com/tidwall/btree v1.8.1 // indirect
	github.com/wlynxg/anet v0.0.5 // indirect
	go.etcd.io/bbolt v1.3.6 // indirect
	go.opentelemetry.io/auto/sdk v1.2.1 // indirect
	go.opentelemetry.io/otel v1.45.0 // indirect
	go.opentelemetry.io/otel/metric v1.45.0 // indirect
	go.opentelemetry.io/otel/trace v1.45.0 // indirect
	golang.org/x/crypto v0.57.0 // indirect
	golang.org/x/exp v0.0.0-20251113190631-e25ba8c21ef6 // indirect
	golang.org/x/net v0.60.0 // indirect
	golang.org/x/sync v0.23.0 // indirect
	golang.org/x/sys v0.48.0 // indirect
	golang.org/x/text v0.42.0 // indirect
	golang.org/x/time v0.14.0 // indirect
	lukechampine.com/blake3 v1.1.6 // indirect
	modernc.org/libc v1.22.3 // indirect
	modernc.org/mathutil v1.5.0 // indirect
	modernc.org/memory v1.5.0 // indirect
	modernc.org/sqlite v1.21.1 // indirect
	zombiezen.com/go/sqlite v0.13.1 // indirect
)
'''.encode('utf8'))

# shares.example.txt
emit('shares.example.txt', '0fd6109f9f43c3139940af949c6c0fef39dc4ba6f15c1e603025cf5b2ae4d62f', r'''https://pan.quark.cn/s/REPLACE_ME
QUARK_CODE
https://pan.baidu.com/s/REPLACE_ME
BAIDU_CODE
'''.replace('\n','\r\n').encode('utf8'))

# .gitignore
emit('.gitignore', 'ea2961de3ef83c29342383380468e9ca1837af022694a29034caa5c4a5274307', r'''shares.txt
build-local/
__pycache__/
*.exe
mirrors.txt
'''.encode('utf8'))

# peer/go.sum
emit('peer/go.sum', '2e916eb659d88b701c44847aa5cba0efd332020e84e3e65c219cc4b70252c087', zlib.decompress(base64.b64decode('''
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
''')))

# PEER-NOTICES.txt
emit('PEER-NOTICES.txt', '5bb19d9c316e9233dff9c0f16d820646549e0cb03f97127b7c66e101d54daffc', zlib.decompress(base64.b64decode('''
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
YpYhZhliliFmGWKWIWYZYpYhZhliliFmGWKWIWYZYpYhZhliliFmGWKWIWYZYpah780yRBQus/E4OUVfonioISHQziwbfitEuEENFRg10MH5qdmzcenwyzF+o0ArdCk+ARSIvyQwzpTJhJhMiMmEmExoKzIhC0YP
5+LhHPOxX4JoD+eEZ7IdBjQGNAY0BrRfB9BQPXsZmEnNjIGMgYyBjIHsuwMZXgBSkOrDWfXyOUCmG1Ccjpc5ILti0kYmbWTSRiZtZNJGJm1k0kYmbWTSRiZtZNJGJm1k0kYmbWTSRiZtZNJGJm1k0kYmbWTSRiZt
ZNJGJm1k0kYmbWTSRiZtZNJGJm1k0kYmbWTSRiZtZNJGJm1k0kYmbWTSRiZtZNJGJm1k0kYmbWTSRiZtZNJGJm1k0kYmbWTSRiZtZNJGJm1k0kYmbWTSRiZtZNJGJm1k0kYmbWTSRiZtZNJGJm385Ukbs8X0uQwa
8Oga7ozdSIBei5slKGNX9+F0DoNiGiCmASL0cIfENED/TjRAcpTb0ABlq9lA4tflCejvZ+eXtVrtbe3s7OLV+cnwhzfDYW30+s3rUW13dIOWDbw90TgTBzFxEBMHMXEQEwcxcRATBzFxEBMHMXEQEwcxcRATBzFx
EBMHMXEQEwcxcRATBzFxEBMHMXEQEwcxcRATBzFxEBMHMXEQEwcxcRATBzFxEBMHMXEQEwcxcRATBzFxEBMHMXEQEwcxcRATBzFxEBMHMXEQEwcxcRATBzFxEBMHMXEQEwcxcRATBzFxEBMHMXEQEwcxcRATBzFx
EBMHMXEQEwcxcdD3Jg5aoJMNj4la9fXr6vnO/BrqeaLYkE0UKISYRYNZNJhFg1k0mEWDWTSYRYNZNJhFg1k0mEWDWTSYRYNZNJhFg1k0mEWDWTSYRYNZNJhFg1k0mEWDWTSYRYNZNJhFg1k0mEWDWTSYRYNZNJhF
g1k0mEWDWTSYRYNZNJhFg1k0mEWDWTSYRYNZNJhFg1k0mEWDWTSYRYNZNJhFg1k0mEWDWTSYRYNZNJhFg1k0mEWDWTSYRYNZNJhFg1k0mEWDWTR+YRaN5Xw2Fw+oCLzamUEDnyX6DHrcY8+4YvYMZs9g9gxmz2D2
DGbPYPYMZs9g9gxmz2D2DGbPYPYMZs9g9gxmz2D2DGbPYPYMZs9g9gxmz2D2DGbPYPYMZs9g9gxmz2D2DGbPYPYMZs9g9gxmz2D2DGbPYPYMZs9g9gxmz2D2DGbPYPYMZs9g9gxmz2D2DGbPYPYMZs9g9gxmz2D2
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
Tjgj3mxdQNd7VJ0wb7aooXt+Jv6SZPfiXfgVDc69F/UGlXOfVb2xuf2V9T6o7Luut9+/PRT2PqiwMryX2t6qnu3einvDVtprdW8Y8X7Ke2PHfrH63o+T1ezb+DScRQtp9l9uiU/Og8a0vyyg07vutbg4uZpQNOGm
qrGgG8sWf6PFvGvVfVfzflY57/Pqfut577eg9wsqel9U1+q6tuN4g0BXpWuYOPbGw/EbUXe5NjnXJv/fWJs8qUaLwbAaJ6f9fjJZoOJ7UX298WDJPaIUXniqcKSgWuR4hcUR/HJc6hu+EO9ge/4luZ/RFSCrwqwK
syrMqrCvCifVZA6bNJpEoOqlK0SgEBSI02z4FXHr/AmDfcPjCsPOS4x2JiViUiImJWJSIiYlYlIiJiViUiImJWJSIiYlYlIiJiViUiImJWJSIiYlYlIiJiViUiImJWJSIiYlYlIiJiViUiImJWJSIiYlYlIiJiVi
UiImJWJSIiYlYlIiJiViUiImJWJSIiYlYlKiX5OU6G8r+Pd38TedtpO75v07MxQxQ9EzGYpKAqwT+O0Uf4NXPdSqry6foO7Y3IQK08ZWOE6b47Q5TpvjtDlOm+O0OU6b47Q5TpvjtDlOm+O0OU6b47Q5TpvjtDlO
m+O0OU6b47Q5TpvjtDlOm+O0OU6b47Q5TpvjtDlOm+O0OU6b47Q5TpvjtDlOm+O0OU6b47Q5TpvjtDlOm+O0OU6b47T/5eO0T/b8z6fzPz87e0vb/kMi6jIi6DdWHhHaUXVi9lIg8eWlEZ9dGZG48Usq1uzaDVPn
9nnVEA8qxXKI5dUQPyTJGDbqzc3Vmrow+ykK8ytXhDmoOBUQn1cRBtMaSisg7lYR5qCyriSM2KEizEGl/bm1qSKM2KogzEFll5KIZQVhfKnsUhLRKwiDRWdeUhJRFYShMhO/kZKI+6sIszYBB30O0YtSeKgFzuDh
DB7O4OEMHs7g4QwezuDhDB7O4OEMHs7g4QwezuDhDB7O4OEMHs7g4QwezuDhDB7O4OEMHs7g4QwezuDhDB7O4OEMHs7g4QwezuDhDB7O4OEMHs7g4QwezuDhDB7O4OEMHs7g4QwezuDhDB7O4OEMHs7g4QwezuDh
DB7O4CnLv3lR7g5n7XDWDmftcNYOZ+1w1g5n7XDWDmftcNYOZ+1w1g5n7XDWDmftcNYOZ+1w1g5n7XDWDmftcNYOZ+1w1g5n7XDWDmftcNYOZ+1w1g5n7XDWDmftcNYOZ+1w1g5n7XDWDmftcNYOZ+1w1g5n7XDW
DmftcNYOZ+1w1g5n7XDWzr951o5Jwvl2OkhXc9h5D2fVyx+eStgpPEa5OvLJQq4Onxd8XvB5wecFnxf/28+Lg8ptvQcihVXs+Piat6IjXWEy8PNIhn1iPB+sdrrZQusnMuChc9c8u5qsOpkT4RpkmA2okCEXWwFn
CGxxjNCivqkvPRkVuj4cFOH66XjQLQJBDypPR4I+HQIKUKWjPv1g0HQJB5yKfMC/oEslHIcyitfEXGhvN+C3J3wJtcGugaMAv+SgC0QfeiLId0ex2+ifGJqoRJ0JqdGcXNYDZcFjigsdM8vFMoXR2yBU54ltYk7X
jaoq5EWqvDc116g6bEm5GOkNj8pFhcebblsGmsi4OnXXIJ3Go2VaSCVaJ1/oQ5P8kSgT6ZakexV0F+mlpiUeORGq6JJP0qHMijW+V5nXI7+j3VibQlkPKiWxrM8IYsWJIlWpsHmlpPWVBKlB5ZGs6yapJLZ1TVCr
nRsZ1SqzWkHL0amq28S+HlSUn96JeV1tinldM+KDSi4Idqfo15yuHX2bo6IN/3dyfnZ+WavVLmpvz15f1E6i88t++GZwXotGr7fWwaE5pYA/0SLr5qybs27Oujnr5qybs27Oujnr5qybs27u6+azaIG6+euzHZzg
8IxSwPEx1rJZy2Ytm7Vs1rJZy2Ytm7Vs1rJZy2Yt29eys9VsgGr2+cUOajY+pPRsfI71bNazWc9mPZv1bNazWc9mPZv1bNazWc/O69kZqtmv3uykZmdKy8bHWMtmLZu1bNayWctmLZu1bNayWctmLZu1bF/LJtoL
1JfPd1Cz8SGtZ5+zns16NuvZrGezns16NuvZrGezns16NuvZBT0bNCvUs2uvdtGz4SGlZ+NzrGezns16NuvZrGezns16NuvZrGezns16dmWy/IrV3KfzeBZVB8n0tD8BSLgQD7VqrbqRimTNk6Ry08MFjRtVbDgL
zcCO4Jdjn1oWK8edn52fiRtoXVyp5gnibTkUGIKLp1gLA/GQtEeFk7o0WJRmKCmiK1aLDt4FS1rVBDAalyojoctF+FqlLJYnaZW76onDY3rLMAonRhft5vW3NMIjQ9H526VfLNdBj8sVAWs8kTCMXdWQGmAxcBwZ
1XfN7gOvNlWuxCuqwAjapGzbOoqmf5LCHV4jbRElpkzW3DRV8dRYcMMA0szgparWAZwLCb3Treq6tgxir2iBaDJtqeBjlXo7uepPpsKQ4exGmFaF/1Q9EywmvAhlYQg8m7Qt5HZfKciNcv1YKb1Bnuf5i8/rbHXh
g4pSah0NWKt6wmp6pLVsVHvhHPWKqZTqvKC3tdottyzLGsUXFJ87GEBHsVPntf2i1kt6dGAUV6264WYt0wrr8N8V6pY4EqsiojboqX2BUfved9qfYIxK5Wtr3bLVkM2gvIU3LahcSsXQtCiuG/UbaAzVW38SYVb/
f5oWTfs=
''')))

# peer/client.info
emit('peer/client.info', '3261145367fd50229f84e86509ec204010cc882f0d8b007bf524235fc7d3424b', zlib.decompress(base64.b64decode('''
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
wXA=
''')))
print('3.2.1 sources verified:', out)
