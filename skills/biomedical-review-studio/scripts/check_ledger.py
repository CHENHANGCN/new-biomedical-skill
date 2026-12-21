"""Offline consistency checks. No network access or scientific inference."""
import argparse
import csv
import sys
from collections import Counter
from datetime import date
from pathlib import Path

SRC = 'sid record study identity reading update channel date action'.split()
USE = 'version cid location claim sid key role access locator finding verdict action'.split()

def rows(path, fields):
    with path.open(encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f, delimiter="\t", strict=True)
        if reader.fieldnames != fields:
            raise ValueError(f"{path.name} 表头须为 {' | '.join(fields)}")
        result = []
        for row in reader:
            if None in row or None in row.values():
                raise ValueError(f"{path.name} 第 {reader.line_num} 行列数不符")
            row = {k: v.strip() for k, v in row.items()}
            if any(row.values()):
                result.append(row)
        if not result:
            raise ValueError(f"{path.name} 没有记录")
        return result

def check(row, tag, required, enums):
    for key in required.split():
        if not row[key]:
            raise ValueError(f"{tag} 缺 {key}")
    for key, values in enums.items():
        if row[key] not in values.split():
            raise ValueError(f"{tag} {key} 只能填 {values}")

def audit(sources, pairs):
    refs, seen, wording = {}, set(), {}
    review = []
    for s in sources:
        sid = s["sid"]
        check(s, sid or "文献", "sid record reading", {
            "identity":"已核 冲突 待核 未定位",
            "update":"已查未见 更正 关注声明 撤稿 恢复 冲突 查询失败 未查"})
        if sid in refs:
            raise ValueError(f"{sid} 文献 ID 重复")
        refs[sid] = s
        if s['date']:
            date.fromisoformat(s['date'])
        if s['update'] != '未查' and not (s['channel'] and s['date']):
            raise ValueError(f"{sid} 缺更新核查来源或日期")
        if s['identity'] != '已核':
            review.append(f"{sid} 身份{s['identity']}")
        if s['update'] not in ('已查未见','未查'):
            review.append(f"{sid} {s['update']}，{s['action'] or '须记录处理'}")
    versions = {p['version'] for p in pairs}
    if len(versions) != 1:
        raise ValueError("需分版本运行")
    keyrefs = set()
    for p in pairs:
        cid, sid = p["cid"], p["sid"]
        tag = f"{cid}/{sid}"
        check(p, tag, "version cid location claim sid finding", {
            "key":"0 1", "role":"证据 讨论通告",
            "access":"未读 题录 摘要 摘录 正文 图表 附件",
            "verdict":"支持 部分支持 不支持 相反 资料不足 未核"})
        if sid not in refs:
            raise ValueError(f"{tag} 文献 ID 不存在")
        if (cid, sid) in seen:
            raise ValueError(f"{tag} 配对重复")
        seen.add((cid, sid))
        info = (p['location'], p['claim'], p['key'])
        if wording.setdefault(cid, info) != info:
            raise ValueError(f"{cid} 同一 ID 的位置、论断或承重标记不一致")
        s = refs[sid]
        if p['key'] == '1':
            keyrefs.add(sid)
        if p['role'] == '证据' and s['update'] == '撤稿':
            review.append(f"{tag} 撤稿不能作支持证据")
        if p['access'] in ('题录','未读') and p['verdict'] not in ('未核','资料不足'):
            review.append(f"{tag} 阅读范围与判定冲突")
        if p['verdict'] not in ('未核','资料不足') and not p['locator']:
            review.append(f"{tag} 缺原文定位")
        if p['verdict'] != '支持':
            review.append(f"{tag} {p['verdict']}，{p['action'] or '须处理'}")
        elif p['access'] in ('摘要','摘录'):
            review.append(f"{tag} 仅据{p['access']}，不可算核过全文相应位置")
    for sid in sorted(keyrefs):
        if refs[sid]['update'] == '未查':
            review.append(f"{sid} 承重来源发表状态未查")
    print("仅统计表内记录。版本", next(iter(versions)))
    print("文献 ID", len(refs), "配对涉及文献", len({s for _,s in seen}),
          "承重来源", len(keyrefs), "论断位置", len(wording), "配对", len(seen))
    for label, items, col in [('身份',sources,'identity'),('发表更新',sources,'update'),
                              ('配对判定',pairs,'verdict'),('配对阅读范围',pairs,'access')]:
        print(label, dict(Counter(item[col] for item in items)))
    print("标为支持的配对按实际阅读范围", dict(Counter(p['access'] for p in pairs if p['verdict']=='支持')))
    print("此结果不验证文献、语义或投稿准备度。")
    for issue in review:
        print("复查",issue)
    return int(bool(review))

def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('sources', type=Path)
    cli.add_argument('claims', type=Path)
    args = cli.parse_args()
    try:
        return audit(rows(args.sources, SRC), rows(args.claims, USE))
    except (ValueError, OSError, csv.Error) as exc:
        print("输入错误",exc,file=sys.stderr)
        return 2

if __name__ == "__main__":
    sys.exit(main())
