#!/usr/bin/env python3
# decode-reply — the shared bounded-restoration + cut tool for relay replies
# (orchestrate's Harvest, the byte-check-off path). One implementation replaces the
# per-reply bespoke decode scripts; their recurring bug classes die here.
#
# Order of operations:
#   1. read the capture; the reply region starts at the first whole line that begins
#      with --phrase (when given and present), else the whole message;
#   2. truncate at the whole-line sentinel (unique; the post-sentinel chatter is saved
#      to <harvest>/post-sentinel.md; the truncation asserted lossless); with --cut-off
#      a missing sentinel is recorded, without it the run fails;
#   3. assert each --marker label:BEGIN:END[:filename]'s BEGIN unique in the region
#      (END unique too unless --cut-off and absent), then repair both sides of each
#      marker string: an adjacent space becomes LF, a direct abutment gains an LF —
#      the bounded restoration, whitespace only;
#   4. cut each COMPLETE artifact (exactly one non-empty line between the marker
#      lines), decode the dictated delimiter (default U+23CE) to LF, write it to
#      <harvest>/<filename>; a begun-but-unended artifact under --cut-off is written
#      as <filename>.partial;
#   5. assert the restoration reversible: undoing every inserted LF (restoring the
#      removed spaces), each located by its own unique marker string, reproduces the
#      truncated pre-repair region byte-exactly;
#   6. write the restored reply to --out, the post-sentinel tail beside the artifacts,
#      and print a content-free report (sizes, shas, ops, counts; ASCII previews of
#      the cut tails only).
#
# What it does NOT do: the artifact-specific law probes, palette measurements, the
# hex-split prose pre-pass (a one-off class as of 2026-12-03 — handle bespoke if it
# recurs), scoring/commentary lines (bespoke). The frozen tools (extract-reply.py,
# bytecheck.py) stay untouched: this is the off-path helper, not their replacement.
import argparse
import hashlib
import os
import sys

DEFAULT_RET = '\u23ce'


def sha(b):
    return hashlib.sha256(b).hexdigest()


def die(msg):
    print('decode-reply: ' + msg)
    sys.exit(2)


def parse_markers(specs):
    markers = []
    for spec in specs:
        parts = spec.split(':', 3)
        if len(parts) < 3:
            die('marker %r: expected label:BEGIN:END[:filename]' % spec)
        label, begin, end = parts[0], parts[1], parts[2]
        fname = parts[3] if len(parts) == 4 else (label + '.txt')
        if not begin or not end:
            die('marker %r: empty BEGIN/END' % spec)
        markers.append((label, begin, end, fname))
    return markers


def repair_string(work, s, ops, label, which):
    """Repair the glue on both sides of one marker string s."""
    i = work.index(s)
    pre = work[i - 1] if i > 0 else '\n'
    if pre == '\n':
        pass
    elif pre == ' ':
        work = work[:i - 1] + '\n' + work[i:]
        ops.append((label, which, 'pre', 'space'))
    else:
        work = work[:i] + '\n' + work[i:]
        ops.append((label, which, 'pre', 'direct'))
    i = work.index(s)
    j = i + len(s)
    post = work[j] if j < len(work) else '\n'
    if post == '\n':
        pass
    elif post == ' ':
        work = work[:j] + '\n' + work[j + 1:]
        ops.append((label, which, 'post', 'space'))
    else:
        work = work[:j] + '\n' + work[j:]
        ops.append((label, which, 'post', 'direct'))
    return work


def repair_marker(work, marker, ops):
    label, begin, end = marker[0], marker[1], marker[2]
    work = repair_string(work, begin, ops, label, 'begin')
    if work.count(end) == 1:
        work = repair_string(work, end, ops, label, 'end')
    return work


def undo_repairs(work, markers, ops):
    by_key = {}
    for (label, which, side, kind) in ops:
        by_key[(label, which, side)] = kind
    strings = {}
    for (label, begin, end, fname) in markers:
        strings[(label, 'begin')] = begin
        strings[(label, 'end')] = end
    back = work
    for marker in reversed(markers):
        label = marker[0]
        for which in ('end', 'begin'):
            for side in ('post', 'pre'):
                if (label, which, side) not in by_key:
                    continue
                kind = by_key[(label, which, side)]
                s = strings[(label, which)]
                i = back.index(s)
                if side == 'pre':
                    if i == 0:
                        die('undo: %s %s pre at region start' % (label, which))
                    if back[i - 1] != '\n':
                        die('undo: %s %s pre side is %r, expected LF' % (
                            label, which, back[i - 1]))
                    back = back[:i - 1] + (' ' if kind == 'space' else '') + back[i:]
                else:
                    j = i + len(s)
                    if j >= len(back) or back[j] != '\n':
                        die('undo: %s %s post side is %r, expected LF' % (
                            label, which, back[j] if j < len(back) else '<region end>'))
                    back = back[:j] + (' ' if kind == 'space' else '') + back[j + 1:]
    return back


