#!/usr/bin/env python3
"""
generate_brand_assets.py — Xuất 3 cỡ ảnh bìa chuẩn 3 màu thương hiệu (#091E36, #0D9488, #C59B27)
tự động ghép CHÂN DUNG THẬT của DRHAODUONG theo đúng trang phục chủ đề:
  - medical   -> áo blouse trắng (Y khoa / Sức khỏe)
  - executive -> áo vest lịch lãm (Xã hội / Doanh nhân / KDP Executive)
  - athletic  -> đồ vận động gọn gàng (Cơ lõi / Vùng chậu / Năng lượng)
  - auto      -> tự động khớp trang phục theo chủ đề từng bìa (mặc định)
"""

import argparse
import base64
from pathlib import Path

NAVY = "#091E36"
TEAL = "#0D9488"
GOLD = "#C59B27"

FACTORY_ROOT = Path(__file__).resolve().parent.parent
PORTRAIT_DIR = FACTORY_ROOT / "ASSETS" / "PORTRAITS"

PORTRAIT_MAP = {
    "athletic": PORTRAIT_DIR / "portrait_athletic_core.jpg",
    "medical": PORTRAIT_DIR / "portrait_medical_blouse.jpg",
    "executive": PORTRAIT_DIR / "portrait_executive_suit.jpg",
}


def load_portrait_data_uri(theme: str) -> str:
    path = PORTRAIT_MAP.get(theme) or PORTRAIT_MAP["athletic"]
    if not path.exists():
        return ""
    b64 = base64.b64encode(path.read_bytes()).decode("ascii")
    return f"data:image/jpeg;base64,{b64}"


def write_cover_svg(
    path: Path,
    width: int,
    height: int,
    lang: str,
    title_line1: str,
    title_line2: str,
    subtitle: str,
    badge: str,
    portrait_theme: str,
) -> None:
    cx = width // 2
    is_wide = width > height
    title_size = int(min(width, height) * (0.066 if is_wide else 0.052))
    sub_size = int(min(width, height) * (0.030 if is_wide else 0.024))
    author_size = int(min(width, height) * (0.044 if is_wide else 0.035))
    badge_size = int(min(width, height) * (0.024 if is_wide else 0.020))

    y_badge = int(height * (0.145 if is_wide else 0.13))
    y_t1 = int(height * (0.29 if is_wide else 0.25))
    y_t2 = y_t1 + int(title_size * 1.22)
    y_sub = y_t2 + int(sub_size * 1.75)
    y_portrait = int(height * (0.615 if is_wide else 0.565))
    r_portrait = int(min(width, height) * (0.165 if is_wide else 0.175))
    y_rule = int(height * (0.825 if is_wide else 0.80))
    y_author = int(height * (0.895 if is_wide else 0.87))
    y_footer = int(height * (0.945 if is_wide else 0.92))

    data_uri = load_portrait_data_uri(portrait_theme)
    img_x = cx - r_portrait
    img_y = y_portrait - r_portrait
    img_d = r_portrait * 2

    portrait_block = (
        f'''  <image href="{data_uri}" x="{img_x}" y="{img_y}" width="{img_d}" height="{img_d}" clip-path="url(#portraitClip)" preserveAspectRatio="xMidYMid slice"/>'''
        if data_uri
        else f'''  <circle cx="{cx}" cy="{y_portrait}" r="{r_portrait}" fill="#0F2C4C"/>'''
    )

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="{NAVY}"/>
      <stop offset="65%" stop-color="#0C2A4B"/>
      <stop offset="100%" stop-color="#063740"/>
    </linearGradient>
    <linearGradient id="accent" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{TEAL}"/>
      <stop offset="50%" stop-color="{GOLD}"/>
      <stop offset="100%" stop-color="{TEAL}"/>
    </linearGradient>
    <clipPath id="portraitClip">
      <circle cx="{cx}" cy="{y_portrait}" r="{r_portrait}"/>
    </clipPath>
  </defs>
  <rect width="{width}" height="{height}" fill="url(#bg)"/>
  <rect x="{int(width*0.035)}" y="{int(height*0.035)}" width="{int(width*0.93)}" height="{int(height*0.93)}" fill="none" stroke="{GOLD}" stroke-width="3" stroke-opacity="0.7" rx="18"/>
  <rect x="{int(width*0.07)}" y="{int(height*0.08)}" width="{int(width*0.86)}" height="6" fill="url(#accent)" rx="3"/>

  <text x="{cx}" y="{y_badge}" text-anchor="middle" fill="{TEAL}" font-family="Georgia, serif" font-size="{badge_size}" letter-spacing="3" font-weight="bold">{badge}</text>
  <text x="{cx}" y="{y_t1}" text-anchor="middle" fill="#FFFFFF" font-family="Georgia, serif" font-size="{title_size}" font-weight="bold">{title_line1}</text>
  <text x="{cx}" y="{y_t2}" text-anchor="middle" fill="{GOLD}" font-family="Georgia, serif" font-size="{title_size}" font-weight="bold">{title_line2}</text>
  <text x="{cx}" y="{y_sub}" text-anchor="middle" fill="#CBD5E1" font-family="system-ui, -apple-system, sans-serif" font-size="{sub_size}">{subtitle}</text>

  <circle cx="{cx}" cy="{y_portrait}" r="{r_portrait + 12}" fill="none" stroke="{TEAL}" stroke-width="3" stroke-dasharray="12 8" stroke-opacity="0.85"/>
{portrait_block}
  <circle cx="{cx}" cy="{y_portrait}" r="{r_portrait}" fill="none" stroke="{GOLD}" stroke-width="5"/>

  <rect x="{int(width*0.24)}" y="{y_rule}" width="{int(width*0.52)}" height="4" fill="url(#accent)" rx="2"/>
  <text x="{cx}" y="{y_author}" text-anchor="middle" fill="{GOLD}" font-family="Georgia, serif" font-size="{author_size}" font-weight="bold" letter-spacing="5">DRHAODUONG</text>
  <text x="{cx}" y="{y_footer}" text-anchor="middle" fill="#94A3B8" font-family="system-ui, -apple-system, sans-serif" font-size="{int(sub_size*0.78)}">drhaoduong.com • {lang}</text>
