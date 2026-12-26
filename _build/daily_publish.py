# -*- coding: utf-8 -*-
"""每日自动发布：从 queue/<日期>.json 读取待发文章 → 追加到 posts_extra.json → 重建全站 → 推送 IndexNow。

用法：
    python3 daily_publish.py --date 2026-12-27 [--dry-run]
退出码 0 且输出 PUBLISHED=<url1> <url2> ... 表示成功（无待发文章时输出 PUBLISHED= 并退出 0）。
"""
import argparse, datetime, json, os, subprocess, sys, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
EXTRA = os.path.join(HERE, 'posts_extra.json')
QUEUE_DIR = os.path.join(HERE, 'queue')
sys.path.insert(0, HERE)

CAT_MAP = {'selection': '选型指南', 'process': '工艺技术', 'app': '应用知识', 'ops': '运维排查'}
REQUIRED = ('key', 'title', 'excerpt', 'body')


def load_posts():
    if os.path.exists(EXTRA):
        return json.load(open(EXTRA, encoding='utf-8'))
    return []


def normalize(item, date, existing_keys, latest_keys):
    key = str(item['key']).strip()
    if not key.replace('-', '').isalnum():
        raise ValueError('key 只能包含字母、数字和连字符: ' + key)
    if key in existing_keys:
        return None
    cat_key = item.get('cat_key', 'process')
    if cat_key not in CAT_MAP:
        raise ValueError('未知 cat_key: ' + cat_key)
    rel_keys = [k for k in item.get('related', []) if k in existing_keys][:3] or ([k for k in latest_keys if k != key][:3])
    return {
        'key': key, 'rel': 'blog/%s/' % key, 'title': item['title'].strip(),
        'crumb': item.get('crumb') or item['title'].strip()[:22],
        'seo_title': item.get('seo_title') or (item['title'].strip() + '_济南能华机电'),
        'desc': item.get('desc') or item['excerpt'].strip(),
        'keywords': item.get('keywords', '微弧氧化电源'),
        'cat_key': cat_key, 'cat': CAT_MAP[cat_key], 'date': date,
        'read': item.get('read', '约 6 分钟'),
        'cover': item.get('cover', 'assets/img/products/model-50.webp'),
        'excerpt': item['excerpt'].strip(), 'banner_sub': item.get('banner_sub') or item['excerpt'].strip(),
        'body': item['body'], 'related': rel_keys, 'product': item.get('product', 'products/'),
    }


def ping_indexnow(urls):
    key = os.environ.get('INDEXNOW_KEY', '').strip()
    host = os.environ.get('SITE_HOST', '').strip()
    if not key or not host or not urls:
        return 'skipped'
    payload = json.dumps({'host': host, 'key': key, 'keyLocation': 'https://%s/%s.txt' % (host, key), 'urlList': urls}).encode('utf-8')
    req = urllib.request.Request('https://api.indexnow.org/indexnow', data=payload, headers={'Content-Type': 'application/json; charset=utf-8'})
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            return 'HTTP %s' % r.status
    except Exception as e:  # noqa
        return 'failed: %s' % e


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--date', default=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).strftime('%Y-%m-%d'))
    ap.add_argument('--dry-run', action='store_true')
    ap.add_argument('--skip-build', action='store_true')
    args = ap.parse_args()

    qf = os.path.join(QUEUE_DIR, args.date + '.json')
    if not os.path.exists(qf):
        print('队列文件不存在，今日无待发文章:', qf)
        print('PUBLISHED=')
        return 0
    items = json.load(open(qf, encoding='utf-8'))
    posts = load_posts()
    existing = set(p['key'] for p in posts)
    try:
        import zh_blog_data1 as D1, zh_blog_data2 as D2
    except Exception:
        D1 = D2 = None
    static_keys = ([p['key'] for p in D1.POSTS] + [p['key'] for p in D2.POSTS]) if D1 else []
    known = existing | set(static_keys)
    latest_keys = sorted(posts, key=lambda p: p['date'], reverse=True)
    latest_keys = [p['key'] for p in latest_keys][:5] + [k for k in static_keys[:5]]
    new = []
    for it in items:
        for f in REQUIRED:
            if not it.get(f):
                print('跳过缺少字段 %s 的文章: %s' % (f, it.get('key')))
                break
        else:
            try:
                p = normalize(it, args.date, known, latest_keys)
            except ValueError as e:
                print('跳过非法文章:', e); continue
            if p:
                new.append(p); known.add(p['key'])
    if not new:
        print('没有可发布的新文章')
        print('PUBLISHED=')
        return 0
    print('本次发布 %d 篇: %s' % (len(new), ', '.join(p['key'] for p in new)))
    if args.dry_run:
        print('dry-run，未写入')
        return 0
    posts.extend(new)
    json.dump(posts, open(EXTRA, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    if not args.skip_build:
        r = subprocess.run([sys.executable, os.path.join(HERE, 'build.py')], cwd=HERE, capture_output=True, text=True)
        print(r.stdout.strip().splitlines()[0] if r.stdout else '')
        if r.returncode != 0:
            print(r.stdout[-1500:]); print(r.stderr[-1500:])
            print('构建失败，回滚 posts_extra.json')
            json.dump(posts[:-len(new)], open(EXTRA, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
            return 1
    base = os.environ.get('BASE_URL', 'https://mao.nhpwr.com').rstrip('/')
    urls = [base + '/' + p['rel'] for p in new] + [base + '/blog/', base + '/', base + '/rss.xml', base + '/sitemap.xml']
    print('IndexNow:', ping_indexnow(urls))
    print('PUBLISHED=' + ' '.join(urls[:len(new)]))
    return 0


if __name__ == '__main__':
    sys.exit(main())
