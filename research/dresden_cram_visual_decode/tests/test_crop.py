#!/usr/bin/env python3
"""Tests for tools/crop.py (tool 1).  Run with the isolated interpreter:

    /tmp/claude-0/s/781055622031/scratchpad/venv/bin/python -I research/dresden_cram_visual_decode/tests/test_crop.py

The fixture registration used for the plate / pair tests is a SYNTHETIC similarity warp of plate F24
written to a temp directory; it exercises the geometry plumbing and has nothing to do with the real
registration quality (tool 2 reports that).
"""
import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
TOOLS = os.path.join(os.path.dirname(HERE), 'tools')
sys.path.insert(0, TOOLS)

import numpy as np  # noqa: E402
from PIL import Image  # noqa: E402

import crop as C  # noqa: E402
import facsimile_geometry as G  # noqa: E402

CROP_PY = os.path.join(TOOLS, 'crop.py')
PAGE = 24            # pdf 24 = F24
ROI = (1000, 2000, 1500, 2600)


def read_bytes(path):
    with open(path, 'rb') as fh:
        return fh.read()


def load_json(path):
    with open(path, 'r', encoding='utf-8') as fh:
        return json.load(fh)


def sha256_bytes_of(path):
    return hashlib.sha256(read_bytes(path)).hexdigest()


def image_size(path):
    with Image.open(path) as im:
        return im.size


def arr(im):
    return np.asarray(im.convert('RGB'))


class CropTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.mkdtemp(prefix='test_crop_')
        cls.regdir = os.path.join(cls.tmp, 'reg')
        os.makedirs(cls.regdir)
        rec = G.get_page(PAGE)
        cls.rec = rec
        cls.slub = cls.open_rgb(rec['slub_path'])
        cls.wdl = cls.open_rgb(rec['wdl_path'])
        cls.plate = cls.open_rgb(rec['fors_path'])
        # synthetic registration: plate (x, y) -> SLUB (s x + tx, s y + ty)
        cls.s, cls.tx, cls.ty = 2.2, 100.0, 120.0
        s, tx, ty = cls.s, cls.tx, cls.ty
        warped = cls.plate.transform((G.FRAME_W, G.FRAME_H), Image.AFFINE,
                                     (1 / s, 0, -tx / s, 0, 1 / s, -ty / s),
                                     resample=Image.BICUBIC, fillcolor=(255, 255, 255))
        warped.save(os.path.join(cls.regdir, 'fors_F24_slub.jpg'), quality=92)
        reg = {'schema': 'fors_reg_v1', 'F': 24, 'matrix': [[s, 0, tx], [0, s, ty]], 'mesh': None,
               'status': 'OK', 'method': 'synthetic test fixture'}
        with open(os.path.join(cls.regdir, 'reg_F24.json'), 'w') as fh:
            json.dump(reg, fh)
        cls.regimg = cls.open_rgb(os.path.join(cls.regdir, 'fors_F24_slub.jpg'))

    @staticmethod
    def open_rgb(path):
        with Image.open(path) as im:
            return im.convert('RGB')

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.tmp, ignore_errors=True)

    def out(self, name):
        return os.path.join(self.tmp, name)

    def read_png(self, path):
        with Image.open(path) as im:
            return np.asarray(im.convert('RGB')).copy()

    # ---- (a) scale 1/1 equals the PIL crop of the source, pixel for pixel
    def test_a_scale_1_equals_pil_crop(self):
        r = C.crop(PAGE, 'slub', roi=ROI, scale=(1, 1), out=self.out('a_slub.png'))
        self.assertTrue(np.array_equal(self.read_png(r.image_path), arr(self.slub.crop(ROI))))
        self.assertEqual(r.sidecar['resample'], 'none')
        self.assertEqual((r.sidecar['scale_num'], r.sidecar['scale_den']), (1, 1))
        # WDL
        wbox = (100, 200, 300, 500)
        r = C.crop(PAGE, 'wdl', wdl_roi=wbox, scale=(1, 1), out=self.out('a_wdl.png'))
        self.assertTrue(np.array_equal(self.read_png(r.image_path), arr(self.wdl.crop(wbox))))
        self.assertEqual(r.sidecar['roi_src_px'], list(wbox))
        # registered plate
        r = C.crop(PAGE, 'fors_reg', roi=ROI, scale=(1, 1), out=self.out('a_reg.png'), reg_dir=self.regdir)
        self.assertTrue(np.array_equal(self.read_png(r.image_path), arr(self.regimg.crop(ROI))))
        # raw plate: the pixels are the plate pixels at the recorded plate box
        r = C.crop(PAGE, 'fors', roi=ROI, scale=(1, 1), out=self.out('a_fors.png'), reg_dir=self.regdir)
        pb = tuple(r.sidecar['roi_src_px'])
        self.assertTrue(np.array_equal(self.read_png(r.image_path), arr(self.plate.crop(pb))))

    # ---- (b) sidecar sha256 equals the sha256 of the source file
    def test_b_sidecar_sha256_matches_source(self):
        shared = os.path.join(G.SHARED)
        known = {}
        for fn in ('slub_sha256.txt', 'wdl_raw_sha256.txt', 'fors_raw_sha256.txt'):
            p = os.path.join(shared, fn)
            if os.path.exists(p):
                for line in read_bytes(p).decode().splitlines():
                    parts = line.split()
                    if len(parts) == 2:
                        known[parts[1]] = parts[0]
        cases = [('slub', dict(roi=ROI)), ('wdl', dict(wdl_roi=(100, 200, 300, 500))),
                 ('fors', dict(roi=ROI)), ('fors_reg', dict(roi=ROI)), ('pair', dict(roi=ROI))]
        for src, kw in cases:
            r = C.crop(PAGE, src, out=self.out('b_%s.png' % src), reg_dir=self.regdir, **kw)
            sc = load_json(r.sidecar_path)
            self.assertEqual(sc['source_sha256'], sha256_bytes_of(sc['source_path']), src)
            self.assertEqual(sc['source_size'], list(image_size(sc['source_path'])), src)
            self.assertEqual(sc['page'], PAGE)
            self.assertEqual(sc['src'], src)
            self.assertEqual(sc['transform'], 'none')
            self.assertFalse(sc['overlay'])
            base = os.path.basename(sc['source_path'])
            if base in known:             # independent record made when the inputs were verified
                self.assertEqual(sc['source_sha256'], known[base], base)
        self.assertIn('slub_00000024.jpg', known)

    # ---- (c) --ticks leaves the interior identical to the no-ticks crop
    def test_c_ticks_interior_identical(self):
        for src, kw in (('slub', dict(roi=ROI, scale=(1, 1))), ('slub', dict(roi=ROI, scale=(1, 2))),
                        ('wdl', dict(wdl_roi=(50, 60, 400, 700))), ('fors', dict(roi=ROI)),
                        ('pair', dict(roi=ROI, scale=(1, 2)))):
            tag = '%s_%s' % (src, kw.get('scale', ('d', 'd'))[1])
            plain = C.crop(PAGE, src, out=self.out('c_plain_%s.png' % tag), reg_dir=self.regdir, **kw)
            ticks = C.crop(PAGE, src, ticks=True, out=self.out('c_ticks_%s.png' % tag), reg_dir=self.regdir, **kw)
            a, b = self.read_png(plain.image_path), self.read_png(ticks.image_path)
            m = ticks.sidecar['margin_px']
            self.assertEqual(m, 48)
            self.assertEqual(b.shape, (a.shape[0] + m, a.shape[1] + m, 3), tag)
            self.assertTrue(np.array_equal(b[m:, m:], a), tag)
            margin_dark = (b[:m, :, :].min(axis=2) < 128).sum() + (b[:, :m, :].min(axis=2) < 128).sum()
            self.assertGreater(margin_dark, 50, 'tick marks and labels must be drawn in the margin: ' + tag)
            self.assertEqual(plain.sidecar['margin_px'], 0)
            self.assertEqual(ticks.sidecar['roi_src_px'], plain.sidecar['roi_src_px'])
            self.assertEqual(ticks.sidecar['source_sha256'], plain.sidecar['source_sha256'])
        # tick units
        t = C.crop(PAGE, 'slub', roi=ROI, ticks=True, out=self.out('c_u1.png'))
        self.assertEqual(t.sidecar['tick_units'], 'slub_px')
        t = C.crop(PAGE, 'fors', roi=ROI, ticks=True, out=self.out('c_u2.png'), reg_dir=self.regdir)
        self.assertEqual(t.sidecar['tick_units'], 'plate_px')

    # ---- (d) pair mode: two panels of equal size, 6 px white separator
    def test_d_pair_equal_panels(self):
        for scale in ((1, 1), (1, 3), None):
            r = C.crop(PAGE, 'pair', roi=ROI, scale=scale, out=self.out('d_pair.png'), reg_dir=self.regdir)
            a = self.read_png(r.image_path)
            pb = r.sidecar['pair']['panels_in_interior']
            lw = pb['left'][2] - pb['left'][0]
            rw = pb['right'][2] - pb['right'][0]
            self.assertEqual(lw, rw)
            self.assertEqual(pb['left'][3] - pb['left'][1], pb['right'][3] - pb['right'][1])
            self.assertEqual(pb['separator_px'], 6)
            self.assertEqual(a.shape[1], 2 * lw + 6)
            self.assertTrue((a[:, lw:lw + 6] == 255).all(), 'separator must be 6 px of white')
            ref_l = C.crop(PAGE, 'slub', roi=ROI, scale=scale, out=self.out('d_l.png'))
            ref_r = C.crop(PAGE, 'fors_reg', roi=ROI, scale=scale, out=self.out('d_r.png'), reg_dir=self.regdir)
            self.assertTrue(np.array_equal(a[:, :lw], self.read_png(ref_l.image_path)))
            self.assertTrue(np.array_equal(a[:, lw + 6:], self.read_png(ref_r.image_path)))
            self.assertEqual(r.sidecar['pair']['right']['sha256'], sha256_bytes_of(os.path.join(self.regdir, 'fors_F24_slub.jpg')))
            self.assertEqual(r.sidecar['roi_slub'], list(ROI))

    # ---- (e) WDL <-> SLUB roi conversion round-trips within 1 px
    def test_e_wdl_roi_roundtrip(self):
        rng = np.random.RandomState(7)
        worst = 0
        for _ in range(400):
            x0, x1 = sorted(rng.randint(0, 685, 2))
            y0, y1 = sorted(rng.randint(0, 1351, 2))
            wbox = [int(x0), int(y0), int(x1), int(y1)]
            sbox = G.wdl_box_to_slub(wbox)
            back = G.slub_box_to_wdl(sbox)
            worst = max(worst, max(abs(a - b) for a, b in zip(wbox, back)))
        self.assertLessEqual(worst, 1)
        # exact factors: full WDL frame is the full SLUB frame, and they match 5.6637 / 5.6659
        self.assertEqual(G.wdl_box_to_slub([0, 0, 684, 1350]), [0, 0, 3874, 7649])
        sb = G.wdl_box_to_slub([100, 100, 200, 200])
        self.assertAlmostEqual(sb[0], 100 * 5.6637, delta=0.6)
        self.assertAlmostEqual(sb[1], 100 * 5.6659, delta=0.6)
        # through the tool: the sidecar carries the converted SLUB roi and the untouched WDL box
        r = C.crop(PAGE, 'wdl', wdl_roi=(120, 340, 260, 640), out=self.out('e.png'))
        self.assertEqual(r.sidecar['roi_src_px'], [120, 340, 260, 640])
        self.assertEqual(r.sidecar['roi_slub'], G.wdl_box_to_slub([120, 340, 260, 640]))
        back = G.slub_box_to_wdl(r.sidecar['roi_slub'])
        self.assertLessEqual(max(abs(a - b) for a, b in zip(back, [120, 340, 260, 640])), 1)
        r2 = C.crop(PAGE, 'slub', wdl_roi=(120, 340, 260, 640), scale=(1, 2), out=self.out('e2.png'))
        self.assertEqual(r2.sidecar['roi_src_px'], G.wdl_box_to_slub([120, 340, 260, 640]))

    # ---- (f) bad page numbers and pale leaves with --src fors fail clearly
    def run_cli(self, *args):
        p = subprocess.run([sys.executable, '-I', CROP_PY] + list(args), capture_output=True, text=True)
        return p.returncode, p.stdout, p.stderr

    def test_f_bad_page_and_pale_leaf_fail(self):
        for bad in ('0', '79', '-3', 'abc', '1.5', '999'):
            rc, out, err = self.run_cli('--page', bad, '--src', 'slub', '--out', self.out('f.png'))
            self.assertNotEqual(rc, 0, bad)
            self.assertEqual(out.strip(), '', bad)
            self.assertIn('page', err.lower(), bad)
            self.assertIn('1..78', err, bad)
        with self.assertRaises(C.CropError):
            C.crop(0, 'slub', out=self.out('f2.png'))
        with self.assertRaises(C.CropError):
            C.crop(79, 'slub', out=self.out('f2.png'))
        for pale in (29, 30, 31, 64):
            for src in ('fors', 'fors_reg', 'pair'):
                rc, out, err = self.run_cli('--page', str(pale), '--src', src, '--out', self.out('f3.png'), '--reg-dir', self.regdir)
                self.assertNotEqual(rc, 0, (pale, src))
                self.assertIn('pale leaf', err, (pale, src))
                self.assertIn('no Forstemann plate', err, (pale, src))
                self.assertFalse(os.path.exists(self.out('f3.png')))
        # a pale leaf is fine for the photograph itself
        r = C.crop(29, 'slub', scale=(1, 12), out=self.out('f4.png'))
        self.assertEqual(r.sidecar['label'], 'pale-pdf29')
        self.assertIsNone(r.sidecar['f_number'])

    # ---- default scale: the largest integer-ratio shrink that gets the longest side to <= 1400
    def test_default_scale_rule(self):
        self.assertEqual(C.default_scale(3874, 7649), (1, 6))
        self.assertEqual(C.default_scale(684, 1350), (1, 1))
        self.assertEqual(C.default_scale(1400, 1400), (1, 1))
        self.assertEqual(C.default_scale(1401, 10), (1, 2))
        self.assertEqual(C.default_scale(100, 2800), (1, 2))
        self.assertEqual(C.default_scale(100, 2801), (1, 3))
        r = C.crop(PAGE, 'slub', out=self.out('s_page.png'))
        self.assertEqual((r.sidecar['scale_num'], r.sidecar['scale_den']), (1, 6))
        self.assertEqual(r.sidecar['resample'], 'lanczos')
        self.assertEqual(r.image.size, (646, 1275))
        self.assertLessEqual(max(r.image.size), 1400)
        self.assertEqual(r.sidecar['roi_slub'], [0, 0, 3874, 7649])
        r = C.crop(PAGE, 'wdl', out=self.out('s_wdl.png'))          # whole WDL page is native
        self.assertEqual((r.sidecar['scale_num'], r.sidecar['scale_den']), (1, 1))
        self.assertEqual(r.image.size, (684, 1350))
        self.assertEqual(r.sidecar['resample'], 'none')
        # never enlarge unless asked
        r = C.crop(PAGE, 'slub', roi=(0, 0, 200, 300), out=self.out('s_small.png'))
        self.assertEqual(r.image.size, (200, 300))
        r = C.crop(PAGE, 'slub', roi=(0, 0, 200, 300), scale=(3, 2), out=self.out('s_big.png'))
        self.assertEqual(r.image.size, (300, 450))
        self.assertEqual(r.sidecar['resample'], 'bicubic')
        r = C.crop(PAGE, 'slub', roi=(0, 0, 200, 300), scale=(1, 2), resample='area', out=self.out('s_area.png'))
        self.assertEqual(r.image.size, (100, 150))
        self.assertEqual(r.sidecar['resample'], 'area')

    # ---- fractions of the page
    def test_frac_and_roi_clamp(self):
        r = C.crop(PAGE, 'slub', frac=(250, 100, 750, 400), scale=(1, 4), out=self.out('fr.png'))
        self.assertEqual(r.sidecar['roi_slub'], [969, 765, 2906, 3060])   # round-half-up of 3874/4 etc.
        r = C.crop(PAGE, 'slub', roi=(-50, 7000, 500, 8000), scale=(1, 1), out=self.out('cl.png'))
        self.assertEqual(r.sidecar['roi_slub'], [0, 7000, 500, 7649])
        self.assertEqual(r.sidecar['roi_slub_requested'], [-50, 7000, 500, 8000])
        for kw in (dict(roi=(10, 10, 10, 50)), dict(roi=(5000, 0, 6000, 100)), dict(frac=(0, 0, 1001, 10))):
            with self.assertRaises(C.CropError):
                C.crop(PAGE, 'slub', out=self.out('bad.png'), **kw)
        with self.assertRaises(C.CropError):
            C.crop(PAGE, 'slub', roi=(0, 0, 10, 10), frac=(0, 0, 10, 10), out=self.out('bad.png'))
        rc, out, err = self.run_cli('--page', '24', '--roi', '0', '0', '10', '10', '--frac', '0', '0', '10', '10')
        self.assertNotEqual(rc, 0)

    # ---- the plate crop follows the registration: forward map of the plate box covers the SLUB ROI
    def test_fors_roi_goes_through_registration(self):
        r = C.crop(PAGE, 'fors', roi=ROI, scale=(1, 1), out=self.out('fr_roi.png'), reg_dir=self.regdir)
        x0, y0, x1, y1 = r.sidecar['roi_src_px']
        s, tx, ty = self.s, self.tx, self.ty
        self.assertLessEqual(s * (x0 - 0.5) + tx, ROI[0] - 0.5 + 1e-6)
        self.assertLessEqual(s * (y0 - 0.5) + ty, ROI[1] - 0.5 + 1e-6)
        self.assertGreaterEqual(s * (x1 - 0.5) + tx, ROI[2] - 0.5 - 1e-6)
        self.assertGreaterEqual(s * (y1 - 0.5) + ty, ROI[3] - 0.5 - 1e-6)
        self.assertLessEqual((x1 - x0) * s - (ROI[2] - ROI[0]), 2 * s + 1e-6)   # tight: at most one extra px each side
        # registered plate at the same SLUB ROI shows the same place: warped fixture vs plate pixels
        reg = C.crop(PAGE, 'fors_reg', roi=ROI, scale=(1, 1), out=self.out('fr_reg.png'), reg_dir=self.regdir)
        self.assertEqual(reg.sidecar['registration']['status'], 'OK')
        # whole plate when no ROI is given
        whole = C.crop(PAGE, 'fors', scale=(1, 1), out=self.out('fr_whole.png'))
        self.assertEqual(whole.sidecar['roi_src_px'], [0, 0, self.plate.width, self.plate.height])
        self.assertTrue(np.array_equal(self.read_png(whole.image_path), arr(self.plate)))
        # missing registration is a clear error, not a silent guess
        with self.assertRaises(C.CropError) as ctx:
            C.crop(PAGE, 'fors', roi=ROI, out=self.out('fr_none.png'), reg_dir=os.path.join(self.tmp, 'nowhere'))
        self.assertIn('registration', str(ctx.exception))

    # ---- geometry: mesh round trip
    def test_geometry_mesh_roundtrip(self):
        ys, xs = np.mgrid[0:8, 0:6]
        mesh = {'kind': 'backward_grid_v1', 'x0': 0.0, 'y0': 0.0, 'step': 1000.0, 'nx': 6, 'ny': 8,
                'dx': (3.0 * np.sin(xs / 2.0 + ys / 3.0)).tolist(), 'dy': (4.0 * np.cos(xs / 3.0 - ys / 2.0)).tolist()}
        reg = {'matrix': [[2.2, 0.01, 50.0], [-0.02, 2.19, 70.0]], 'mesh': mesh}
        rng = np.random.RandomState(3)
        pts = np.stack([rng.uniform(0, 1500, 50), rng.uniform(0, 3300, 50)], 1)
        back = G.slub_to_plate(reg, G.plate_to_slub(reg, pts))
        self.assertLess(np.abs(back - pts).max(), 1e-3)
        reg0 = dict(reg, mesh=None)
        back0 = G.slub_to_plate(reg0, G.plate_to_slub(reg0, pts))
        self.assertLess(np.abs(back0 - pts).max(), 1e-9)

    # ---- tile sheet: navigation only, flagged as altering pixels
    def test_tilesheet_is_flagged_and_prints_rois(self):
        p = os.path.join(self.tmp, 'tiles.png')
        rc, out, err = self.run_cli('--page', '24', '--src', 'slub', '--tilesheet', '4x2', '--out', p)
        self.assertEqual(rc, 0, err)
        lines = out.strip().splitlines()
        self.assertEqual(lines[0], p)
        self.assertEqual(lines[1], os.path.splitext(p)[0] + '.json')
        tl = [l for l in lines[2:] if l.startswith('tile ')]
        self.assertEqual(len(tl), 8)
        sc = load_json(lines[1])
        self.assertEqual(sc['transform'], 'tile_grid_v1')
        self.assertTrue(sc['overlay'])
        tiles = sc['tile_grid']['tiles']
        self.assertEqual(len(tiles), 8)
        self.assertEqual(sum((t['roi_slub'][2] - t['roi_slub'][0]) * (t['roi_slub'][3] - t['roi_slub'][1]) for t in tiles),
                         G.FRAME_W * G.FRAME_H)
        for t in tiles:
            self.assertIn('tile %s roi_slub %d %d %d %d' % ((t['label'],) + tuple(t['roi_slub'])), tl)
        # contiguous cover
        xs = sorted(set(t['roi_slub'][0] for t in tiles) | set(t['roi_slub'][2] for t in tiles))
        ys = sorted(set(t['roi_slub'][1] for t in tiles) | set(t['roi_slub'][3] for t in tiles))
        self.assertEqual((xs[0], xs[-1], ys[0], ys[-1]), (0, G.FRAME_W, 0, G.FRAME_H))
        self.assertEqual((len(xs), len(ys)), (3, 5))
        # an ordinary crop says transform none / overlay false
        r = C.crop(PAGE, 'slub', roi=(0, 0, 100, 100), out=self.out('plain.png'))
        self.assertEqual(r.sidecar['transform'], 'none')
        self.assertIs(r.sidecar['overlay'], False)

    # ---- determinism, deterministic default name, no wall-clock fields
    def test_deterministic_name_and_bytes(self):
        old = G.CROP_DIR
        G.CROP_DIR = os.path.join(self.tmp, 'crops_default')
        try:
            r1 = C.crop(PAGE, 'slub', roi=ROI, ticks=True)
            self.assertEqual(os.path.basename(r1.image_path), 'slub_p24_1000_2000_1500_2600_1-1_ticks.png')
            b1 = read_bytes(r1.image_path)
            j1 = read_bytes(r1.sidecar_path)
            r2 = C.crop(PAGE, 'slub', roi=ROI, ticks=True)
            self.assertEqual(r1.image_path, r2.image_path)
            self.assertEqual(b1, read_bytes(r2.image_path))
            self.assertEqual(j1, read_bytes(r2.sidecar_path))
            r3 = C.crop(PAGE, 'wdl', roi=(0, 0, 1000, 2000))
            self.assertTrue(os.path.basename(r3.image_path).startswith('wdl_p24_0_0_1000_2000_1-1'))
            self.assertTrue(os.path.isdir(G.CROP_DIR))
        finally:
            G.CROP_DIR = old
        sc = json.loads(j1)
        for k in ('tool', 'source_path', 'source_sha256', 'source_size', 'roi_slub', 'roi_src_px', 'scale_num',
                  'scale_den', 'resample', 'transform', 'overlay', 'margin_px', 'page', 'src'):
            self.assertIn(k, sc)
        for k in sc:
            self.assertNotIn('time', k.lower())
            self.assertNotIn('date', k.lower())

    # ---- the CLI prints exactly two lines for an ordinary crop
    def test_cli_two_lines(self):
        p = os.path.join(self.tmp, 'cli.png')
        rc, out, err = self.run_cli('--page', '24', '--src', 'slub', '--roi', '1000', '2000', '1500', '2600', '--scale', '1', '1', '--out', p)
        self.assertEqual(rc, 0, err)
        self.assertEqual(out.strip().splitlines(), [p, os.path.splitext(p)[0] + '.json'])
        self.assertTrue(np.array_equal(self.read_png(p), arr(self.slub.crop(ROI))))


if __name__ == '__main__':
    unittest.main(verbosity=2)
