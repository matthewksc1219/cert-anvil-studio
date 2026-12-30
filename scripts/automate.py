#!/usr/bin/env python3
"""一鍵流水線：測試（含三語檢查+密鑰掃描）→ 打包 zip → SHA-256 → manifest → 合併報告。"""
import hashlib, json, pathlib, subprocess, sys, zipfile, datetime

ROOT = pathlib.Path(__file__).resolve().parent.parent
VERSION = "1.5.0"
NAME = f"cert-anvil-studio-v{VERSION}"

def main():
    print(f"== {NAME} 自動化流水線 ==")
    r = subprocess.run([sys.executable, str(ROOT / "tests/test_platform.py")])
    if r.returncode != 0:
        print("測試失敗，停止打包。")
        return 1
    dist = ROOT / "dist"; dist.mkdir(exist_ok=True)
    zip_path = dist / f"{NAME}.zip"
    include = ["index.html", "README.md", "CHANGELOG.md", "LICENSE", "manifest.webmanifest",
               "sw.js", "template-pack.schema.json", "assets/icon.svg", "assets/icon-192.png",
               "assets/icon-512.png", "docs/TEMPLATE_PACK_SCHEMA.md", "docs/INTEGRATION.md",
               "docs/PRODUCT_COMPARISON.md", "docs/ACADEMY_FORMAT.md", "docs/EXAM_ROADMAP.md", "docs/TECH_CHANNEL_SYNERGY.md", "docs/LAB_RESOURCES.md",
               "samples/ccna-demo.pack.json", "samples/az802-demo.pack.json",
               "samples/azure-ai-demo.pack.json", "samples/az900-demo.pack.json", "samples/az104-demo.pack.json", "samples/ccna-cybersecurity-demo.pack.json",
               "samples/aws-aif-demo.pack.json", "samples/aws-clf-demo.pack.json",
               "samples/google-genai-demo.pack.json", "samples/google-cdl-demo.pack.json",
               "samples/comptia-security-demo.pack.json", "samples/comptia-network-demo.pack.json",
               "samples/itil4-demo.pack.json", "samples/blank-template.pack.json"]
    with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as z:
        for rel in include:
            z.write(ROOT / rel, f"{NAME}/{rel}")
    sha = hashlib.sha256(zip_path.read_bytes()).hexdigest()
    manifest = {"name": "cert-anvil-studio", "version": VERSION,
                "built_at": datetime.datetime.now(datetime.timezone.utc).isoformat(),
                "package": zip_path.name, "sha256": sha,
                "size_bytes": zip_path.stat().st_size, "files": include,
                "tests": "passed", "i18n_check": "passed", "secret_scan": "clean"}
    (dist / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
    (dist / f"{NAME}.zip.sha256").write_text(f"{sha}  {zip_path.name}\n", encoding="utf-8")
    print(f"\n合併報告：測試通過、三語檢查通過、密鑰掃描乾淨、已打包 {zip_path.name}"
          f"（{manifest['size_bytes']} bytes）\nSHA-256：{sha}\nmanifest：dist/manifest.json")
    return 0

if __name__ == "__main__":
    sys.exit(main())
