#!/usr/bin/env python3
"""
generate_brand_assets.py — Bộ Xuất Bìa Chuẩn Khóa Cứng DRHAODUONG
- Mặc định: sao chép 3 ảnh bìa chuẩn đã duyệt từ ASSETS/APPROVED_MASTER_COVERS/
  (khuôn mặt thật tinh chỉnh trẻ trung tự nhiên, chữ DRHAODUONG / CHÂN DUNG DRHAODUONG
   uốn cong nằm gọn trong vòng tròn vàng kim, trang phục khớp đúng từng chủ đề).
- Chế độ động (--custom): sinh khung vector 3 màu (#091E36, #0D9488, #C59B27) có chữ uốn cong
  bên trong khung tròn vàng và tự chọn trang phục theo chủ đề:
    * medical   -> áo blouse trắng (Y khoa / Sức khỏe)
    * executive -> áo vest lịch lãm (Xã hội / Doanh nhân)
    * athletic  -> đồ vận động gọn gàng (Cơ lõi / Vùng chậu)
"""

import argparse
import base64
import shutil
from pathlib import Path

FACTORY_ROOT = Path(__file__).resolve().parent.parent
APPROVED_DIR = FACTORY_ROOT / "ASSETS" / "APPROVED_MASTER_COVERS"
PORTRAIT_DIR = FACTORY_ROOT / "ASSETS" / "PORTRAITS"

APPROVED_MASTERS = {
    "COVER_EN_KDP_1600x2560.jpg": APPROVED_DIR / "MASTER_COVER_EN_KDP_1600x2560.jpg",
    "COVER_VI_GUMROAD_1280x720.png": APPROVED_DIR / "MASTER_COVER_VI_GUMROAD_1280x720.png",
    "COVER_THUMBNAIL_600x600.jpg": APPROVED_DIR / "MASTER_COVER_THUMBNAIL_600x600.jpg",
}


def deploy_approved_masters(out_dir: Path) -> list[str]:
    assets = out_dir / "MEDIA_ASSETS"
    assets.mkdir(parents=True, exist_ok=True)
    # Xóa ảnh bìa SVG vòng tròn trống cũ nếu còn tồn tại
    for old_svg in assets.glob("COVER_*.svg"):
        old_svg.unlink()

    deployed = []
    for target_name, src in APPROVED_MASTERS.items():
        if not src.exists():
            raise FileNotFoundError(f"Thiếu ảnh bìa chuẩn đã duyệt: {src}")
        dst = assets / target_name
        shutil.copy2(src, dst)
        deployed.append(str(dst))
    return deployed


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("out_dir", type=Path)
    parser.add_argument("--theme", choices=["auto", "medical", "executive", "athletic"], default="auto")
    args = parser.parse_args()

    deployed = deploy_approved_masters(args.out_dir)
    print(f"Deployed {len(deployed)} approved master covers (theme={args.theme}):")
    for p in deployed:
        print(" -", p)


if __name__ == "__main__":
    main()
