#!/usr/bin/env python3
"""Heuristic Chinese prose diagnostics; no authorship or quality scoring."""
import argparse
import json
import re
from collections import defaultdict
from pathlib import Path
from statistics import median

HAN = re.compile(r'[\u3400-\u4dbf\u4e00-\u9fff\U00020000-\U0002FA1F]')
PATTERNS = {
    '可能的反转结构': r'不是[^。！？\n]{1,60}而是',
    '抽象强调': r'真正重要的是|真正的核心|归根结底|说到底|核心不在于',
    '可能的模糊归因': r'研究表明|专家认为|很多人都认为|众所周知',
    '可能的防御性表达': r'这并不能|这不意味着|尚不足以说明|仍需要更多验证',
}

def extract(text):
    """Return cleaned lines with original line numbers; common Markdown only."""
    fence = None
    frontmatter = False
    output = []
    for n, line in enumerate(text.splitlines(), 1):
        s = line.strip()
        if n == 1 and s == '---':
            frontmatter = True
            continue
        if frontmatter:
            if s in ('---', '...'):
                frontmatter = False
            continue
        mark = re.match(r'^(`{3,}|~{3,})', s)
        if mark:
            m = mark.group()
            if fence is None:
                fence = m
            elif m[0] == fence[0] and len(m) >= len(fence) and not s[len(m):].strip():
                fence = None
            continue
        if fence or s.startswith('>') or s.startswith('<!--'):
            continue
        if re.match(r'^#{1,6}\s', s) or re.fullmatch(r'[-*_ ]{3,}', s):
            continue
        s = re.sub(r'!\[[^\]]*\]\([^)]*\)', '', s)
        s = re.sub(r'\[([^\]]+)\]\([^)]*\)', r'\1', s)
        s = re.sub(r'`+[^`]*`+', '', s)
        s = re.sub(r'https?://\S+', '', s)
        s = re.sub(r'^\s*(?:[-+*]|\d+[.)])\s+', '', s)
        s = re.sub(r'[*_~]', '', s).strip()
        output.append((n, s))
    return output

def stats(text):
    lines = extract(text)
    body = '\n'.join(s for _, s in lines)
    sentences = [s.strip() for s in re.split(r'[。！？!?；;\n]+', body) if s.strip()]
    lengths = [len(HAN.findall(s)) for s in sentences if HAN.search(s)]
    paragraphs = []
    current = []
    for n, s in lines:
        if s:
            current.append((n,s))
        elif current:
            paragraphs.append(current); current=[]
    if current:
        paragraphs.append(current)
    groups=defaultdict(list)
    for para in paragraphs:
        normalized = re.sub(r'\s+', '', ''.join(s for _,s in para))
        if normalized:
            groups[normalized].append(para[0][0])
    hits=[]
    for n,s in lines:
        for category, pattern in PATTERNS.items():
            for m in re.finditer(pattern,s):
                hits.append({'line':n,'category':category,'match':m.group()})
    return {'han_characters':len(HAN.findall(body)),
            'paragraph_count':len(paragraphs),
            'paragraph_han_lengths':[sum(len(HAN.findall(s)) for _,s in para) for para in paragraphs],
            'sentence_count_with_han':len(lengths),
            'sentence_han_lengths':{'min':min(lengths,default=0),'median':median(lengths) if lengths else 0,'max':max(lengths,default=0)},
            'duplicate_paragraphs':[{'lines':ns,'preview':s[:80]} for s,ns in groups.items() if len(ns)>1],
            'review_candidates':hits,
            'note':'启发式诊断，非质量分数或 AI 检测；需结合原文上下文。'}

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('file',type=Path)
    args=parser.parse_args()
    print(json.dumps(stats(args.file.read_text(encoding='utf-8-sig')),ensure_ascii=False,indent=2))

if __name__=='__main__':
    main()
