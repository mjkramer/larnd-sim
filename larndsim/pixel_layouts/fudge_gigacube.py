#!/usr/bin/env python3

import argparse
import yaml


def tile_chip_to_io():
    result = {}
    for tile in range(1, 160+1):
        result[tile] = {}
        for chip in range(11, 170+1):
            result[tile][chip] = 1000 + tile
    return result


def tile_indeces():
    result = {}
    for tile in range(1, 160+1):
        tpc = 1 + ((tile-1) // 80)
        local_tile = 1 + ((tile-1) % 80)
        result[tile] = [tpc, local_tile]
    return result


def tile_orientations():
    result = {}
    for tile in range(1, 160+1):
        ori = [1, 1, -1] if tile <= 80 else [-1, 1, 1]
        result[tile] = ori
    return result


def tile_positions(ldrift):
    dx, dy, dz = 2*ldrift, 297.6, 476.16
    result = {}
    for itile in range(160):
        ix = itile // 80
        iz = (itile % 80) // 20
        iy = itile % 20
        x, y, z = (ix-0.5)*dx, (9.5-iy)*dy, (iz-1.5)*dz
        result[1+itile] = [round(x, 4), round(y, 4), round(z, 4)]
    return result


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('-i', '--input',
                    default='multi_tile_layout-3.0.40_NDLArModule_v3.yaml')
    ap.add_argument('-o', '--output',
                    default='gigacube_layout-3.0.160.yaml')
    ap.add_argument('--drift', default=20000., type=float,
                    help='Drift length (mm)')
    args = ap.parse_args()

    with open(args.input) as f_in:
        source = yaml.safe_load(f_in)

    result = {}

    result['chip_channel_to_position'] = source['chip_channel_to_position']
    result['drift_length'] = args.drift
    result['multitile_layout_version'] = '3.0.160'
    result['pixel_pitch'] = 3.72

    result['tile_chip_to_io'] = tile_chip_to_io()
    result['tile_indeces'] = tile_indeces()

    result['tile_layout_version'] = '3.0.0'

    result['tile_orientations'] = tile_orientations()
    result['tile_positions'] = tile_positions(args.drift)

    with open(args.output, 'w') as f_out:
        yaml.dump(result, f_out)


if __name__ == '__main__':
    main()