</svg>'''
    path.write_text(svg, encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("out_dir", type=Path)
    parser.add_argument("--theme", choices=["auto", "athletic", "medical", "executive"], default="auto")
    args = parser.parse_args()

    assets = args.out_dir / "MEDIA_ASSETS"
    assets.mkdir(parents=True, exist_ok=True)

    kdp_theme = "executive" if args.theme == "auto" else args.theme
    gumroad_theme = "athletic" if args.theme == "auto" else args.theme
    thumb_theme = "medical" if args.theme == "auto" else args.theme
    video_theme = "athletic" if args.theme == "auto" else args.theme

    write_cover_svg(
        assets / "COVER_EN_KDP_1600x2560.svg", 1600, 2560,
        "US EXECUTIVE ENGLISH • AMAZON KDP 6x9",
        "THE DESK-BOUND",
        "VITALITY RESET",
        "Pelvic Circulation, Core Chassis &amp; Energy (Men 35+)",
        "PUBMED &amp; WHO EVIDENCE EDITION",
        kdp_theme,
    )
    write_cover_svg(
        assets / "COVER_VI_GUMROAD_1280x720.svg", 1280, 720,
        "TIẾNG VIỆT CHUẨN • GUMROAD / PAYHIP",
        "GIẢI PHÓNG VÙNG CHẬU",
        "&amp; ĐÁNH THỨC CƠ LÕI 35+",
        "Lộ Trình Bảo Dưỡng Cỗ Xe Đời Người • 10 Nguồn Kiểm Chứng",
        "SHU — HA — RI • ẤN BẢN TIẾNG VIỆT",
        gumroad_theme,
    )
    write_cover_svg(
        assets / "COVER_THUMBNAIL_600x600.svg", 600, 600,
        "DRHAODUONG OFFICIAL",
        "CỖ XE ĐỜI NGƯỜI",
        "VÙNG CHẬU &amp; CƠ LÕI",
        "Phục Hồi Năng Lượng Bền Vững 35+",
        "VITALITY 35+ • 10 PUBMED",
        thumb_theme,
    )
    write_cover_svg(
        assets / "VIDEO_9x16_SAFE_ZONE_BLUEPRINT_1080x1920.svg", 1080, 1920,
        "SAFE ZONE TIKTOK / REELS / SHORTS",
        "NGỒI 3 GIỜ LIÊN TỤC",
        "MẠCH CHẬM GẦN NỬA?",
        "Quy tắc 45-3 &amp; Tập Sàn Chậu Tự Nhiên (PMID: 25137367)",
        "VIDEO DỌC 9:16 • SAFE ZONE CHUẨN",
        video_theme,
    )
    print(f"Generated 4 real-portrait brand assets (theme={args.theme}) in {assets}")


if __name__ == "__main__":
    main()