def main():
    ap = argparse.ArgumentParser(description='decode-reply — see the module docstring.')
    ap.add_argument('--capture', required=True)
    ap.add_argument('--out', required=True)
    ap.add_argument('--harvest', required=True)
    ap.add_argument('--phrase', default=None)
    ap.add_argument('--marker', action='append', default=[])
    ap.add_argument('--sentinel', default='COMPLETE')
    ap.add_argument('--ret', default=DEFAULT_RET)
    ap.add_argument('--cut-off', action='store_true')
    args = ap.parse_args()

    markers = parse_markers(args.marker)
    raw = open(args.capture, 'rb').read()
    text = raw.decode('utf-8')
    report = ['capture: bytes=%d sha256=%s' % (len(raw), sha(raw))]

    # 1. the reply region
    lines = text.split('\n')
    start = 0
    if args.phrase:
        pi = [k for k, l in enumerate(lines) if l.startswith(args.phrase)]
        if len(pi) != 1:
            die('phrase %r line count=%d (need 1)' % (args.phrase, len(pi)))
        start = pi[0]
        report.append('region: starts at line %d (the phrase line)' % start)
    region = '\n'.join(lines[start:])
    pre_repair = region  # the reversibility reference (post-truncation, pre-repair)

    # 2. the sentinel truncation
    tail = None
    if args.sentinel:
        tlines = region.split('\n')
        cl = [k for k, l in enumerate(tlines) if l.strip() == args.sentinel]
        if len(cl) == 1:
            c = cl[0]
            truncated = '\n'.join(tlines[:c + 1])
            trailing = tlines[c + 1:]
            if trailing:
                tail = '\n'.join(trailing)
                if truncated + '\n' + tail != region:
                    die('the sentinel truncation is not lossless')
            elif truncated != region:
                die('the sentinel truncation is not lossless')
            region = truncated
            pre_repair = region
            report.append('sentinel: %r at region line %d; post-sentinel %d bytes' % (
                args.sentinel, c, len(tail.encode('utf-8')) if tail is not None else 0))
        else:
            if not args.cut_off:
                die('whole-line sentinel %r count=%d (need 1), or pass --cut-off' % (
                    args.sentinel, len(cl)))
            report.append('sentinel: absent (cut-off recorded)')

    # 3. uniqueness, then the repairs
    for (label, begin, end, fname) in markers:
        cb = region.count(begin)
        if cb != 1 and not (args.cut_off and cb == 0):
            die('marker %s BEGIN %r count=%d in the region' % (label, begin, cb))
        ce = region.count(end)
        if ce != 1 and not (args.cut_off and ce == 0):
            die('marker %s END %r count=%d in the region' % (label, end, ce))
    ops = []
    for m in markers:
        if region.count(m[1]) == 1:
            region = repair_marker(region, m, ops)
    report.append('glue ops: ' + (', '.join('%s.%s.%s' % (op[0], op[2], op[3]) for op in ops) if ops else 'none'))

    # 4. cut + decode the artifacts
    rlines = region.split('\n')
    os.makedirs(args.harvest, exist_ok=True)
    for (label, begin, end, fname) in markers:
        if region.count(begin) != 1:
            report.append('%s: BEGIN absent (nothing arrived for this artifact)' % label)
            continue
        bis = [k for k, l in enumerate(rlines) if l == begin]
        eis = [k for k, l in enumerate(rlines) if l == end]
        if len(eis) == 1:
            if eis[0] <= bis[0]:
                die('marker %s END precedes BEGIN' % label)
            body = [l for l in rlines[bis[0] + 1:eis[0]] if l.strip() != '']
            if len(body) != 1:
                die('marker %s: expected one artifact line between the markers, got %d' % (
                    label, len(body)))
            decoded = body[0].replace(args.ret, '\n')
            out_path = os.path.join(args.harvest, fname)
            with open(out_path, 'wb') as f:
                f.write(decoded.encode('utf-8'))
            report.append('%s: artifact one-line bytes=%d RET=%d decoded bytes=%d lines=%d sha256=%s' % (
                label, len(body[0].encode('utf-8')), body[0].count(args.ret),
                len(decoded.encode('utf-8')), decoded.count('\n') + 1,
                sha(decoded.encode('utf-8'))))
            report.append('%s: -> %s' % (label, out_path))
        else:
            if not args.cut_off:
                die('marker %s: END absent and --cut-off not given' % label)
            body = [l for l in rlines[bis[0] + 1:] if l.strip() != '']
            if len(body) != 1:
                die('marker %s: expected one partial artifact line, got %d' % (
                    label, len(body)))
            decoded = body[0].replace(args.ret, '\n')
            out_path = os.path.join(args.harvest, fname + '.partial')
            with open(out_path, 'wb') as f:
                f.write(decoded.encode('utf-8'))
            report.append('%s: partial bytes=%d sha256=%s tail=%r' % (
                label, len(decoded.encode('utf-8')), sha(decoded.encode('utf-8')),
                decoded[-60:].encode('ascii', 'replace').decode('ascii')))
            report.append('%s: -> %s' % (label, out_path))

    # 5. the reversibility assertion
    back = undo_repairs(region, markers, ops)
    if back != pre_repair:
        k = 0
        while k < min(len(back), len(pre_repair)) and back[k] == pre_repair[k]:
            k += 1
        die('the reversibility assertion FAILED at %d: back=%r expected=%r' % (
            k, back[max(0, k - 30):k + 30].encode('ascii', 'replace').decode('ascii'),
            pre_repair[max(0, k - 30):k + 30].encode('ascii', 'replace').decode('ascii')))
    report.append('reversibility: PASS (byte-exact)')

    # 6. the outputs
    with open(args.out, 'wb') as f:
        f.write(region.encode('utf-8'))
    report.append('reply (restored): bytes=%d sha256=%s -> %s' % (
        len(region.encode('utf-8')), sha(region.encode('utf-8')), args.out))
    if tail is not None:
        with open(os.path.join(args.harvest, 'post-sentinel.md'), 'wb') as f:
            f.write(tail.encode('utf-8'))
        report.append('post-sentinel: saved')

    print('\n'.join(report))


if __name__ == '__main__':
    main()
