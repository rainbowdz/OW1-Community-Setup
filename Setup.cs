// OW1 Community Setup 2.0 for Windows. OpenWatch Snapshot License 1.0, non-commercial.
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
[assembly: AssemblyVersion("2.0.0.0")]
internal class Setup : Form {
    public const string GameUrl = "https://dn721805.ca.archive.org/0/items/overwatch.-multi.-1.74.0.0.104319-dev-hackers.-7z/Overwatch.MULTi.1.74.0.0.104319-DevHackers.7z";
    const string Fallback = "https://archive.org/download/overwatch.-multi.-1.74.0.0.104319-dev-hackers.-7z/Overwatch.MULTi.1.74.0.0.104319-DevHackers.7z";
    const string GameHash="8deb4d019decd02db5e9a1a1481d72d516127d81";
    const string ToolHash="256feca8e274e5da655e2a284fabafd9f554365eb164862089dacd4e8276d282";
    const string ClientHash="d1256162a494cd3359efcfafb5cdec15b30d90af2f5dc56a9a3e103928bd5626";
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
        first.Visible=i==1;second.Visible=i==2;third.Visible=i==3;
        art.Step=i;art.Invalidate();number.Text="0"+i+"   /   03";
        heading.Text=new[]{"选择服务器","账号与安装","准备游戏"}[i-1];
        caption.Text=i==1?"账号与进度按服独立。想和群友组队，请选同一个服务器。":(i==2?servers[chosen][0]+"   /   "+address:"请保留窗口，下载中断后选择相同目录即可续传。");
        AcceptButton=i==1?next:i==2?go:null;
        if(i==2){RefreshMode();if(only.Checked)mode.Focus();else account.Focus();}
    }
    public Setup(){
        Text="OW1 社区服助手    /    v2.0";BackColor=bg;ForeColor=white;Font=F(14);AutoScaleMode=AutoScaleMode.None;DoubleBuffered=true;
        Icon=Icon.ExtractAssociatedIcon(Application.ExecutablePath);
        ClientSize=new Size(1020,660);MaximizeBox=false;FormBorderStyle=FormBorderStyle.FixedSingle;StartPosition=FormStartPosition.CenterScreen;
        art=Add(this,new Scene(),0,0,370,660,"");
        L(this,404,18,420,23,"OW1    /    服务器     ›     账号与安装     ›     启动",13,true,gold);
        number=L(this,905,18,88,23,"",14,true,soft);number.TextAlign=ContentAlignment.MiddleRight;
        heading=L(this,402,45,590,47,"",33,true);
        caption=L(this,405,93,588,28,"",15,false,soft);
        first=Add(this,new Panel(),405,136,582,466,"");
        second=Add(this,new Panel(),405,136,582,466,"");
        third=Add(this,new Panel(),405,136,582,466,"");
        string[] tags={"SG","RU","DE","EU","NA","NA","OC","+"};
        for(int n=0;n<8;n++){
            int i=n;var v=servers[i];
            var b=Add(first,new Tile{Kind=2,Name2=v[1],Code=tags[i],Font=F(15,true),AccessibleName=v[0]+" "+v[1]},i%2*295,i/2*73,286,66,v[0]);
            b.Click+=delegate{Pick(i);};tiles[i]=b;
        }
        selected=L(first,0,300,582,25,"请先选择服务器，也可以添加群主提供的地址。",14,true,gold);
        server=Box(first,0,332,405);server.ReadOnly=true;
        server.TextChanged+=delegate{if(chosen==7)selected.Text="填写域名或 IPv4 地址，默认使用端口 13726。";};
        probe=B(first,414,327,167,38,"查询大厅状态",Query);probe.Enabled=false;
        L(first,0,369,582,23,"预设来自 2026-12-30 的教程。地址可能变更，查询失败时请向服主核实。",13,false,soft);
        B(first,0,409,141,48,"图文教程",delegate{OpenWeb("https://www.bilibili.com/read/cv54637500");});
        B(first,148,409,142,48,"使用帮助",Sources);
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
        mode.Items.AddRange(new object[]{"下载并解压   /   Archive.org","使用已有的 Overwatch.exe","导入教程中的 7z 压缩包"});
        B(second,450,198,131,36,"选择位置…",Browse);
        path=Box(second,0,241,580);path.Font=F(15);
        info=L(second,0,269,582,25,"",13,false,soft);
        region=Add(second,new CheckBox{Checked=true},0,299,580,26,"使用教程中的黑屏修复参数   --tank_Region=US");
        agree=Add(second,new CheckBox(),0,330,580,28,"");
        L(second,0,362,582,28,"游戏来自第三方存档。请勿复用战网密码，首次进服需本人确认检查范围。",13,false,soft);
        B(second,0,409,125,48,"‹   重新选服",delegate{ClearSecret();agree.Checked=false;Stage(1);});
        B(second,133,409,132,48,"使用帮助",Sources);
        go=B(second,298,409,283,48,"",StartWizard,true);
        autoRoot=DefaultRoot();
        try{var saved=File.ReadAllText(Path.Combine(home,"install-location.txt")).Trim();CheckPath(saved);if(Directory.Exists(saved))autoRoot=saved;}catch{}
        try{if(File.Exists(last))known=File.ReadAllText(last).Trim();}catch{}
        mode.SelectedIndexChanged+=delegate{
            path.Text=mode.SelectedIndex==0?autoRoot:mode.SelectedIndex==1?known:"";agree.Checked=false;RefreshMode();
        };
        path.TextChanged+=delegate{SpaceHint();};
        mode.SelectedIndex=Compatible(known)?1:0;
        if(mode.SelectedIndex==1)login.Checked=true;
        foreach(var btn in new[]{reg,login,only})btn.CheckedChanged+=delegate{if(btn.Checked){ClearSecret();agree.Checked=false;RefreshMode();}};
        progressLabel=L(third,0,45,581,48,"",23,true,gold);
        bar=Add(third,new ProgressBar{Maximum=1000},0,113,578,16,"");
        detail=L(third,0,144,579,129,"",16,false,white);
        L(third,0,273,579,93,"登录前请从系统托盘完全退出战网。若连接失败，可检查地址和邀请码。\r\n仅安装模式不会登录，也不会启动游戏。",14,false,soft);
        back=B(third,0,409,190,48,"返回设置",delegate{Stage(2);});
        stop=B(third,364,409,215,48,"暂停并返回",delegate{if(active){cancel.Cancel();stop.Enabled=false;}else Close();},true);
        var link=L(this,405,613,593,29,"完整源码    "+Repository,13,true,gold);
        link.Cursor=Cursors.Hand;link.Click+=delegate{OpenWeb(Repository);};
        FormClosing+=delegate(object o,FormClosingEventArgs e){if(active){e.Cancel=true;if(stop.Enabled)cancel.Cancel();}};
        Stage(1);
        using(var g=CreateGraphics()){
            var scale=Math.Min(g.DpiX/96f,Math.Min((Screen.FromControl(this).WorkingArea.Height-55)/660f,(Screen.FromControl(this).WorkingArea.Width-35)/1020f));
            if(Math.Abs(scale-1)>0.01) {ScaleFonts(this,scale);Scale(new SizeF(scale,scale));}
        }
    }
    static void ScaleFonts(Control p,float k){foreach(Control c in p.Controls){if(c is Panel){ScaleFonts(c,k);continue;}c.Font=F(c.Font.Size*k,c.Font.Bold);}}
    void SpaceHint(){
        if(info==null||mode.SelectedIndex<0)return;
        info.Text=new[]{"游戏包 27.7 GB，解压后约 28.5 GB，建议预留 65 GB。","请选择 OW1 1.74.0.0.104319 的 _retail_\\Overwatch.exe。","原包将解压到同级 OW1-104319 文件夹，建议预留 33 GB。"}[mode.SelectedIndex];
        if(mode.SelectedIndex==1)return;
        try{var d=new DriveInfo(Path.GetPathRoot(path.Text.Trim().Trim('"')));info.Text+="   "+d.Name.Substring(0,1)+" 盘剩余 "+(d.AvailableFreeSpace/1e9).ToString("F1")+" GB";}catch{}
    }
    void RefreshMode(){
        nameLabel.Visible=account.Visible=passLabel.Visible=password.Visible=!only.Checked;
        codeLabel.Visible=confirmLabel.Visible=confirm.Visible=code.Visible=reg.Checked;
        region.Visible=!only.Checked;
        guide.Visible=only.Checked;guide.Text="只下载和安装，不需要账号。\r\n\r\n安装完成后，重新打开助手选服，再注册或登录即可。";
        accountHint.Text=only.Checked?"助手会记住游戏位置。":reg.Checked?"用户名用 3–12 位字母或数字，以字母开头。邀请码失效时请联系服主。":"请填写所选社区服的账号和密码。已有安装会自动识别。";
        agree.Text=only.Checked?"我有权使用该游戏客户端，并了解文件来自第三方存档。":"我有权使用此客户端，了解这是第三方社区服，并同意连接所选服。";
        SpaceHint();
        go.Text=only.Checked?(mode.SelectedIndex==1?"检查并保存位置":"开始安装"):(mode.SelectedIndex==0?"下载、":mode.SelectedIndex==2?"解压、":"")+(reg.Checked?"注册并启动":"登录并启动");
    }
    void ClearSecret(){password.Clear();password.ClearUndo();confirm.Clear();confirm.ClearUndo();}
    static string ClientPath(){return UnpackTool(Path.Combine(home,"Client-"+ClientHash.Substring(0,12)),"OW1Client.exe",ClientHash);}
    internal static string QueryStatus(string exe,string addr){
        var opt=new ProcessStartInfo(exe,"--local-status "+Normalize(addr)){UseShellExecute=false,CreateNoWindow=true,RedirectStandardOutput=true,WorkingDirectory=Path.GetDirectoryName(exe)};
        using(var p=Process.Start(opt)){
            if(!p.WaitForExit(11000)){try{p.Kill();}catch{}return "状态查询超时";}
            var z=p.StandardOutput.ReadToEnd().Trim().Split(' ');
            if(z.Length!=3)return "未收到大厅响应，可重试或换服。";
            return "大厅在线  ·  "+z[0]+" ms"+(z[1]=="-1"?"":"  ·  "+z[1]+" 人")+(z[2]=="0"?"":"  ·  版本可能不兼容");
        }
    }
    async void Query(){
        try{
            string addr=Normalize(server.Text),raw=server.Text;int i=chosen;
            probe.Enabled=false;selected.Text="正在向所选服务器查询大厅状态…";
            string result=await Task.Run(()=>QueryStatus(ClientPath(),addr));
            if(!IsDisposed&&chosen==i&&server.Text==raw)selected.Text=servers[i][0]+"   /   "+result;
        }catch(Exception e){if(!IsDisposed)Warn(e.Message);}
        finally{if(!IsDisposed)probe.Enabled=true;}
    }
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
        try{var v=Normalize(server.Text);if(v!=address&&chosen==7){code.Clear();account.Clear();}address=v;Stage(2);}catch(Exception e){Warn(e.Message);}
    }
    void Warn(string s){MessageBox.Show(this,s,"OW1 社区服助手",MessageBoxButtons.OK,MessageBoxIcon.Information);}
    void OpenWeb(string link){
        try{Process.Start(new ProcessStartInfo("microsoft-edge:"+link){UseShellExecute=true});}catch{Warn("无法打开 Edge，请访问 "+link);}
    }
    void Sources(){
        var s="OW1 社区服助手 2.0    /    Windows x64\r\n\r\n"+
            "先选同一服。查询失败时可选「仅安装游戏」，等服主确认地址后再登录。注册用独立密码，邀请码可替换。\r\n\r\n"+
            "安装约需 58 GB，建议预留 65 GB。下载中断请选原目录，解压中断需重新解压。战网需从托盘完全退出。\r\n\r\n"+
            "基于 OpenWatch 1.0.8 的非官方修改版。启动器会在游戏进程中加载社区组件。游戏来自 Archive.org，校验仅核对文件一致性。若安全软件拦截，请停止并核实来源。\r\n\r\n"+
            "OpenWatch © 2026 OpenWatch Team · Snapshot License 1.0。\r\n仅限非商业使用。7zr 26.04 © Igor Pavlov，Public domain。\r\n\r\n点击「是」查看源码及完整许可。";
        if(MessageBox.Show(this,s,"使用帮助与许可",MessageBoxButtons.YesNo,MessageBoxIcon.Information)==DialogResult.Yes)OpenWeb(Repository);
    }
    void Browse(){
        if(mode.SelectedIndex==0){using(var d=new FolderBrowserDialog{Description="选择父目录，将新建或续用 OW1-104319 文件夹。"}){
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
        BeginInvoke((Action)delegate{if(!active)return;progressLabel.Text=title;detail.Text=msg;bar.Style=value<0?ProgressBarStyle.Marquee:ProgressBarStyle.Continuous;bar.Value=Math.Max(0,Math.Min(1000,value));});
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
        request.Timeout=22000;request.ReadWriteTimeout=35000;request.UserAgent="OW1LocalSetup/1.0";request.AutomaticDecompression=DecompressionMethods.None;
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
    static readonly string[] Mirrors={
        GameUrl,GameUrl.Replace("dn721805.ca.archive.org/0/","ia600801.us.archive.org/2/"),
        GameUrl.Replace("dn721805.ca.archive.org/0/","ia800801.us.archive.org/2/"),Fallback};
    internal static byte[] Piece(string url,long pos,int len,long total,CancellationToken token){
        var r=(HttpWebRequest)WebRequest.Create(url);r.Timeout=16500;r.ReadWriteTimeout=25000;
        r.UserAgent="OW1CommunitySetup/2.0";r.AddRange(pos,pos+len-1);r.Headers[HttpRequestHeader.AcceptEncoding]="identity";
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
    void Fetch(string file,CancellationToken token){
        var partial=file+".part";
        if(File.Exists(file))return;
        if(File.Exists(partial)&&(File.GetAttributes(partial)&FileAttributes.ReparsePoint)!=0)throw new Exception("不能使用链接文件续传。");
        long has=File.Exists(partial)?new FileInfo(partial).Length:0;
        if(has>GameSize)throw new Exception("临时文件过大，请移走 client.7z.part 后重试。");
        Space(file,GameSize-has+30000000000L);
        var ticker=Stopwatch.StartNew();
        Action<long,double> draw=(pos,speed)=>{
            if(speed>0&&ticker.ElapsedMilliseconds<450&&pos<GameSize)return;
            ticker.Restart();
            string stats=speed>0?String.Format("{0:F1} MiB/s    ·    预计剩余 {1:N0} 分钟",speed,Math.Ceiling((GameSize-pos)/1048576.0/speed/60)):"正在连接下载节点…";
            Report("下载游戏    "+(pos*100.0/GameSize).ToString("F1")+"%",String.Format("{0:F2} / 27.71 GB     ·     {1}\r\n\r\n{2}",pos/1e9,stats,partial),(int)(pos*1000/GameSize));
        };
        try{ParallelDownload(Mirrors,partial,GameSize,4*1024*1024,token,draw);return;}
        catch(UnauthorizedAccessException){throw;}
        catch{token.ThrowIfCancellationRequested();}
        for(int attempt=0;attempt<Mirrors.Length;attempt++){
            token.ThrowIfCancellationRequested();
            Report("正在切换下载线路","已保留下载进度，正在尝试单连接续传。");
            try{Transfer(Mirrors[(attempt+1)%Mirrors.Length],partial,GameSize,token,draw);return;}
            catch(Exception ex){
                token.ThrowIfCancellationRequested();
                if(attempt==Mirrors.Length-1)throw new Exception("连接下载源失败，已保留进度。可稍后重试，或选择导入教程原包。\r\n"+ex.Message);
                token.WaitHandle.WaitOne(1200);
            }
        }
    }
    internal static string Digest(string file,CancellationToken token,Action<int> show){
        using(var s=File.OpenRead(file))using(var hash=SHA1.Create()){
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
        if(choice==0){file=Path.Combine(root,"client.7z");Fetch(file,token);if(!File.Exists(file))file+=".part";}
        if(!File.Exists(file)||new FileInfo(file).Length!=GameSize)throw new Exception("请选择教程中的原始 7z 文件，大小应为 27,710,552,582 字节。");
        if(Digest(file,token,pc=>Report("校验游戏包   "+pc+"%","对照 Archive.org 的文件摘要，校验完成后自动解压。",pc*10))!=GameHash){
            if(choice==0){var bad=file+".invalid-"+DateTime.Now.ToString("yyyyMMddHHmmss"); File.Move(file,bad);}
            throw new Exception("游戏包校验失败，已停止解压。请重新下载教程原包。");
        }
        if(choice==0&&file.EndsWith(".part")){var end=file.Substring(0,file.Length-5);File.Move(file,end);file=end;}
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
            if(!agree.Checked)throw new Exception("请先确认客户端来源及使用权。");
            if(!Regex.IsMatch(file,@"^[A-Za-z]:\\")||file.IndexOf('"')>=0)throw new Exception("请选择本机磁盘上的路径。");
            file=Path.GetFullPath(file).TrimEnd('\\');
            string root=choice==0?file:choice==2?Path.Combine(Path.GetDirectoryName(file),"OW1-104319"):"";
            if(!installOnly){var bytes=Encoding.UTF8.GetBytes(password.Text);
            try{secret=ProtectedData.Protect(bytes,null,DataProtectionScope.CurrentUser);}finally{Array.Clear(bytes,0,bytes.Length);}}
            ClearSecret();active=true;cancel=new CancellationTokenSource();var token=cancel.Token;
            stop.Enabled=true;stop.Text="暂停并返回";back.Visible=false;Stage(3);
            progressLabel.Text="检查安装位置";detail.Text="准备游戏文件…";bar.Value=0;
            Directory.CreateDirectory(home);
            if(choice==0){CheckPath(root);autoRoot=root;File.WriteAllText(Path.Combine(home,"install-location.txt"),root);}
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
            token.ThrowIfCancellationRequested();stop.Enabled=false;
            Report(create?"正在交给启动器注册并登录":"正在交给启动器登录","即将连接 "+host+"。请在 OpenWatch 中查看登录结果和检查提示。",1000);
            await Task.Run(()=>RunClient(client,host,user,secret,invite,create,exe,fix));
            active=false;Close();
        }catch(Exception e){
            if(!active)Warn(e.Message);
            else if(cancel.IsCancellationRequested)Stage(2);
            else{
                progressLabel.Text="准备未完成";detail.Text=e is UnauthorizedAccessException?"当前目录无法写入，请改选自己有权限的文件夹。":e.Message;bar.Style=ProgressBarStyle.Continuous;bar.Value=0;
                back.Visible=true;stop.Text="关闭";stop.Enabled=true;
            }
        }finally{
            if(secret!=null)Array.Clear(secret,0,secret.Length);
            if(cancel!=null){cancel.Dispose();cancel=null;}active=false;
        }
    }
    [System.Runtime.InteropServices.DllImport("user32.dll")]static extern bool SetProcessDPIAware();
    [STAThread]static void Main(){
        SetProcessDPIAware();
        Application.EnableVisualStyles();Application.SetCompatibleTextRenderingDefault(false);
        ServicePointManager.SecurityProtocol=SecurityProtocolType.Tls12;ServicePointManager.DefaultConnectionLimit=8;
        bool fresh;
        using(var gate=new Mutex(true,@"Local\OW1LocalSetup_104319",out fresh)){
            if(!fresh){MessageBox.Show("助手已开启，请查看现有窗口。");return;}
            try{Application.Run(new Setup());}catch(Exception ex){MessageBox.Show(ex.Message,"OW1 社区服助手");}
        }
    }
}
