using System;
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
        using(var f=new Font("Segoe UI",13,FontStyle.Bold,GraphicsUnit.Pixel))g.DrawString("OPENWATCH    /    1.0.8     +     SETUP    2.0",f,Brushes.White,29,579);
        using(var t=new Font("Microsoft YaHei UI",14,FontStyle.Regular,GraphicsUnit.Pixel))g.DrawString("非官方社区项目    ·    仅限非商业使用",t,Brushes.White,28,605);
        for(int i=0;i<3;i++)g.FillRectangle(i<Step?Brushes.Orange:Brushes.SlateGray,31+i*103,555,95,4);
    }
}
class Tile:Button{
    public int Kind;
    public bool Picked;
    public string Name2,Code;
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
            int cx=w-(int)(k*26),cy=h/2;
            using(var p=new Pen(Picked?orange:Color.FromArgb(175,195,215),2*k)){
                if(Picked)g.DrawLines(p,new PointF[]{new PointF(cx-7*k,cy),new PointF(cx-2*k,cy+5*k),new PointF(cx+7*k,cy-6*k)});
                else g.DrawEllipse(p,cx-6*k,cy-6*k,12*k,12*k);
            }
        }
    }
}
