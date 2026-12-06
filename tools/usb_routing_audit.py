#!/usr/bin/env python3
"""Akerasoft 2026: planar USB track audit for the SNEStoUSB KiCad PCB.
Standard library only. Not a DRC, impedance solver or physical continuity test.
Tracks must meet at exact rounded endpoints/pad centers; copper overlaps and
zones are deliberately not inferred. Via/barrel and component lengths excluded.
"""
import argparse
import collections
import heapq
import json
import math
import re
from pathlib import Path
from net_aliases import canonical_net, net_names


def parse(text):
    stack = []
    result = None
    for token in re.findall(r'"(?:\\.|[^"\\])*"|[^\s()]+|[()]', text):
        if token == '(':
            stack.append([])
        elif token == ')':
            node = stack.pop()
            if stack:
                stack[-1].append(node)
            else:
                result = node
        else:
            stack[-1].append(token.strip('"'))
    if stack or result is None or result[0] != 'kicad_pcb':
        raise ValueError('Invalid KiCad PCB')
    return result


def get(node, key, default=None):
    return next((v[1:] for v in node if isinstance(v, list) and v[0] == key), default)


def xy(values):
    return tuple(round(float(v), 5) for v in values[:2])


def audit(board):
    root = parse(board.read_text(encoding='utf-8-sig'))
    names = net_names(root)
    relevant = {'USB_DP', 'USB_DM', 'MCU_DP', 'MCU_DM'}
    graph = collections.defaultdict(lambda: collections.defaultdict(list))
    lengths = collections.defaultdict(lambda: collections.defaultdict(float))
    vias = collections.Counter()
    pads = {}

    def edge(net, a, b, weight):
        graph[net][a].append((b, weight))
        graph[net][b].append((a, weight))

    for node in root:
        if not isinstance(node, list):
            continue
        kind = node[0]
        if kind in ('segment', 'via', 'arc'):
            net = names.get(get(node, 'net', [''])[0], canonical_net(get(node, 'net', [''])[0]))
            if net not in relevant:
                continue
            if kind == 'arc':
                raise ValueError('USB arc measurement not supported')
            if kind == 'segment':
                layer = get(node, 'layer')[0]
                a, b = xy(get(node, 'start')), xy(get(node, 'end'))
                distance = math.dist(a, b)
                lengths[net][layer] += distance
                edge(net, (*a, layer), (*b, layer), distance)
            else:
                layers = get(node, 'layers')
                if set(layers) != {'F.Cu', 'B.Cu'}:
                    raise ValueError('Unexpected USB via layer pair')
                p = xy(get(node, 'at'))
                edge(net, (*p, 'F.Cu'), (*p, 'B.Cu'), 0)
                vias[net] += 1
        elif kind == 'footprint':
            ref = next((p[2] for p in node if isinstance(p, list) and p[:2] in (['property','Reference'],['fp_text','reference'])), None)
            loc = list(map(float, get(node, 'at')))
            angle = -math.radians(loc[2] if len(loc) > 2 else 0)
            for p in node:
                if not isinstance(p, list) or p[0] != 'pad':
                    continue
                net = names.get(get(p, 'net', [''])[0], canonical_net(get(p, 'net', [''])[0]))
                if net not in relevant:
                    continue
                x, y = map(float, get(p, 'at')[:2])
                pos = xy((loc[0]+x*math.cos(angle)-y*math.sin(angle), loc[1]+x*math.sin(angle)+y*math.cos(angle)))
                layers = get(p, 'layers')
                if p[2] == 'thru_hole' and '*.Cu' in layers:
                    nodes = [(*pos, 'F.Cu'), (*pos, 'B.Cu')]
                    edge(net, *nodes, 0)
                elif p[2] == 'smd' and 'F.Cu' in layers:
                    nodes = [(*pos, 'F.Cu')]
                else:
                    raise ValueError(f'Unsupported pad layer: {ref}.{p[1]}')
                key = f'{ref}.{p[1]}'
                if key in pads:
                    raise ValueError(f'Duplicate USB pad: {key}')
                pads[key] = (net, nodes)

    def path(net, start, end):
        sn, starts = pads[start]
        en, ends = pads[end]
        if sn != net or en != net:
            raise ValueError(f'Unexpected net: {start}, {end}')
        distances = {p: 0 for p in starts}
        queue = [(0, p) for p in starts]
        heapq.heapify(queue)
        while queue:
            distance, p = heapq.heappop(queue)
            if distance != distances[p]:
                continue
            if p in ends:
                return distance
            for q, weight in graph[net][p]:
                new = distance + weight
                if new < distances.get(q, math.inf):
                    distances[q] = new
                    heapq.heappush(queue, (new, q))
        raise ValueError(f'No endpoint-connected path: {start} to {end}')

    result = {'nets': {}, 'paths': {}}
    for net in sorted(relevant):
        result['nets'][net] = {'front_mm': lengths[net]['F.Cu'], 'back_mm': lengths[net]['B.Cu'], 'signal_vias': vias[net]}
    for polarity, usb, mcu, a, b, d_in, d_out, r, u in [('D+', 'USB_DP','MCU_DP','A6','B6','1','6','R3','29'),('D-', 'USB_DM','MCU_DM','A7','B7','3','4','R4','30')]:
        legs = {'connector_A_to_ESD_in_mm': path(usb, 'J1.'+a, 'D1.'+d_in), 'connector_B_to_A_mm': path(usb, 'J1.'+b, 'J1.'+a), 'ESD_pad_bridge_mm': path(usb, 'D1.'+d_in, 'D1.'+d_out), 'ESD_out_to_resistor_mm': path(usb, 'D1.'+d_out, r+'.1'), 'resistor_to_MCU_mm': path(mcu, r+'.2','U1.'+u)}
        legs['A_path_mm'] = sum(v for k,v in legs.items() if k != 'connector_B_to_A_mm')
        legs['B_path_mm'] = legs['A_path_mm'] + legs['connector_B_to_A_mm']
        result['paths'][polarity] = legs
    plus, minus = (result['paths'][p] for p in ('D+','D-'))
    result['mismatch_mm'] = {k: abs(plus[k]-minus[k]) for k in ('resistor_to_MCU_mm','A_path_mm','B_path_mm')}
    result['total_signal_vias'] = sum(vias.values())
    return result


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('board', nargs='?', type=Path, default=Path(__file__).resolve().parents[1]/'hardware'/'SNEStoUSB.kicad_pcb')
    args = parser.parse_args()
    print(json.dumps(audit(args.board), indent=2))
