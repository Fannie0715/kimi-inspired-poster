#!/usr/bin/env python3
"""Render exact-text Kimi-inspired infographics from a JSON specification.

The renderer builds one deterministic scene graph and exports matching SVG and
PNG files. SVG uses only portable primitives. PNG rendering requires Pillow.
"""

from __future__ import annotations

import argparse
import html
import json
import math
import os
import re
import sys
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional, Sequence, Tuple

try:
    from PIL import Image, ImageColor, ImageDraw, ImageFilter, ImageFont
except ImportError:  # SVG remains available without Pillow.
    Image = None
    ImageColor = None
    ImageDraw = None
    ImageFilter = None
    ImageFont = None


THEMES: Dict[str, Dict[str, Any]] = {
    "orbit-flow": {
        "bg": "#030405",
        "card": "#0A0C0E",
        "card_alt": "#14171B",
        "fg": "#F7F7F4",
        "body": "#B3B7BE",
        "muted": "#7E858F",
        "soft": "#20252B",
        "line": "#454D58",
        "border": "#272D34",
        "accent": "#2654FF",
        "accent2": "#7E7BFF",
        "title_family": "display",
        "radius": 22,
    },
    "pixel-moon": {
        "bg": "#000000",
        "card": "#060708",
        "card_alt": "#121417",
        "fg": "#F8F8F6",
        "body": "#B2B5BA",
        "muted": "#74797F",
        "soft": "#1C1F22",
        "line": "#565B61",
        "border": "#292D31",
        "accent": "#F8F8F6",
        "accent2": "#777BFF",
        "title_family": "display",
        "radius": 0,
    },
    "lab-blueprint": {
        "bg": "#F5F6F5",
        "card": "#FBFCFB",
        "card_alt": "#E9EBF1",
        "fg": "#101216",
        "body": "#555D68",
        "muted": "#858C97",
        "soft": "#E2E5EA",
        "line": "#9FA7B2",
        "border": "#D5D9DE",
        "accent": "#193D73",
        "accent2": "#6468DF",
        "title_family": "display",
        "radius": 24,
    },
    "knowledge-index": {
        "bg": "#F1F2F5",
        "card": "#FAFAFC",
        "card_alt": "#DEE2F1",
        "fg": "#0D0F14",
        "body": "#575E6A",
        "muted": "#888E97",
        "soft": "#E1E4EA",
        "line": "#969DA8",
        "border": "#D3D6DD",
        "accent": "#0D0F14",
        "accent2": "#2454FF",
        "title_family": "display",
        "radius": 24,
    },
    "proof-grid": {
        "bg": "#D8DAE1",
        "card": "#F0F1F4",
        "card_alt": "#C9CDD8",
        "fg": "#111318",
        "body": "#4E5561",
        "muted": "#747B86",
        "soft": "#BFC4CF",
        "line": "#838B98",
        "border": "#B3B8C2",
        "accent": "#2454FF",
        "accent2": "#6A63D8",
        "title_family": "display",
        "radius": 20,
    },
    "signal-panel": {
        "bg": "#08090B",
        "card": "#020304",
        "card_alt": "#101318",
        "fg": "#F8F8F5",
        "body": "#BBC0C8",
        "muted": "#7C8490",
        "soft": "#202632",
        "line": "#3F4856",
        "border": "#242A32",
        "accent": "#2454FF",
        "accent2": "#737BFF",
        "title_family": "display",
        "radius": 20,
    },
    "glyph-editorial": {
        "bg": "#F7F7F7",
        "card": "#FFFFFF",
        "card_alt": "#050507",
        "fg": "#0C0E12",
        "body": "#555C66",
        "muted": "#8B9199",
        "soft": "#E1E3E7",
        "line": "#8E959F",
        "border": "#D7DADE",
        "accent": "#1D4FFF",
        "accent2": "#7F7BFF",
        "title_family": "display",
        "radius": 0,
    },
}

LAYOUTS = {
    "flow",
    "timeline",
    "layers",
    "comparison",
    "cards",
    "framework",
    "quote",
}

NO_LINE_START = set("，。！？；：、）》】〕〉」』”’…·,.!?;:%)]}")

