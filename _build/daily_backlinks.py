#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Server-side daily backlink publisher for https://mao.nhpwr.com.

Runs on GitHub Actions (no local computer, no browser login, no captcha bypass).
Only free, no-signup, publicly verifiable endpoints are used. A link is marked
`published` only after the public page HTML contains an <a href> pointing to
the target site and the anchor's rel attribute has been inspected.

Adapted from the guardrails in:
  - https://github.com/Ce-Legend/ce-legend-skills (submit-backlinks)
  - https://github.com/flaqai/backlink_skills (backlink-autopilot)
"""
from __future__ import annotations

import datetime as dt
import json
import os
import re
import sys
import time
import urllib.parse
from pathlib import Path

import requests

ROOT = Path(__file__).resolve().parents[1]
TOPICS_PATH = ROOT / "_build" / "backlinks_topics.json"
STATE_PATH = ROOT / "data" / "backlinks.json"
SITE = "https://mao.nhpwr.com/"
TZ = dt.timezone(dt.timedelta(hours=8))
UA = (
    "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/126.0 Safari/537.36 NH-Power-Backlinks/1.0"
)
HEADERS = {"User-Agent": UA, "Accept-Language": "zh-CN,zh;q=0.9,en;q=0.8"}
ANCHOR_RE = re.compile(r"<a\b([^>]*?)href=[\"']([^\"']+)[\"']([^>]*)>", re.I | re.S)

ANCHOR_VARIANTS = [
    "微弧氧化电源厂家",
    "微弧氧化电源",
    "NH POWER 微弧氧化电源",
    "micro-arc oxidation power supply",
    "微弧氧化电源设备",
]

CATEGORY_NOTES = {
    "选型指南": "选型时不要先报一个功率数字，而是把材质牌号、单挂有效成膜面积、电流密度、目标膜厚、节拍与现场冷却条件放在同一张工况表里核算。",
    "工艺技术": "工艺参数不能孤立设定：先固定材质、单挂面积、膜厚目标和槽液条件，再调整电流密度、脉冲频率、占空比与处理时间，并用试片或首件确认窗口。",
    "运维排查": "出现异常时先保留当班参数、报警记录与工件照片，再按“电源侧—挂具接触—槽液与冷却”分段排查，避免一次性同时改动多个变量。",
    "应用知识": "把“能不能做”和“能不能稳定批产”分开验证：先看材质与膜层目标是否匹配，再用试片、首件和小批量连续运行确认节拍与能耗。",
}


def now_iso() -> str:
    return dt.datetime.now(TZ).strftime("%Y-%m-%dT%H:%M:%S+08:00")


def load_topics() -> list[dict]:
    topics = json.loads(TOPICS_PATH.read_text(encoding="utf-8"))
    if not isinstance(topics, list) or len(topics) < 7:
        raise RuntimeError("backlinks_topics.json is empty or malformed")
    return topics


def load_state() -> dict:
    if STATE_PATH.exists():
        try:
            state = json.loads(STATE_PATH.read_text(encoding="utf-8"))
            if isinstance(state, dict) and isinstance(state.get("entries"), list):
                return state
        except Exception:
            pass
    return {
        "site": SITE,
        "policy": {
            "free_only": True,
            "no_signup_required": True,
            "no_captcha_bypass": True,
            "public_page_verification_required": True,
            "credential_policy": "no private tokens or cookies stored; public URLs only",
        },
        "updated_at": "",
        "entries": [],
    }


def save_state(state: dict) -> None:
    state["updated_at"] = now_iso()
    entries = state["entries"]
    state["summary"] = {
        "total": len(entries),
        "published": sum(1 for e in entries if e.get("status") == "published"),
        "submitted_unverified": sum(
            1 for e in entries if e.get("status") == "submitted_unverified"
        ),
        "failed": sum(1 for e in entries if e.get("status") == "failed"),
        "platforms": sorted({e.get("platform", "") for e in entries if e.get("platform")}),
    }
    STATE_PATH.parent.mkdir(parents=True, exist_ok=True)
    tmp = STATE_PATH.with_suffix(".json.tmp")
    tmp.write_text(
        json.dumps(state, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    tmp.replace(STATE_PATH)


def build_content(topic: dict, date: dt.date) -> tuple[str, str]:
    ordinal = (date - dt.date(2026, 1, 1)).days
    anchor = ANCHOR_VARIANTS[ordinal % len(ANCHOR_VARIANTS)]
    title = topic["title"]
    lines = [
        f"# {title}",
        "",
        f"> 微弧氧化电源技术笔记 · 济南能华机电设备有限公司（NH POWER） · {date.isoformat()}",
        "",
        topic["desc"].strip(),
        "",
        "## 要点说明",
        "",
        CATEGORY_NOTES.get(topic.get("cat", ""), CATEGORY_NOTES["选型指南"]),
        "",
        "- 核算口径：峰值电流 I = J × S（电流密度 × 单挂有效面积），工艺功率 P = U × I；再按 20%–30% 预留扩产与工艺调整余量。",
        "- 选型校核：同时核对额定功率、最大正向电流、最高电压与冷却方式，避免“功率够、电流不够”。",
    ]
    faqs = topic.get("faqs") or []
    if faqs:
        lines += ["", "## 常见问答", ""]
        for faq in faqs[:2]:
            q = (faq.get("q") or "").strip()
            a = (faq.get("a") or "").strip()
            if q and a:
                lines += [f"### {q}", "", a, ""]
    lines += [
        "## 延伸阅读",
        "",
        f"- [{anchor} · NH POWER 官网]({SITE})",
        f"- [完整技术文章：{title}]({topic['url']})",
        f"- [相关机型与参数]({topic.get('product') or SITE})",
        "",
        f"资料日期：{date.isoformat()}。本文由济南能华机电设备有限公司（NH POWER）技术内容团队整理；设备参数与工艺指标以双方确认的技术协议、打样结果和验收标准为准。",
        "",
    ]
    body = "\n".join(lines)
    return title, body


def request_json_or_text(method: str, url: str, **kwargs):
    last = None
    for attempt in range(3):
        try:
            resp = requests.request(method, url, timeout=kwargs.pop("timeout", 45), **kwargs)
            if resp.status_code in (429, 500, 502, 503, 504) and attempt < 2:
                time.sleep(3 * (attempt + 1))
                continue
            return resp
        except requests.RequestException as exc:
            last = exc
            if attempt < 2:
                time.sleep(3 * (attempt + 1))
    raise RuntimeError(f"request failed: {last}")


# ---------- channel adapters ----------


def publish_yeet(title: str, body: str) -> str:
    r = request_json_or_text(
        "POST",
        "https://yeet.md/api/share",
        headers={**HEADERS, "Content-Type": "application/json"},
        json={"content": body},
    )
    if r.status_code not in (200, 201):
        raise RuntimeError(f"yeet.md HTTP {r.status_code}: {r.text[:160]}")
    data = r.json()
    url = data.get("url")
    if not url:
        raise RuntimeError("yeet.md returned no url")
    return url


def publish_rentry(title: str, body: str) -> str:
    s = requests.Session()
    s.headers.update(HEADERS)
    g = s.get("https://rentry.org/", timeout=45)
    g.raise_for_status()
    m = re.search(r'name="csrfmiddlewaretoken"\s+value="([^"]+)"', g.text)
    if not m:
        raise RuntimeError("rentry.org csrf token not found")
    r = s.post(
        "https://rentry.org/",
        data={
            "csrfmiddlewaretoken": m.group(1),
            "text": body,
            "edit_code": "",
            "url": "",
            "metadata": "",
        },
        headers={"Referer": "https://rentry.org/"},
        timeout=60,
        allow_redirects=True,
    )
    if r.status_code >= 400:
        raise RuntimeError(f"rentry.org HTTP {r.status_code}: {r.text[:160]}")
    final = r.url
    if not re.match(r"https://rentry\.org/[A-Za-z0-9_-]+/?$", final) or final.rstrip("/") == "https://rentry.org":
        raise RuntimeError(f"rentry.org redirect unexpected: {final}")
    return final


def publish_markdown_page(title: str, body: str) -> str:
    r = request_json_or_text(
        "POST",
        "https://markdown.page/api/publish",
        headers={
            **HEADERS,
            "Content-Type": "text/markdown; charset=utf-8",
            "Accept": "text/html,text/plain",
        },
        data=body.encode("utf-8"),
        timeout=60,
    )
    if r.status_code not in (200, 201):
        raise RuntimeError(f"markdown.page HTTP {r.status_code}: {r.text[:160]}")
    m = re.search(r"https://markdown\.page/[A-Za-z0-9_-]+", r.text)
    if not m:
        raise RuntimeError(f"markdown.page returned no URL: {r.text[:160]}")
    return m.group(0)


CHANNELS = [
    ("yeet.md", publish_yeet),
    ("rentry.org", publish_rentry),
    ("markdown.page", publish_markdown_page),
]


def verify_public_link(public_url: str, target: str = SITE) -> dict:
    """Inspect the public HTML and report actual <a href> evidence."""
    result = {
        "http_status": None,
        "link_verified": False,
        "rel": "",
        "found_links": [],
        "error": "",
    }
    try:
        r = requests.get(
            public_url,
            headers={**HEADERS, "Accept": "text/html,application/xhtml+xml"},
            timeout=45,
            allow_redirects=True,
        )
        result["http_status"] = r.status_code
        if r.status_code != 200:
            result["error"] = f"public page HTTP {r.status_code}"
            return result
        html = r.text
        target_host = urllib.parse.urlparse(target).netloc
        found = []
        for m in ANCHOR_RE.finditer(html):
            attrs = (m.group(1) + " " + m.group(3)).strip()
            href = m.group(2).replace("&amp;", "&")
            parsed = urllib.parse.urlparse(href)
            if parsed.netloc != target_host:
                continue
            found.append(href)
            rel_m = re.search(r"rel=[\"']([^\"']*)[\"']", attrs, re.I)
            if not result["rel"]:
                result["rel"] = rel_m.group(1) if rel_m else ""
        result["found_links"] = found[:5]
        result["link_verified"] = bool(found)
        if not found:
            result["error"] = "no <a href> to target host in public HTML"
    except Exception as exc:  # network/parse failure -> unverified, never fake published
        result["error"] = f"verify failed: {type(exc).__name__}: {exc}"[:300]
    return result


def main() -> int:
    today = dt.datetime.now(TZ).date()
    force = os.environ.get("FORCE_BACKLINKS", "").lower() in ("1", "true", "yes")
    topics = load_topics()
    state = load_state()
    topic = topics[(today - dt.date(2026, 1, 1)).days % len(topics)]
    title, body = build_content(topic, today)

    existing = {
        (e.get("date"), e.get("platform")): e
        for e in state["entries"]
    }
    published_today = 0
    attempted = 0

    for platform, publisher in CHANNELS:
        key = (today.isoformat(), platform)
        old = existing.get(key)
        if old and old.get("status") in ("published", "submitted_unverified") and not force:
            if old.get("status") == "published":
                published_today += 1
            print(f"[skip] {platform} already {old.get('status')} today: {old.get('public_url')}")
            continue

        attempted += 1
        entry = {
            "date": today.isoformat(),
            "platform": platform,
            "topic_title": title,
            "target_url": SITE,
            "article_url": topic["url"],
            "public_url": "",
            "status": "failed",
            "link_verified": False,
            "rel": "",
            "http_status": None,
            "verified_at": "",
            "error": "",
        }
        try:
            public_url = publisher(title, body)
            entry["public_url"] = public_url
            time.sleep(1.5)
            v = verify_public_link(public_url)
            entry.update(
                {
                    "http_status": v["http_status"],
                    "link_verified": v["link_verified"],
                    "rel": v["rel"],
                    "verified_at": now_iso(),
                    "error": v["error"],
                    "status": "published" if v["link_verified"] else "submitted_unverified",
                }
            )
            if v["link_verified"]:
                published_today += 1
            print(f"[{entry['status']}] {platform}: {public_url} rel={v['rel']!r}")
        except Exception as exc:
            entry["error"] = f"{type(exc).__name__}: {exc}"[:300]
            print(f"[failed] {platform}: {entry['error']}", file=sys.stderr)

        # replace an earlier failed record for the same day/platform, or append
        state["entries"] = [e for e in state["entries"] if not (e.get("date") == entry["date"] and e.get("platform") == platform)]
        state["entries"].append(entry)
        save_state(state)

    save_state(state)
    summary = state.get("summary", {})
    print("SUMMARY", json.dumps(summary, ensure_ascii=False))
    gh_summary = os.environ.get("GITHUB_STEP_SUMMARY")
    if gh_summary:
        try:
            with open(gh_summary, "a", encoding="utf-8") as fh:
                fh.write(
                    f"### Daily backlinks {today.isoformat()}\n\n"
                    f"- Published today: {published_today}\n"
                    f"- Attempted today: {attempted}\n"
                    f"- Total verified backlinks: {summary.get('published', 0)}\n"
                )
        except Exception:
            pass
    return 0 if published_today > 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())