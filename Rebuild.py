"""Rebuild the Windows frontend and OpenWatch from source on a Windows x64 development PC."""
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
subprocess.run(["go", "test", "-trimpath", "-tags", tags, "./cmd/openwatch", "-run", "Test(LocalWizard|LauncherIntegrityConsentGate|LauncherNoIntegrityWarning|PortableLauncher|LauncherSavesLaunch|LauncherSwitchingServers)", "-count=1", "-timeout", "90s"], check=True, cwd=src)
subprocess.run(["go", "build", "-trimpath", "-tags", tags, "-ldflags", flags, "-o", str(client), "./cmd/openwatch"], check=True, cwd=src)
sha = hashlib.sha256(client.read_bytes()).hexdigest()
setup = (root / "Setup.cs").read_text(encoding="utf-8-sig")
(out / "Setup.cs").write_text(re.sub('ClientHash="[0-9a-f]{64}"', 'ClientHash="'+sha+'"', setup), encoding="utf-8")
csc = Path(os.environ["WINDIR"]) / "Microsoft.NET/Framework64/v4.0.30319/csc.exe"
compile_cs = [str(csc),"/nologo","/codepage:65001","/platform:x64","/optimize+"]
subprocess.run(compile_cs+["/main:Crest","/out:MakeIcon.exe",str(root/"Art.cs")], cwd=out, check=True)
subprocess.run([str(out / "MakeIcon.exe")], cwd=out, check=True)
files = [root / n for n in ["7zr.exe","Harbor.png","LICENSE","NOTICE","CREDITS.md","REUSE.toml"]] + [client]
args = ["/target:winexe","/main:Setup","/r:System.Web.Extensions.dll","/r:System.Security.dll","/win32icon:Flight.ico"]
args += ["/resource:"+str(f)+","+f.name for f in files]
subprocess.run(compile_cs+args+["/out:OW1-Setup-2.0.exe","Setup.cs",str(root/"Art.cs")],cwd=out,check=True)
print(out/"OW1-Setup-2.0.exe")