FONT_CANDIDATES: Dict[str, List[Tuple[str, int]]] = {
    "display": [
        ("/System/Library/Fonts/Hiragino Sans GB.ttc", 0),
        ("/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc", 0),
        ("/usr/share/fonts/truetype/noto/NotoSansCJK-Regular.ttc", 0),
        ("C:/Windows/Fonts/msyh.ttc", 0),
    ],
    "sans": [
        ("/System/Library/Fonts/Hiragino Sans GB.ttc", 0),
        ("/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc", 0),
        ("/usr/share/fonts/truetype/noto/NotoSansCJK-Regular.ttc", 0),
        ("C:/Windows/Fonts/msyh.ttc", 0),
        ("C:/Windows/Fonts/simhei.ttf", 0),
        ("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 0),
    ],
    "sans-medium": [
        ("/System/Library/Fonts/Hiragino Sans GB.ttc", 2),
        ("/usr/share/fonts/opentype/noto/NotoSansCJK-Medium.ttc", 0),
        ("/usr/share/fonts/truetype/noto/NotoSansCJK-Medium.ttc", 0),
        ("C:/Windows/Fonts/msyhbd.ttc", 0),
        ("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 0),
    ],
    "serif": [
        ("/System/Library/Fonts/Supplemental/Songti.ttc", 3),
        ("/usr/share/fonts/opentype/noto/NotoSerifCJK-Regular.ttc", 0),
        ("/usr/share/fonts/truetype/noto/NotoSerifCJK-Regular.ttc", 0),
        ("C:/Windows/Fonts/simsun.ttc", 0),
        ("/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf", 0),
    ],
    "mono": [
        ("/System/Library/Fonts/Menlo.ttc", 0),
        ("/System/Library/Fonts/SFNSMono.ttf", 0),
        ("/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf", 0),
        ("C:/Windows/Fonts/consola.ttf", 0),
    ],
}

LATIN_FONT_CANDIDATES: Dict[str, List[Tuple[str, int]]] = {
    "display": [
        ("/System/Library/Fonts/Avenir Next.ttc", 5),
        ("/System/Library/Fonts/HelveticaNeue.ttc", 10),
        ("/System/Library/Fonts/SFNS.ttf", 0),
    ],
    "sans": [
        ("/System/Library/Fonts/Avenir Next.ttc", 7),
        ("/System/Library/Fonts/HelveticaNeue.ttc", 0),
        ("/System/Library/Fonts/SFNS.ttf", 0),
    ],
    "sans-medium": [
        ("/System/Library/Fonts/Avenir Next.ttc", 5),
        ("/System/Library/Fonts/HelveticaNeue.ttc", 10),
        ("/System/Library/Fonts/SFNS.ttf", 0),
    ],
    "serif": FONT_CANDIDATES["serif"],
    "mono": FONT_CANDIDATES["mono"],
}


def clamp(value: float, low: float, high: float) -> float:
    return max(low, min(high, value))


def esc(value: Any) -> str:
    return html.escape(str(value), quote=True)


def body_text(node: Dict[str, Any]) -> str:
    value = node.get("body", "")
    if isinstance(value, list):
        return "\n".join(str(item) for item in value)
    return str(value)


def resolve_font(family: str, text: str = "") -> Optional[Tuple[str, int]]:
    latin_only = bool(text) and all(ord(char) <= 255 for char in text)
    source = LATIN_FONT_CANDIDATES if latin_only else FONT_CANDIDATES
    for candidate, index in source.get(family, source["sans"]):
        if os.path.exists(candidate):
            return candidate, index
    return None


class Scene:
    def __init__(self, width: int, height: int, theme: Dict[str, Any]):
        self.width = width
        self.height = height
        self.theme = theme
        self.elements: List[Dict[str, Any]] = []
        self.errors: List[str] = []
        self._font_cache: Dict[Tuple[str, int, bool], Any] = {}

    def rect(
        self,
        x: float,
        y: float,
        w: float,
        h: float,
        fill: str,
        stroke: Optional[str] = None,
        stroke_width: float = 1,
        radius: float = 0,
    ) -> None:
        self.elements.append(
            {
                "type": "rect",
                "x": x,
                "y": y,
                "w": w,
                "h": h,
                "fill": fill,
                "stroke": stroke,
                "stroke_width": stroke_width,
                "radius": radius,
            }
        )

    def line(
        self,
        x1: float,
        y1: float,
        x2: float,
        y2: float,
        stroke: str,
        width: float = 2,
        dash: Optional[str] = None,
    ) -> None:
        self.elements.append(
            {
                "type": "line",
                "x1": x1,
                "y1": y1,
                "x2": x2,
                "y2": y2,
                "stroke": stroke,
                "width": width,
                "dash": dash,
            }
        )

    def polyline(
        self,
        points: Sequence[Tuple[float, float]],
        stroke: str,
        width: float = 2,
        fill: str = "none",
    ) -> None:
        self.elements.append(
            {
                "type": "polyline",
                "points": list(points),
                "stroke": stroke,
                "width": width,
                "fill": fill,
            }
        )

    def polygon(self, points: Sequence[Tuple[float, float]], fill: str) -> None:
        self.elements.append({"type": "polygon", "points": list(points), "fill": fill})

    def ellipse(
        self,
        x: float,
        y: float,
        w: float,
        h: float,
        fill: str = "none",
        stroke: Optional[str] = None,
        stroke_width: float = 1,
    ) -> None:
        self.elements.append(
            {
                "type": "ellipse",
                "x": x,
                "y": y,
                "w": w,
                "h": h,
                "fill": fill,
                "stroke": stroke,
                "stroke_width": stroke_width,
            }
        )

    def soft_ellipse(
        self,
        x: float,
        y: float,
        w: float,
        h: float,
        fill: str,
        blur: float,
        opacity: float,
    ) -> None:
        self.elements.append(
            {
                "type": "soft_ellipse",
                "x": x,
                "y": y,
                "w": w,
                "h": h,
                "fill": fill,
                "blur": blur,
                "opacity": clamp(opacity, 0, 1),
            }
        )

    def circle(
        self,
        cx: float,
        cy: float,
        r: float,
        fill: str,
        stroke: Optional[str] = None,
        stroke_width: float = 1,
    ) -> None:
        self.ellipse(cx - r, cy - r, r * 2, r * 2, fill, stroke, stroke_width)

    def get_font(self, family: str, size: int, text: str = ""):
        if ImageFont is None:
            return None
        effective_family = family
        if family == "mono" and any(ord(char) > 255 for char in text):
            effective_family = "sans"
        latin_only = bool(text) and all(ord(char) <= 255 for char in text)
        key = (effective_family, int(size), latin_only)
        if key in self._font_cache:
            return self._font_cache[key]
        resolved = resolve_font(effective_family, text)
        try:
            font = (
                ImageFont.truetype(resolved[0], int(size), index=resolved[1])
                if resolved
                else ImageFont.load_default()
            )
        except Exception:
            font = ImageFont.load_default()
        self._font_cache[key] = font
        return font

    def measure(self, text: str, family: str, size: int, tracking: float = 0) -> float:
        if not text:
            return 0
        font = self.get_font(family, size, text)
        if font is None:
            wide = sum(1.0 if ord(char) > 255 else 0.58 for char in text)
            return wide * size + max(0, len(text) - 1) * tracking
        try:
            left, _, right, _ = font.getbbox(text)
            return float(right - left) + max(0, len(text) - 1) * tracking
        except Exception:
            return float(len(text) * size) + max(0, len(text) - 1) * tracking

    def wrap(
        self,
        text: str,
        max_width: float,
        family: str,
        size: int,
        tracking: float = 0,
    ) -> List[str]:
        text = str(text)
        if text == "":
            return []
        wrapped: List[str] = []
        paragraphs = text.split("\n")
        for paragraph in paragraphs:
            if paragraph == "":
                wrapped.append("")
                continue
            paragraph_start = len(wrapped)
            current = ""
            tokens = re.findall(r"[A-Za-z0-9+._/-]+|[ \t]+|.", paragraph)
            for token in tokens:
                trial = current + token
                if current and token in NO_LINE_START:
                    current = trial
                    continue
                if current and self.measure(trial, family, size, tracking) > max_width:
                    wrapped.append(current.rstrip())
                    current = token.lstrip()
                    if self.measure(current, family, size, tracking) > max_width:
                        fragment = ""
                        for char in current:
                            char_trial = fragment + char
                            if (
                                fragment
                                and self.measure(char_trial, family, size, tracking)
                                > max_width
                            ):
                                wrapped.append(fragment)
                                fragment = char
                            else:
                                fragment = char_trial
                        current = fragment
                else:
                    current = trial if current else token.lstrip()
            if current:
                wrapped.append(current.rstrip())
            paragraph_lines = wrapped[paragraph_start:]
            if len(paragraph_lines) >= 2:
                previous = paragraph_lines[-2].rstrip()
                last = paragraph_lines[-1].lstrip()
                if self.measure(last, family, size, tracking) < size * 3:
                    match = re.search(r"([A-Za-z0-9+._/-]+|.)$", previous)
                    if match and len(previous) - len(match.group(1)) >= 3:
                        piece = match.group(1)
                        paragraph_lines[-2] = previous[: -len(piece)].rstrip()
                        paragraph_lines[-1] = piece + last
                        wrapped[paragraph_start:] = paragraph_lines
        return wrapped

    def fit(
        self,
        text: str,
        max_width: float,
        max_height: float,
        preferred: int,
        minimum: int,
        family: str,
        line_height: float = 1.4,
        context: str = "text",
        tracking: float = 0,
    ) -> Tuple[List[str], int, float]:
        for size in range(int(preferred), int(minimum) - 1, -1):
            lines = self.wrap(text, max_width, family, size, tracking)
            leading = size * line_height
            if lines and len(lines) * leading <= max_height:
                return lines, size, leading
            if not lines:
                return [], size, leading
        lines = self.wrap(text, max_width, family, minimum, tracking)
        leading = minimum * line_height
        self.errors.append(
            f"{context} overflows its box at the minimum {minimum}px size; split the content or change the layout."
        )
        return lines, minimum, leading

    def text(
        self,
        x: float,
        y: float,
        lines: Sequence[str],
        size: int,
        fill: str,
        family: str = "sans",
        weight: int = 400,
        line_height: Optional[float] = None,
        align: str = "left",
        max_width: Optional[float] = None,
        tracking: float = 0,
    ) -> None:
        self.elements.append(
            {
                "type": "text",
                "x": x,
                "y": y,
                "lines": list(lines),
                "size": int(size),
                "fill": fill,
                "family": family,
                "weight": int(weight),
                "line_height": line_height or size * 1.4,
                "align": align,
                "max_width": max_width,
                "tracking": tracking,
            }
        )

    def text_box(
        self,
        text: str,
        x: float,
        y: float,
        w: float,
        h: float,
        preferred: int,
        minimum: int,
        fill: str,
        family: str = "sans",
        weight: int = 400,
        line_height: float = 1.4,
        align: str = "left",
        context: str = "text",
        tracking: float = 0,
    ) -> Tuple[List[str], int, float]:
        lines, size, leading = self.fit(
            text,
            w,
            h,
            preferred,
            minimum,
            family,
            line_height,
            context,
            tracking,
        )
        self.text(
            x,
            y,
            lines,
            size,
            fill,
            family,
            weight,
            leading,
            align,
            w,
            tracking,
        )
        return lines, size, leading

    def to_svg(self) -> str:
        out = [
            '<?xml version="1.0" encoding="UTF-8"?>',
            (
                f'<svg xmlns="http://www.w3.org/2000/svg" width="{self.width}" '
                f'height="{self.height}" viewBox="0 0 {self.width} {self.height}">'
            ),
            "<title>Kimi-inspired deterministic infographic</title>",
        ]
        soft_indices = [
            index
            for index, element in enumerate(self.elements)
            if element["type"] == "soft_ellipse"
        ]
        if soft_indices:
            out.append("<defs>")
            for index in soft_indices:
                blur = self.elements[index]["blur"]
                out.append(
                    f'<filter id="soft-blur-{index}" x="-60%" y="-60%" '
                    f'width="220%" height="220%"><feGaussianBlur '
                    f'stdDeviation="{blur:.2f}"/></filter>'
                )
            out.append("</defs>")
        font_css = (
            "Avenir Next, Helvetica Neue, Hiragino Sans GB, PingFang SC, "
            "Noto Sans CJK SC, Microsoft YaHei, sans-serif"
        )
        display_css = (
            "Avenir Next, Helvetica Neue, Hiragino Sans GB, PingFang SC, "
            "Noto Sans CJK SC, Microsoft YaHei, sans-serif"
        )
        serif_css = "Songti SC, Noto Serif CJK SC, SimSun, serif"
        mono_css = (
            "Menlo, SFMono-Regular, JetBrains Mono, PingFang SC, "
            "Noto Sans CJK SC, Microsoft YaHei, monospace"
        )
        families = {
            "display": display_css,
            "sans": font_css,
            "sans-medium": font_css,
            "serif": serif_css,
            "mono": mono_css,
        }
        for element_index, el in enumerate(self.elements):
            kind = el["type"]
            if kind == "rect":
                stroke = (
                    f' stroke="{esc(el["stroke"])}" stroke-width="{el["stroke_width"]}"'
                    if el.get("stroke")
                    else ""
                )
                out.append(
                    f'<rect x="{el["x"]:.2f}" y="{el["y"]:.2f}" width="{el["w"]:.2f}" '
                    f'height="{el["h"]:.2f}" rx="{el["radius"]:.2f}" '
                    f'fill="{esc(el["fill"])}"{stroke}/>'
                )
            elif kind == "line":
                dash = f' stroke-dasharray="{el["dash"]}"' if el.get("dash") else ""
                out.append(
                    f'<line x1="{el["x1"]:.2f}" y1="{el["y1"]:.2f}" '
                    f'x2="{el["x2"]:.2f}" y2="{el["y2"]:.2f}" '
                    f'stroke="{esc(el["stroke"])}" stroke-width="{el["width"]:.2f}"'
                    f'{dash} stroke-linecap="round"/>'
                )
            elif kind in {"polyline", "polygon"}:
                points = " ".join(f"{x:.2f},{y:.2f}" for x, y in el["points"])
                if kind == "polyline":
                    out.append(
                        f'<polyline points="{points}" fill="{esc(el["fill"])}" '
                        f'stroke="{esc(el["stroke"])}" stroke-width="{el["width"]:.2f}" '
                        f'stroke-linejoin="round" stroke-linecap="round"/>'
                    )
                else:
                    out.append(f'<polygon points="{points}" fill="{esc(el["fill"])}"/>')
            elif kind == "ellipse":
                stroke = (
                    f' stroke="{esc(el["stroke"])}" stroke-width="{el["stroke_width"]}"'
                    if el.get("stroke")
                    else ""
                )
                out.append(
                    f'<ellipse cx="{el["x"] + el["w"] / 2:.2f}" '
                    f'cy="{el["y"] + el["h"] / 2:.2f}" rx="{el["w"] / 2:.2f}" '
                    f'ry="{el["h"] / 2:.2f}" fill="{esc(el["fill"])}"{stroke}/>'
                )
            elif kind == "soft_ellipse":
                out.append(
                    f'<ellipse cx="{el["x"] + el["w"] / 2:.2f}" '
                    f'cy="{el["y"] + el["h"] / 2:.2f}" rx="{el["w"] / 2:.2f}" '
                    f'ry="{el["h"] / 2:.2f}" fill="{esc(el["fill"])}" '
                    f'opacity="{el["opacity"]:.3f}" '
                    f'filter="url(#soft-blur-{element_index})"/>'
                )
            elif kind == "text":
                anchor = {"left": "start", "center": "middle", "right": "end"}.get(
                    el["align"], "start"
                )
                base_x = el["x"]
                if el["align"] == "center" and el.get("max_width"):
                    base_x += el["max_width"] / 2
                elif el["align"] == "right" and el.get("max_width"):
                    base_x += el["max_width"]
                family = families.get(el["family"], families["sans"])
                out.append(
                    f'<text x="{base_x:.2f}" y="{el["y"] + el["size"]:.2f}" '
                    f'fill="{esc(el["fill"])}" font-family="{esc(family)}" '
                    f'font-size="{el["size"]}" font-weight="{el["weight"]}" '
                    f'letter-spacing="{el["tracking"]}" text-anchor="{anchor}">'
                )
                for index, line in enumerate(el["lines"]):
                    dy = 0 if index == 0 else el["line_height"]
                    out.append(
                        f'<tspan x="{base_x:.2f}" dy="{dy:.2f}">{esc(line)}</tspan>'
                    )
                out.append("</text>")
        out.append("</svg>")
        return "\n".join(out)

    @staticmethod
    def _draw_dashed(
        draw: Any,
        start: Tuple[float, float],
        end: Tuple[float, float],
        fill: str,
        width: int,
        dash_length: float = 10,
        gap_length: float = 8,
    ) -> None:
        x1, y1 = start
        x2, y2 = end
        distance = math.hypot(x2 - x1, y2 - y1)
        if distance == 0:
            return
        ux, uy = (x2 - x1) / distance, (y2 - y1) / distance
        cursor = 0.0
        while cursor < distance:
            seg_end = min(cursor + dash_length, distance)
            draw.line(
                (
                    x1 + ux * cursor,
                    y1 + uy * cursor,
                    x1 + ux * seg_end,
                    y1 + uy * seg_end,
                ),
                fill=fill,
                width=width,
            )
            cursor += dash_length + gap_length

    def save_png(self, path: Path) -> None:
        if Image is None or ImageDraw is None:
            raise RuntimeError("PNG output requires Pillow. SVG output is still available.")
        image = Image.new("RGBA", (self.width, self.height), self.theme["bg"])
        draw = ImageDraw.Draw(image)
        for el in self.elements:
            kind = el["type"]
            if kind == "rect":
                box = (
                    round(el["x"]),
                    round(el["y"]),
                    round(el["x"] + el["w"]),
                    round(el["y"] + el["h"]),
                )
                radius = max(0, round(el["radius"]))
                draw.rounded_rectangle(
                    box,
                    radius=radius,
                    fill=el["fill"],
                    outline=el.get("stroke"),
                    width=max(1, round(el["stroke_width"])),
                )
            elif kind == "line":
                start = (el["x1"], el["y1"])
                end = (el["x2"], el["y2"])
                width = max(1, round(el["width"]))
                if el.get("dash"):
                    self._draw_dashed(draw, start, end, el["stroke"], width)
                else:
                    draw.line((*start, *end), fill=el["stroke"], width=width)
            elif kind == "polyline":
                draw.line(
                    el["points"],
                    fill=el["stroke"],
                    width=max(1, round(el["width"])),
                    joint="curve",
                )
            elif kind == "polygon":
                draw.polygon(el["points"], fill=el["fill"])
            elif kind == "ellipse":
                box = (
                    round(el["x"]),
                    round(el["y"]),
                    round(el["x"] + el["w"]),
                    round(el["y"] + el["h"]),
                )
                fill = None if el["fill"] == "none" else el["fill"]
                draw.ellipse(
                    box,
                    fill=fill,
                    outline=el.get("stroke"),
                    width=max(1, round(el["stroke_width"])),
                )
            elif kind == "soft_ellipse":
                layer = Image.new("RGBA", (self.width, self.height), (0, 0, 0, 0))
                layer_draw = ImageDraw.Draw(layer)
                rgb = ImageColor.getrgb(el["fill"])
                alpha = round(255 * el["opacity"])
                layer_draw.ellipse(
                    (
                        round(el["x"]),
                        round(el["y"]),
                        round(el["x"] + el["w"]),
                        round(el["y"] + el["h"]),
                    ),
                    fill=(*rgb, alpha),
                )
                layer = layer.filter(ImageFilter.GaussianBlur(el["blur"]))
                image = Image.alpha_composite(image, layer)
                draw = ImageDraw.Draw(image)
            elif kind == "text":
                for index, line in enumerate(el["lines"]):
                    font = self.get_font(el["family"], el["size"], line)
                    y = el["y"] + index * el["line_height"]
                    x = el["x"]
                    if el["align"] != "left" and el.get("max_width"):
                        line_width = self.measure(
                            line,
                            el["family"],
                            el["size"],
                            el["tracking"],
                        )
                        if el["align"] == "center":
                            x += (el["max_width"] - line_width) / 2
                        else:
                            x += el["max_width"] - line_width
                    if abs(el["tracking"]) < 0.01:
                        draw.text((round(x), round(y)), line, font=font, fill=el["fill"])
                    else:
                        cursor_x = x
                        for char in line:
                            draw.text(
                                (round(cursor_x), round(y)),
                                char,
                                font=font,
                                fill=el["fill"],
                            )
                            try:
                                advance = font.getlength(char)
                            except Exception:
                                left, _, right, _ = font.getbbox(char)
                                advance = right - left
                            cursor_x += advance + el["tracking"]
        path.parent.mkdir(parents=True, exist_ok=True)
        image.convert("RGB").save(path, "PNG")


def draw_background(scene: Scene, style: str) -> None:
    t = scene.theme
    w, h = scene.width, scene.height
    scene.rect(0, 0, w, h, t["bg"])

    if style == "orbit-flow":
        scene.soft_ellipse(
            w * 0.54,
            -h * 0.20,
            w * 0.44,
            h * 0.70,
            t["accent2"],
            min(w, h) * 0.10,
            0.08,
        )
        scene.ellipse(w * 0.48, -h * 0.48, w * 0.88, h * 1.65, "none", t["soft"], 3)
        scene.ellipse(w * 0.67, -h * 0.18, w * 0.55, h * 1.05, "none", t["border"], 2)
        scene.ellipse(w * 0.37, h * 0.16, w * 0.74, h * 1.30, "none", t["border"], 2)
        scene.circle(w * 0.78, h * 0.18, 6, t["accent"])
        scene.circle(w * 0.83, h * 0.39, 5, t["accent2"])
    elif style == "pixel-moon":
        cell = max(9, int(min(w, h) / 64))
        cx, cy = w * 0.82, h * 0.19
        radius = min(w, h) * 0.18
        start_x = int(cx - radius)
        end_x = int(cx + radius)
        start_y = int(cy - radius)
        end_y = int(cy + radius)
        for py in range(start_y, end_y, cell):
            for px in range(start_x, end_x, cell):
                dx = px + cell / 2 - cx
                dy = py + cell / 2 - cy
                distance = math.hypot(dx, dy)
                if distance > radius:
                    continue
                gx = (px - start_x) // cell
                gy = (py - start_y) // cell
                threshold = 2 if distance < radius * 0.72 else 4
                selector = (gx * 5 + gy * 3 + gx * gy) % 7
                if selector < threshold:
                    shade = t["line"] if selector else t["fg"]
                    scene.rect(px, py, cell * 0.78, cell * 0.78, shade)
        scene.rect(w * 0.66, h * 0.35, 16, 16, t["fg"])
        for i in range(18):
            px = w * 0.63 - i * 18
            py = h * 0.36 + i * 8
            if i % 3 != 1:
                scene.rect(px, py, 7, 7, t["line"])
    elif style == "lab-blueprint":
        scene.soft_ellipse(
            w * 0.60,
            -h * 0.12,
            w * 0.48,
            h * 0.66,
            t["accent2"],
            min(w, h) * 0.12,
            0.11,
        )
        for x in range(int(w * 0.66), w, max(32, int(w / 40))):
            scene.line(x, 0, x, h, t["soft"], 1)
        for y in range(0, h, max(32, int(h / 24))):
            scene.line(w * 0.66, y, w, y, t["soft"], 1)
        scene.circle(w * 0.83, h * 0.25, min(w, h) * 0.13, "none", t["line"], 2)
        scene.circle(w * 0.83, h * 0.25, min(w, h) * 0.075, "none", t["border"], 1)
    elif style == "knowledge-index":
        scene.soft_ellipse(
            w * 0.55,
            -h * 0.18,
            w * 0.56,
            h * 0.64,
            t["accent2"],
            min(w, h) * 0.13,
            0.12,
        )
        scene.circle(w * 0.84, h * 0.19, min(w, h) * 0.12, t["fg"])
        scene.circle(w * 0.84, h * 0.19, min(w, h) * 0.16, "none", t["line"], 1)
        for i in range(9):
            y = h * 0.12 + i * 13
            scene.line(w * 0.69, y, w * 0.76, y, t["line"], 1)
    elif style == "proof-grid":
        scene.soft_ellipse(
            w * 0.66,
            -h * 0.20,
            w * 0.48,
            h * 0.72,
            t["accent2"],
            min(w, h) * 0.13,
            0.10,
        )
        for i in range(6):
            x = w * 0.61 + i * w * 0.055
            scene.line(x, 0, x, h, t["soft"], 1)
        scene.ellipse(w * 0.72, -h * 0.23, w * 0.48, h * 0.8, "none", t["line"], 2)
    elif style == "signal-panel":
        scene.soft_ellipse(
            w * 0.58,
            -h * 0.10,
            w * 0.42,
            h * 0.60,
            t["accent"],
            min(w, h) * 0.11,
            0.15,
        )
        for i in range(4):
            d = min(w, h) * (0.22 + i * 0.075)
            scene.ellipse(w * 0.72 - d / 2, h * 0.20 - d / 2, d, d, "none", t["soft"], 6)
        scene.line(w * 0.72, 0, w * 0.72, h * 0.32, t["accent"], 3)
    elif style == "glyph-editorial":
        scene.soft_ellipse(
            w * 0.42,
            h * 0.52,
            w * 0.34,
            h * 0.52,
            t["accent2"],
            min(w, h) * 0.12,
            0.06,
        )
        scene.rect(w * 0.62, 0, w * 0.38, h, t["card_alt"])
        scene.rect(w * 0.74, h * 0.12, w * 0.12, h * 0.16, t["accent"])
        scene.ellipse(w * 0.765, h * 0.16, w * 0.025, h * 0.08, t["card_alt"])
        scene.ellipse(w * 0.805, h * 0.16, w * 0.047, h * 0.08, t["card_alt"])


def draw_header(scene: Scene, spec: Dict[str, Any], style: str) -> Tuple[float, float, float, float]:
    w, h = scene.width, scene.height
    t = scene.theme
    scale = clamp(min(w / 1600, h / 900), 0.72, 1.45)
    margin = 72 * scale
    top = 52 * scale
    portrait = h > w * 1.12
    if portrait:
        right_limit = w - margin
    else:
        right_limit = w * (0.56 if style == "glyph-editorial" else 0.72)
    title_width = max(340, right_limit - margin)

    kicker = str(spec.get("kicker", "")).strip()
    if kicker:
        kicker_size = max(11, round(13 * scale))
        kicker_tracking = 1.15 * scale
        lines = scene.wrap(
            kicker.upper(),
            title_width,
            "mono",
            kicker_size,
            kicker_tracking,
        )
        scene.text(
            margin,
            top,
            lines,
            kicker_size,
            t["muted"],
            "mono",
            500,
            max(15, round(18 * scale)),
            "left",
            title_width,
            kicker_tracking,
        )
        top += 36 * scale

    title = str(spec.get("title", "")).strip()
    title_lines, title_size, title_leading = scene.text_box(
        title,
        margin,
        top,
        title_width,
        145 * scale,
        max(40, round(62 * scale)),
        max(31, round(43 * scale)),
        t["fg"],
        t["title_family"],
        500,
        1.04,
        "left",
        "title",
        -1.0 * scale,
    )
    estimated_title_h = max(54 * scale, len(title_lines) * title_leading)
    subtitle_y = top + estimated_title_h + 12 * scale
    subtitle = str(spec.get("subtitle", "")).strip()
    if subtitle:
        scene.text_box(
            subtitle,
            margin,
            subtitle_y,
            title_width,
            74 * scale,
            max(18, round(22 * scale)),
            max(16, round(19 * scale)),
            t["body"],
            "sans",
            400,
            1.42,
            "left",
            "subtitle",
            -0.08 * scale,
        )
    header_bottom = max(h * 0.26, subtitle_y + (72 * scale if subtitle else 18 * scale))
    footer_space = 56 * scale if spec.get("footer") else 28 * scale
    return margin, header_bottom, w - 2 * margin, h - header_bottom - margin - footer_space


def arrowhead(scene: Scene, x: float, y: float, angle: float, color: str, size: float) -> None:
    points = []
    for delta in (math.pi * 0.82, -math.pi * 0.82):
        points.append((x + math.cos(angle + delta) * size, y + math.sin(angle + delta) * size))
    scene.polygon([(x, y), points[0], points[1]], color)


def draw_edge(
    scene: Scene,
    start: Tuple[float, float],
    end: Tuple[float, float],
    edge: Dict[str, Any],
) -> None:
    t = scene.theme
    x1, y1 = start
    x2, y2 = end
    line_color = t["accent"] if edge.get("emphasis") else t["line"]
    dash = None
    if edge.get("kind") == "dashed":
        dash = "12 9"
    elif edge.get("kind") == "dotted":
        dash = "3 8"
    if abs(x2 - x1) > abs(y2 - y1):
        bend = (x1 + x2) / 2
        points = [(x1, y1), (bend, y1), (bend, y2), (x2, y2)]
        angle = 0 if x2 >= x1 else math.pi
    else:
        bend = (y1 + y2) / 2
        points = [(x1, y1), (x1, bend), (x2, bend), (x2, y2)]
        angle = math.pi / 2 if y2 >= y1 else -math.pi / 2
    if dash:
        for a, b in zip(points, points[1:]):
            scene.line(a[0], a[1], b[0], b[1], line_color, 2, dash)
    else:
        scene.polyline(points, line_color, 2)
    arrowhead(scene, x2, y2, angle, line_color, 10)

    label = str(edge.get("label", "")).strip()
    if label:
        lx, ly = (x1 + x2) / 2, (y1 + y2) / 2 - 15
        label_size = max(13, round(min(scene.width / 1600, scene.height / 900) * 16))
        label_w = scene.measure(label, "sans", label_size) + 24
        scene.rect(lx - label_w / 2, ly - 5, label_w, label_size + 13, t["bg"], t["border"], 1, 10)
        scene.text(
            lx - label_w / 2 + 12,
            ly,
            [label],
            label_size,
            t["body"],
            "sans",
            400,
            label_size * 1.2,
            "center",
            label_w - 24,
        )


def draw_node(
    scene: Scene,
    node: Dict[str, Any],
    index: int,
    box: Tuple[float, float, float, float],
    style: str,
) -> Dict[str, Tuple[float, float]]:
    x, y, w, h = box
    t = scene.theme
    scale = clamp(min(scene.width / 1600, scene.height / 900), 0.72, 1.45)
    emphasis = bool(node.get("emphasis"))
    fill = t["card_alt"] if emphasis else t["card"]
    dark_editorial_panel = style == "glyph-editorial" and x > scene.width * 0.6
    if dark_editorial_panel:
        fill = t["card_alt"]
    node_fg = "#F4F5F1" if dark_editorial_panel else t["fg"]
    node_body = "#B8BDC5" if dark_editorial_panel else t["body"]
    node_muted = "#858C96" if dark_editorial_panel else t["muted"]
    node_soft = "#232728" if dark_editorial_panel else t["soft"]
    node_border = "#343A42" if dark_editorial_panel else t["border"]
    border = t["accent"] if emphasis else node_border
    radius = t["radius"] * scale
    scene.rect(x, y, w, h, fill, border, 2 if emphasis else 1, radius)

    if emphasis:
        if style in {"orbit-flow", "pixel-moon", "signal-panel"}:
            scene.circle(x + 22 * scale, y + 22 * scale, 5 * scale, t["accent"])
        else:
            scene.rect(x, y, max(6, 8 * scale), h, t["accent"], radius=radius)

    pad = 28 * scale
    inner_x = x + pad
    inner_w = w - 2 * pad
    cursor_y = y + 22 * scale
    note = str(node.get("note") or f"{index + 1:02d} / NODE").strip()
    note_color = t["accent"] if emphasis else node_muted
    note_size = max(11, round(13 * scale))
    note_tracking = 0.75 * scale
    scene.text(
        inner_x,
        cursor_y,
        [note.upper()],
        note_size,
        note_color,
        "mono",
        500,
        note_size * 1.2,
        "left",
        inner_w,
        note_tracking,
    )
    cursor_y += 28 * scale

    metric = str(node.get("metric", "")).strip()
    if metric:
        metric_h = min(h * 0.28, 70 * scale)
        scene.text_box(
            metric,
            inner_x,
            cursor_y,
            inner_w,
            metric_h,
            max(31, round(46 * scale)),
            max(25, round(33 * scale)),
            node_fg,
            "display",
            500,
            1.0,
            "left",
            f"node {node.get('id')} metric",
            -0.5 * scale,
        )
        cursor_y += metric_h + 8 * scale

    title = str(node.get("title", "")).strip()
    title_h = min(h * 0.25, 70 * scale)
    scene.text_box(
        title,
        inner_x,
        cursor_y,
        inner_w,
        title_h,
        max(21, round(27 * scale)),
        max(18, round(22 * scale)),
        node_fg,
        "sans",
        500,
        1.15,
        "left",
        f"node {node.get('id')} title",
        -0.35 * scale,
    )
    cursor_y += title_h + 6 * scale

    tags = node.get("tags") or []
    tag_space = 38 * scale if tags else 8 * scale
    body = body_text(node)
    available_body_h = y + h - pad - tag_space - cursor_y
    if body:
        scene.text_box(
            body,
            inner_x,
            cursor_y,
            inner_w,
            max(30 * scale, available_body_h),
            max(17, round(20 * scale)),
            max(15, round(18 * scale)),
            node_body,
            "sans",
            400,
            1.54,
            "left",
            f"node {node.get('id')} body",
            -0.04 * scale,
        )

    if tags:
        tx = inner_x
        ty = y + h - pad - 22 * scale
        tag_size = max(11, round(13 * scale))
        for tag in tags[:4]:
            tag = str(tag)
            tw = scene.measure(tag, "sans", tag_size) + 22 * scale
            if tx + tw > x + w - pad:
                scene.errors.append(
                    f"node {node.get('id')} tags overflow; shorten tags or remove one."
                )
                break
            scene.rect(tx, ty, tw, 25 * scale, node_soft, None, 0, 12 * scale)
            scene.text(
                tx + 11 * scale,
                ty + 4 * scale,
                [tag],
                tag_size,
                node_body,
                "sans",
                400,
                tag_size * 1.1,
            )
            tx += tw + 8 * scale

    return {
        "left": (x, y + h / 2),
        "right": (x + w, y + h / 2),
        "top": (x + w / 2, y),
        "bottom": (x + w / 2, y + h),
        "center": (x + w / 2, y + h / 2),
    }


def draw_edges_from_boxes(
    scene: Scene,
    spec: Dict[str, Any],
    boxes: Dict[str, Tuple[float, float, float, float]],
) -> None:
    for edge in spec.get("edges", []):
        source = str(edge.get("from", ""))
        target = str(edge.get("to", ""))
        if source not in boxes or target not in boxes:
            continue
        sx, sy, sw, sh = boxes[source]
        tx, ty, tw, th = boxes[target]
        dx = (tx + tw / 2) - (sx + sw / 2)
        dy = (ty + th / 2) - (sy + sh / 2)
        if abs(dx) >= abs(dy):
            start = (sx + sw, sy + sh / 2) if dx >= 0 else (sx, sy + sh / 2)
            end = (tx, ty + th / 2) if dx >= 0 else (tx + tw, ty + th / 2)
        else:
            start = (sx + sw / 2, sy + sh) if dy >= 0 else (sx + sw / 2, sy)
            end = (tx + tw / 2, ty) if dy >= 0 else (tx + tw / 2, ty + th)
        draw_edge(scene, start, end, edge)


def layout_flow(
    scene: Scene,
    spec: Dict[str, Any],
    area: Tuple[float, float, float, float],
    style: str,
) -> None:
    x, y, w, h = area
    nodes = spec["nodes"]
    count = len(nodes)
    gap = max(24, w * 0.025)
    boxes: Dict[str, Tuple[float, float, float, float]] = {}
    if count <= 4 and w >= h:
        card_w = (w - gap * (count - 1)) / count
        card_h = min(h * 0.78, max(250, h))
        yy = y + (h - card_h) / 2
        for i, node in enumerate(nodes):
            boxes[node["id"]] = (x + i * (card_w + gap), yy, card_w, card_h)
    else:
        cols = min(3, max(2, math.ceil(count / 2)))
        rows = math.ceil(count / cols)
        card_w = (w - gap * (cols - 1)) / cols
        card_h = (h - gap * (rows - 1)) / rows
        for i, node in enumerate(nodes):
            row, col = divmod(i, cols)
            if row % 2 == 1:
                col = cols - 1 - col
            boxes[node["id"]] = (
                x + col * (card_w + gap),
                y + row * (card_h + gap),
                card_w,
                card_h,
            )
    draw_edges_from_boxes(scene, spec, boxes)
    for i, node in enumerate(nodes):
        draw_node(scene, node, i, boxes[node["id"]], style)


def layout_timeline(
    scene: Scene,
    spec: Dict[str, Any],
    area: Tuple[float, float, float, float],
    style: str,
) -> None:
    x, y, w, h = area
    nodes = spec["nodes"]
    count = len(nodes)
    gap = max(22, w * 0.022)
    boxes: Dict[str, Tuple[float, float, float, float]] = {}
    if w >= h:
        axis_y = y + h * 0.48
        scene.line(x, axis_y, x + w, axis_y, scene.theme["line"], 2)
        card_w = (w - gap * (count - 1)) / count
        card_h = h * 0.42
        for i, node in enumerate(nodes):
            xx = x + i * (card_w + gap)
            yy = y if i % 2 == 0 else y + h - card_h
            boxes[node["id"]] = (xx, yy, card_w, card_h)
            scene.circle(xx + card_w / 2, axis_y, 6, scene.theme["accent"])
            scene.line(
                xx + card_w / 2,
                yy + (card_h if i % 2 == 0 else 0),
                xx + card_w / 2,
                axis_y,
                scene.theme["line"],
                2,
            )
    else:
        axis_x = x + w * 0.12
        scene.line(axis_x, y, axis_x, y + h, scene.theme["line"], 2)
        card_h = (h - gap * (count - 1)) / count
        card_w = w * 0.78
        for i, node in enumerate(nodes):
            yy = y + i * (card_h + gap)
            boxes[node["id"]] = (x + w - card_w, yy, card_w, card_h)
            scene.circle(axis_x, yy + card_h / 2, 6, scene.theme["accent"])
            scene.line(axis_x, yy + card_h / 2, x + w - card_w, yy + card_h / 2, scene.theme["line"], 2)
    for i, node in enumerate(nodes):
        draw_node(scene, node, i, boxes[node["id"]], style)


def layout_layers(
    scene: Scene,
    spec: Dict[str, Any],
    area: Tuple[float, float, float, float],
    style: str,
) -> None:
    x, y, w, h = area
    nodes = spec["nodes"]
    count = len(nodes)
    gap = max(16, h * 0.025)
    layer_h = (h - gap * (count - 1)) / count
    boxes: Dict[str, Tuple[float, float, float, float]] = {}
    for i, node in enumerate(nodes):
        inset = min(w * 0.07 * i, w * 0.22)
        boxes[node["id"]] = (x + inset, y + i * (layer_h + gap), w - inset, layer_h)
    draw_edges_from_boxes(scene, spec, boxes)
    for i, node in enumerate(nodes):
        draw_node(scene, node, i, boxes[node["id"]], style)


def layout_comparison(
    scene: Scene,
    spec: Dict[str, Any],
    area: Tuple[float, float, float, float],
    style: str,
) -> None:
    x, y, w, h = area
    nodes = spec["nodes"]
    count = len(nodes)
    gap = max(26, w * 0.035)
    cols = min(3, count)
    rows = math.ceil(count / cols)
    card_w = (w - gap * (cols - 1)) / cols
    card_h = (h - gap * (rows - 1)) / rows
    for i, node in enumerate(nodes):
        row, col = divmod(i, cols)
        box = (x + col * (card_w + gap), y + row * (card_h + gap), card_w, card_h)
        draw_node(scene, node, i, box, style)
    if cols == 2:
        divider_x = x + card_w + gap / 2
        scene.line(divider_x, y, divider_x, y + h, scene.theme["line"], 1, "4 8")


def layout_cards(
    scene: Scene,
    spec: Dict[str, Any],
    area: Tuple[float, float, float, float],
    style: str,
) -> None:
    x, y, w, h = area
    nodes = spec["nodes"]
    count = len(nodes)
    cols = 3 if count >= 5 and w >= h else 2
    if count == 1:
        cols = 1
    gap = max(22, min(w, h) * 0.03)
    rows = math.ceil(count / cols)
    card_w = (w - gap * (cols - 1)) / cols
    card_h = (h - gap * (rows - 1)) / rows
    for i, node in enumerate(nodes):
        row, col = divmod(i, cols)
        box = (x + col * (card_w + gap), y + row * (card_h + gap), card_w, card_h)
        draw_node(scene, node, i, box, style)


def layout_framework(
    scene: Scene,
    spec: Dict[str, Any],
    area: Tuple[float, float, float, float],
    style: str,
) -> None:
    x, y, w, h = area
    nodes = spec["nodes"]
    center = nodes[0]
    others = nodes[1:]
    boxes: Dict[str, Tuple[float, float, float, float]] = {}
    portrait = scene.height > scene.width * 1.05
    center_w = w * 0.34
    center_h = h * (0.34 if portrait else 0.42)
    boxes[center["id"]] = (
        x + (w - center_w) / 2,
        y + (h - center_h) / 2,
        center_w,
        center_h,
    )
    satellite_w = w * 0.26
    satellite_h = min(
        h * (0.23 if portrait else 0.32),
        max(180, h * (0.22 if portrait else 0.28)),
    )
    cx, cy = x + w / 2, y + h / 2
    radius_x = w * 0.37
    radius_y = h * 0.36
    for i, node in enumerate(others):
        angle = -math.pi / 2 + (2 * math.pi * i / max(1, len(others)))
        bx = cx + math.cos(angle) * radius_x - satellite_w / 2
        by = cy + math.sin(angle) * radius_y - satellite_h / 2
        bx = clamp(bx, x, x + w - satellite_w)
        by = clamp(by, y, y + h - satellite_h)
        boxes[node["id"]] = (bx, by, satellite_w, satellite_h)
    draw_edges_from_boxes(scene, spec, boxes)
    for i, node in enumerate(nodes):
        draw_node(scene, node, i, boxes[node["id"]], style)


def layout_quote(
    scene: Scene,
    spec: Dict[str, Any],
    area: Tuple[float, float, float, float],
    style: str,
) -> None:
    x, y, w, h = area
    nodes = spec["nodes"]
    primary = nodes[0]
    t = scene.theme
    quote_w = w * (0.56 if style == "glyph-editorial" else 0.62)
    scene.line(x, y, x, y + h * 0.66, t["accent"], max(4, round(scene.width / 320)))
    quote = body_text(primary) or str(primary.get("title", ""))
    scene.text_box(
        quote,
        x + 34,
        y,
        quote_w - 34,
        h * 0.62,
        max(38, round(min(scene.width / 1600, scene.height / 900) * 66)),
        30,
        t["fg"],
        t["title_family"],
        500,
        1.10,
        "left",
        f"node {primary.get('id')} quote",
        -1.0 * min(scene.width / 1600, scene.height / 900),
    )
    primary_title = str(primary.get("title", "")).strip()
    if primary_title and primary_title != quote:
        scene.text_box(
            primary_title,
            x + 34,
            y + h * 0.67,
            quote_w - 34,
            h * 0.14,
            24,
            18,
            t["body"],
            "sans",
            400,
            1.3,
            "left",
            f"node {primary.get('id')} title",
        )
    rest = nodes[1:]
    if rest:
        rx = x + quote_w + w * 0.06
        rw = x + w - rx
        gap = 18
        card_h = (h - gap * (len(rest) - 1)) / len(rest)
        for i, node in enumerate(rest):
            draw_node(scene, node, i + 1, (rx, y + i * (card_h + gap), rw, card_h), style)


LAYOUT_RENDERERS = {
    "flow": layout_flow,
    "timeline": layout_timeline,
    "layers": layout_layers,
    "comparison": layout_comparison,
    "cards": layout_cards,
    "framework": layout_framework,
    "quote": layout_quote,
}


def draw_footer(scene: Scene, spec: Dict[str, Any]) -> None:
    footer = str(spec.get("footer", "")).strip()
    if not footer:
        return
    t = scene.theme
    scale = clamp(min(scene.width / 1600, scene.height / 900), 0.72, 1.45)
    margin = 72 * scale
    size = max(11, round(13 * scale))
    scene.line(margin, scene.height - 58 * scale, scene.width - margin, scene.height - 58 * scale, t["border"], 1)
    scene.text_box(
        footer,
        margin,
        scene.height - 43 * scale,
        scene.width - 2 * margin,
        30 * scale,
        size,
        max(11, size - 2),
        t["muted"],
        "mono",
        400,
        1.2,
        "left",
        "footer",
        0.55 * scale,
    )


def validate_spec(spec: Dict[str, Any]) -> List[str]:
    errors: List[str] = []
    if not isinstance(spec, dict):
        return ["The JSON root must be an object."]
    title = spec.get("title")
    if not isinstance(title, str) or not title.strip():
        errors.append("title is required and must be a non-empty string.")
    style = spec.get("style")
    if style not in THEMES:
        errors.append(f"style must be one of: {', '.join(sorted(THEMES))}.")
    layout = spec.get("layout")
    if layout not in LAYOUTS:
        errors.append(f"layout must be one of: {', '.join(sorted(LAYOUTS))}.")
    nodes = spec.get("nodes")
    if not isinstance(nodes, list) or not nodes:
        errors.append("nodes must be a non-empty array.")
        return errors
    if len(nodes) > 8:
        errors.append("A single image supports at most 8 nodes; split the content.")
    ids: List[str] = []
    for index, node in enumerate(nodes):
        if not isinstance(node, dict):
            errors.append(f"node {index} must be an object.")
            continue
        node_id = node.get("id")
        if not isinstance(node_id, str) or not node_id.strip():
            errors.append(f"node {index} needs a non-empty string id.")
        else:
            ids.append(node_id)
        if not isinstance(node.get("title"), str) or not node.get("title", "").strip():
            errors.append(f"node {node_id or index} needs a non-empty title.")
        if isinstance(node.get("body"), list) and not all(
            isinstance(item, (str, int, float)) for item in node["body"]
        ):
            errors.append(f"node {node_id or index} body list contains an unsupported value.")
    if len(set(ids)) != len(ids):
        errors.append("node ids must be unique.")
    for index, edge in enumerate(spec.get("edges", [])):
        if not isinstance(edge, dict):
            errors.append(f"edge {index} must be an object.")
            continue
        if edge.get("from") not in ids:
            errors.append(f"edge {index} references missing source node {edge.get('from')!r}.")
        if edge.get("to") not in ids:
            errors.append(f"edge {index} references missing target node {edge.get('to')!r}.")
        if edge.get("kind", "solid") not in {"solid", "dashed", "dotted"}:
            errors.append(f"edge {index} kind must be solid, dashed, or dotted.")
    size = spec.get("size", {})
    if size and not isinstance(size, dict):
        errors.append("size must be an object.")
    return errors


def build_scene(spec: Dict[str, Any]) -> Scene:
    size = spec.get("size") or {}
    width = int(size.get("width", 1600))
    height = int(size.get("height", 900))
    if not 640 <= width <= 4000 or not 640 <= height <= 4000:
        raise ValueError("width and height must each be between 640 and 4000 pixels.")
    style = spec["style"]
    scene = Scene(width, height, THEMES[style])
    draw_background(scene, style)
    area = draw_header(scene, spec, style)
    renderer = LAYOUT_RENDERERS[spec["layout"]]
    renderer(scene, spec, area, style)
    draw_footer(scene, spec)
    return scene


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Render a deterministic Kimi-inspired infographic from JSON."
    )
    parser.add_argument("input", type=Path, help="UTF-8 JSON specification")
    parser.add_argument(
        "--out",
        type=Path,
        required=True,
        help="Output path without extension",
    )
    parser.add_argument(
        "--format",
        choices=("svg", "png", "both"),
        default="both",
        help="Output format (default: both)",
    )
    parser.add_argument(
        "--strict",
        action="store_true",
        help="Fail before writing if text or references overflow",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    try:
        spec = json.loads(args.input.read_text(encoding="utf-8"))
    except FileNotFoundError:
        print(f"error: input file not found: {args.input}", file=sys.stderr)
        return 2
    except json.JSONDecodeError as exc:
        print(f"error: invalid JSON: {exc}", file=sys.stderr)
        return 2

    errors = validate_spec(spec)
    if errors:
        for error in errors:
            print(f"error: {error}", file=sys.stderr)
        return 2

    try:
        scene = build_scene(spec)
    except Exception as exc:
        print(f"error: could not build scene: {exc}", file=sys.stderr)
        return 2

    if scene.errors:
        for error in scene.errors:
            print(f"overflow: {error}", file=sys.stderr)
        if args.strict:
            return 3

    args.out.parent.mkdir(parents=True, exist_ok=True)
    if args.format in {"svg", "both"}:
        svg_path = args.out.with_suffix(".svg")
        svg_path.write_text(scene.to_svg(), encoding="utf-8")
        print(svg_path)
    if args.format in {"png", "both"}:
        png_path = args.out.with_suffix(".png")
        try:
            scene.save_png(png_path)
        except RuntimeError as exc:
            print(f"error: {exc}", file=sys.stderr)
            return 4
        print(png_path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
