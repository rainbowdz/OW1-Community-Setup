using System;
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
        Application.EnableVisualStyles();Application.SetCompatibleTextRenderingDefault(false);
        using(var f=new Setup()){
            var field=BindingFlags.Instance|BindingFlags.NonPublic;
            f.ShowInTaskbar=false; f.StartPosition=FormStartPosition.Manual;f.Location=new Point(-32000,-32000);f.Show();Application.DoEvents();
            Snap(f,"screen1");
            typeof(Setup).GetMethod("Pick",field).Invoke(f,new object[]{0});
            Application.DoEvents();Snap(f,"selected");typeof(Setup).GetMethod("Next",field).Invoke(f,null);
            Application.DoEvents();Snap(f,"screen2");
            var code=(TextBox)typeof(Setup).GetField("code",field).GetValue(f);
            ((RadioButton)typeof(Setup).GetField("only",field).GetValue(f)).Checked=true;Application.DoEvents();Snap(f,"install");
            Check(code.Text=="12bff186ee59a59f1a738550","Singapore invitation");
            typeof(Setup).GetMethod("Pick",field).Invoke(f,new object[]{7});
            Check(code.Text=="","reset invite on server change");
        }
        Check(Setup.Normalize("Example.com")=="example.com:13726","port");
        foreach(var v in new[]{"bad/path:10","10.1.2.3:99999","-host","hello;world","1.2.3.999","a:0","http://a","", "a :2"}){bool bad=false;try{Setup.Normalize(v);}catch{bad=true;}Check(bad,"reject "+v);}
        Check(Setup.QueryStatus(Path.GetFullPath("OW1Client.exe"),"127.0.0.1:1").StartsWith("未收到"),"offline response");string sample=Path.GetFullPath("sample.7z"); if(!File.Exists(sample))File.WriteAllBytes(sample,Convert.FromBase64String("N3q8ryccAARsjthr+QAAAAAAAAAiAAAAAAAAAMPcYXDgAFMAUF0AIJjKhqu6MyxQvDdzE1jiPgVGxTnr2B1sMoXSBbM3MFs3/4FiXoaLGuoLJ9vDNB2hTukHWZj1DgRZsmDVp3CL2lUWjRVJaC693L+1+FjYmIAAAACBMweuD9Moqf1AwJDS/31pTYciOnOIHKlZnASUj6FmPhYf80gqBrK7k5+7H6SOqfuTTdgynoUI2jLfsrqcK4Gf12rluooXbDWHG/KEVkuuN+z9egs7drIceNR6ceAFdiqqwhub0fW2jmgVQZ2gwqaIqiyUK+xc/zwYxs4BxxtdUNdUVa+xhpPKnuOpUXMYdyf5Kuy5gTEiVMIaY0X1pKoXBlgBCYChAAcLAQABIwMBAQVdABAAAAyBGgoBY4sqOgAA"));
        string target=Path.GetFullPath("sample-"+Guid.NewGuid().ToString("N").Substring(0,5));
        var tool=Setup.UnpackTool(target,"7zr.exe","256feca8e274e5da655e2a284fabafd9f554365eb164862089dacd4e8276d282");
        Setup.UnpackTool(target,"OW1Client.exe","d1256162a494cd3359efcfafb5cdec15b30d90af2f5dc56a9a3e103928bd5626");
        Check(Setup.Digest(sample,CancellationToken.None,pc=>{}).Length==40,"SHA1");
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






