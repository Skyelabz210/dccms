#!/usr/bin/env python3
"""Tests for tools/register_facsimile.py (tool 2).  Run with the isolated interpreter:

    /tmp/claude-0/s/781055622031/scratchpad/venv/bin/python -I research/dresden_cram_visual_decode/tests/test_register.py

Most tests are synthetic (known transforms, known masks) and need no data.  The last class checks the real
outputs of a finished run (registered plates, reg_FNN.json, registration_table.csv) and is skipped until
tools/READY_T1.json exists.
"""
import csv
import json
import os
import subprocess
import sys
import tempfile
import shutil
import unittest

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
TOOLS = os.path.join(os.path.dirname(HERE), 'tools')
sys.path.insert(0, TOOLS)

import numpy as np  # noqa: E402
import cv2  # noqa: E402

import facsimile_geometry as G  # noqa: E402
import register_facsimile as R  # noqa: E402

REGISTER_PY = os.path.join(TOOLS, 'register_facsimile.py')
PLATE_SIZE = (1552, 3332)
TRUE_M = np.array([[2.24, 0.012, 410.0], [-0.010, 2.28, 190.0]])      # plausible plate -> SLUB


def load_json(path):
    with open(path, 'r', encoding='utf-8') as fh:
        return json.load(fh)


def centre_of(M, size):
    pw, ph = size
    return (M[0, 0] * (pw - 1) / 2 + M[0, 1] * (ph - 1) / 2 + M[0, 2], M[1, 0] * (pw - 1) / 2 + M[1, 1] * (ph - 1) / 2 + M[1, 2])


class GeometryHelpers(unittest.TestCase):
    def test_affine_params_recover_construction(self):
        th = np.radians(1.5)
        M = np.array([[2.2 * np.cos(th), -2.3 * np.sin(th), 5.0], [2.2 * np.sin(th), 2.3 * np.cos(th), 7.0]])
        sx, sy, rot, shear, det = R.affine_params(M)
        self.assertAlmostEqual(float(sx), 2.2, places=9)
        self.assertAlmostEqual(float(sy), 2.3, places=9)
        self.assertAlmostEqual(float(rot), 1.5, places=9)
        self.assertAlmostEqual(float(shear), 0.0, places=7)
        self.assertGreater(float(det), 0)

    def test_plausibility_bounds(self):
        self.assertTrue(R.plausible_batch(TRUE_M[None], PLATE_SIZE)[0])
        self.assertTrue(R.plausible_batch(R.prior_matrix(PLATE_SIZE)[None], PLATE_SIZE)[0])
        bad = {
            'scale too small': TRUE_M * np.array([[0.8, 0.8, 1], [0.8, 0.8, 1]]),
            'scale too large': TRUE_M * np.array([[1.2, 1.2, 1], [1.2, 1.2, 1]]),
            'rotated 10 deg': np.array([[2.2 * np.cos(np.radians(10)), -2.2 * np.sin(np.radians(10)), 600.0],
                                        [2.2 * np.sin(np.radians(10)), 2.2 * np.cos(np.radians(10)), 400.0]]),
            'mirrored': np.array([[-2.24, 0.0, 4000.0], [0.0, 2.28, 190.0]]),
            'plate far off the frame centre': np.array([[2.24, 0.0, -2500.0], [0.0, 2.28, 190.0]]),
        }
        for name, M in bad.items():
            self.assertFalse(R.plausible_batch(np.asarray(M)[None], PLATE_SIZE)[0], name)

    def test_prior_matrix_centres_the_plate(self):
        M = R.prior_matrix(PLATE_SIZE)
        cx, cy = centre_of(M, PLATE_SIZE)
        self.assertAlmostEqual(cx, R.PARAMS['ransac']['prior']['cx'], places=6)
        self.assertAlmostEqual(cy, R.PARAMS['ransac']['prior']['cy'], places=6)

    def test_control_partner_and_page_key(self):
        self.assertEqual(R.control_f(1), 2)
        self.assertEqual(R.control_f(73), 74)
        self.assertEqual(R.control_f(74), 73)
        f2p = R.f_to_pdf()
        self.assertEqual(len(f2p), 74)
        # the next plate page skips the unnumbered pale leaves: F28 -> F29 is pdf 32, F60 -> F61 is pdf 65
        self.assertEqual((f2p[28], f2p[29]), (28, 32))
        self.assertEqual((f2p[60], f2p[61]), (63, 65))
        self.assertEqual(f2p[74], 78)
        for pdf in G.PALE_PAGES:
            self.assertNotIn(pdf, f2p.values())


class LandmarkSolver(unittest.TestCase):
    def test_three_landmarks_are_exact(self):
        plate = np.array([[100.0, 200.0], [1400.0, 300.0], [700.0, 3000.0]])
        slub = plate @ TRUE_M[:, :2].T + TRUE_M[:, 2]
        M, resid = R.fit_affine_from_landmarks(slub, plate)
        self.assertTrue(np.allclose(M, TRUE_M, atol=1e-9))
        self.assertLess(float(resid.max()), 1e-6)

    def test_least_squares_with_noise(self):
        rng = np.random.default_rng(3)
        plate = rng.uniform([50, 50], [1500, 3200], size=(12, 2))
        slub = plate @ TRUE_M[:, :2].T + TRUE_M[:, 2] + rng.normal(0, 1.0, size=(12, 2))
        M, resid = R.fit_affine_from_landmarks(slub, plate)
        self.assertLess(np.abs(M[:, :2] - TRUE_M[:, :2]).max(), 2e-3)
        self.assertLess(float(np.sqrt((resid ** 2).mean())), 2.0)

    def test_degenerate_inputs_fail_clearly(self):
        with self.assertRaises(G.GeometryError):
            R.fit_affine_from_landmarks([[1, 1], [2, 2]], [[1, 1], [2, 2]])
        line = np.array([[0.0, 0.0], [10.0, 10.0], [20.0, 20.0]])
        with self.assertRaises(G.GeometryError):
            R.fit_affine_from_landmarks(line * 2, line)


class RansacTests(unittest.TestCase):
    def make_matches(self, n=400, outlier_frac=0.4, seed=1):
        rng = np.random.default_rng(seed)
        pa = rng.uniform([30, 30], [PLATE_SIZE[0] - 30, PLATE_SIZE[1] - 30], size=(n, 2))
        pb = pa @ TRUE_M[:, :2].T + TRUE_M[:, 2] + rng.normal(0, 1.5, size=(n, 2))
        bad = rng.random(n) < outlier_frac
        pb[bad] = rng.uniform([0, 0], [R.W, R.H], size=(int(bad.sum()), 2))
        return pa, pb, bad

    def test_recovers_truth_among_outliers(self):
        pa, pb, bad = self.make_matches()
        M, info = R.constrained_ransac(pa, pb, PLATE_SIZE, np.random.default_rng(0))
        self.assertIsNotNone(M)
        self.assertLess(np.abs(M[:, :2] - TRUE_M[:, :2]).max(), 5e-4)
        corners = np.array([[0, 0], [PLATE_SIZE[0] - 1, 0], [0, PLATE_SIZE[1] - 1], [PLATE_SIZE[0] - 1, PLATE_SIZE[1] - 1]], float)
        err = np.hypot(*((corners @ M[:, :2].T + M[:, 2]) - (corners @ TRUE_M[:, :2].T + TRUE_M[:, 2])).T)
        self.assertLess(float(err.max()), 1.0, 'plate corners land within 1 SLUB px of the truth (noise sigma 1.5 px)')
        self.assertGreaterEqual(info['ransac_inliers'], int((~bad).sum() * 0.95))

    def test_pure_outliers_give_no_plausible_consensus(self):
        rng = np.random.default_rng(5)
        pa = rng.uniform([30, 30], [1500, 3300], size=(300, 2))
        pb = rng.uniform([0, 0], [R.W, R.H], size=(300, 2))
        M, info = R.constrained_ransac(pa, pb, PLATE_SIZE, np.random.default_rng(0))
        n_in = 0 if M is None else info.get('ransac_inliers', 0)
        self.assertLess(n_in, R.PARAMS['ransac']['min_model_inliers'] + 12)

    def test_implausible_truth_is_refused(self):
        rng = np.random.default_rng(7)
        pa = rng.uniform([30, 30], [1500, 3300], size=(300, 2))
        far = np.array([[2.24, 0.0, -3000.0], [0.0, 2.28, 190.0]])      # perfect but physically implausible (off-frame)
        pb = pa @ far[:, :2].T + far[:, 2]
        M, info = R.constrained_ransac(pa, pb, PLATE_SIZE, np.random.default_rng(0))
        self.assertTrue(M is None or info.get('ransac_inliers', 0) < 20)

    def test_deterministic_for_a_seed(self):
        pa, pb, _ = self.make_matches(n=200, seed=11)
        a, _ = R.constrained_ransac(pa, pb, PLATE_SIZE, np.random.default_rng(42))
        b, _ = R.constrained_ransac(pa, pb, PLATE_SIZE, np.random.default_rng(42))
        self.assertTrue(np.array_equal(a, b))

    def test_match_stats_definition(self):
        pa = np.array([[0.0, 0.0], [100.0, 0.0], [0.0, 100.0], [50.0, 50.0]])
        reg = {'matrix': [[2.0, 0.0, 10.0], [0.0, 2.0, 20.0]], 'mesh': None}
        pb = pa * 2 + [10.0, 20.0]
        pb = pb + np.array([[3.0, 4.0], [0.0, 0.0], [0.0, 0.0], [300.0, 0.0]])     # residuals 5, 0, 0, 300
        st = R.match_stats(reg, pa, pb)
        self.assertEqual(st['inliers'], 3)                        # the 300 px match is beyond tau = 20
        self.assertAlmostEqual(st['rms'], float(np.sqrt((25.0 + 0 + 0) / 3.0)), places=9)


class SiftEndToEnd(unittest.TestCase):
    def test_synthetic_pair_is_registered(self):
        rng = np.random.default_rng(2)
        pw, ph = 800, 1700
        base = np.full((ph, pw), 235, np.uint8)
        for _ in range(450):                                   # marks of random size, orientation and darkness
            c = (int(rng.integers(20, pw - 20)), int(rng.integers(20, ph - 20)))
            ax = (int(rng.integers(4, 26)), int(rng.integers(4, 26)))
            cv2.ellipse(base, c, ax, float(rng.uniform(0, 180)), 0, 360, int(rng.integers(20, 120)), int(rng.integers(-1, 6)))
        base = cv2.GaussianBlur(base, (0, 0), 1.2)
        s = 2.25
        M = np.array([[s, 0.008, 1900 - s * (pw - 1) / 2 - 0.008 * (ph - 1) / 2], [-0.006, s, 3700 - s * (ph - 1) / 2 + 0.006 * (pw - 1) / 2]])
        photo = cv2.warpAffine(base, M, (3300, 6400), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_CONSTANT, borderValue=235)
        ptsA, dA = R.compute_sift(base, 1.0)
        ptsB, dB = R.compute_sift(photo, R.PARAMS['sift']['photo_downscale'])
        ia, ib = R.match_features(dA, dB)
        self.assertGreater(len(ia), 100)
        Mh, info = R.constrained_ransac(ptsA[ia].astype(float), ptsB[ib].astype(float), (pw, ph), np.random.default_rng(0))
        self.assertIsNotNone(Mh)
        self.assertGreater(info['ransac_inliers'], 80)
        corners = np.array([[0, 0], [pw - 1, 0], [0, ph - 1], [pw - 1, ph - 1]], float)
        err = np.hypot(*((corners @ Mh[:, :2].T + Mh[:, 2]) - (corners @ M[:, :2].T + M[:, 2])).T)
        self.assertLess(float(err.max()), 2.0, 'recovered corner positions within 2 SLUB px of truth')


class MeshSemantics(unittest.TestCase):
    def test_constant_flow_matches_definition(self):
        step, nx, ny = R.grid_geometry()
        g = np.zeros((ny, nx, 2))
        g[..., 0], g[..., 1] = 7.0, -3.0
        M = TRUE_M
        mesh = R.mesh_from_flow(g, M)
        reg = {'matrix': M.tolist(), 'mesh': mesh}
        S = np.array([[100.0, 200.0], [1900.0, 3800.0], [3500.0, 7000.0]])
        got = G.slub_to_plate(reg, S)
        want = G.apply_affine(G.invert_affine(M), S + np.array([7.0, -3.0]))     # photo(S) ~ warped_plate(S + g)
        self.assertLess(float(np.abs(got - want).max()), 1e-3)
        back = G.plate_to_slub(reg, got)
        self.assertLess(float(np.abs(back - S).max()), 1e-3)

    def test_warp_with_constant_flow_shifts_the_affine_warp(self):
        rng = np.random.default_rng(9)
        plate = cv2.GaussianBlur(rng.integers(0, 255, size=(260, 140, 3)).astype(np.uint8), (0, 0), 2.0)
        M = np.array([[2.2, 0.0, 1700.0], [0.0, 2.3, 3300.0]])
        step, nx, ny = R.grid_geometry()
        g = np.zeros((ny, nx, 2))
        g[..., 0] = 6.0
        reg_plain = {'matrix': M.tolist(), 'mesh': None}
        reg_mesh = {'matrix': M.tolist(), 'mesh': R.mesh_from_flow(g, M)}
        a = R.warp_plate(plate, reg_plain)
        b = R.warp_plate(plate, reg_mesh)
        self.assertEqual(a.shape, (R.H, R.W, 3))
        y0, y1, x0, x1 = 3400, 3700, 1750, 1950
        # result_mesh(S) = affine_warp(S + g): the mesh image equals the affine image sampled 6 px to the right
        self.assertLess(float(np.abs(b[y0:y1, x0:x1].astype(float) - a[y0:y1, x0 + 6:x1 + 6].astype(float)).mean()), 1.5)
        self.assertTrue((a[:50, :50] == 255).all(), 'outside the plate the image is white')


class OverlapMeasure(unittest.TestCase):
    @staticmethod
    def synthetic_page():
        img = np.full((R.H, R.W), 205, np.uint8)
        for k in range(12):                                    # dark strokes ~10 px wide inside a 900 x 1400 window
            x = 1200 + 70 * k
            cv2.line(img, (x, 3000 + 40 * (k % 3)), (x + 40, 3900 + 30 * (k % 4)), 25, 10)
        cv2.line(img, (1150, 3500), (2200, 3520), 25, 10)
        return img

    def test_identical_images_overlap_fully_and_shift_destroys_it(self):
        photo = self.synthetic_page()
        fill = R.ink_mask(photo)
        self.assertGreater(int(fill.sum()), 5000)
        skel = R.thin(fill)
        interior = np.zeros((R.H, R.W), bool)
        interior[2900:4100, 1100:2300] = True
        same = R.overlap_scores(fill, skel, photo, interior)
        self.assertGreater(same['iou'], 0.98)
        self.assertGreater(same['fill_iou'], 0.98)
        moved = np.roll(photo, 25, axis=1)                     # 25 px shift >> 7 px ribbons
        sh = R.overlap_scores(fill, skel, moved, interior)
        self.assertLess(sh['iou'], 0.25)
        small = np.roll(photo, 2, axis=1)                      # 2 px shift stays inside the 3 px dilation
        self.assertGreater(R.overlap_scores(fill, skel, small, interior)['iou'], 0.55)

    def test_blank_plate_has_zero_overlap(self):
        photo = self.synthetic_page()
        fill = R.ink_mask(photo)
        skel = R.thin(fill)
        interior = np.zeros((R.H, R.W), bool)
        interior[2900:4100, 1100:2300] = True
        blank = np.full((R.H, R.W), 255, np.uint8)
        self.assertEqual(R.overlap_scores(fill, skel, blank, interior)['iou'], 0.0)

    def test_empty_interior_is_handled(self):
        photo = self.synthetic_page()
        fill = R.ink_mask(photo)
        res = R.overlap_scores(fill, fill, photo, np.zeros((R.H, R.W), bool))
        self.assertEqual(res['iou'], 0.0)
        self.assertEqual(res['interior_px'], 0)

    def test_inset_polygon_follows_the_registration(self):
        reg = {'matrix': R.prior_matrix(PLATE_SIZE).tolist(), 'mesh': None}
        poly = R.inset_polygon(reg, PLATE_SIZE)
        m = R.polygon_mask(poly)
        a, b, c, d = R.PARAMS['ink']['inset']
        expect = (c - a) * (d - b) * PLATE_SIZE[0] * PLATE_SIZE[1] * R.PARAMS['ransac']['prior']['sx'] * R.PARAMS['ransac']['prior']['sy']
        self.assertLess(abs(int(m.sum()) - expect) / expect, 0.01)


class StatusLogic(unittest.TestCase):
    def test_ok_needs_features_and_overlap(self):
        self.assertEqual(R.decide_status(120, 4.0, 0.30, 0.05, 0.08)[0], 'OK')              # ratio 3.75
        st, ratio, why = R.decide_status(120, 4.0, 0.20, 0.05, 0.08)                      # ratio 2.5
        self.assertEqual(st, 'WEAK')
        self.assertAlmostEqual(ratio, 2.5)
        self.assertTrue(any('overlap ratio' in w for w in why))
        self.assertEqual(R.decide_status(30, 4.0, 0.30, 0.05, 0.08)[0], 'WEAK')            # too few inliers for OK, enough for WEAK
        self.assertEqual(R.decide_status(120, 19.0, 0.30, 0.05, 0.08)[0], 'WEAK')          # rms above 15 but below 30
        self.assertEqual(R.decide_status(10, 4.0, 0.30, 0.05, 0.08)[0], 'MANUAL_NEEDED')
        self.assertEqual(R.decide_status(120, 45.0, 0.30, 0.05, 0.08)[0], 'MANUAL_NEEDED')
        self.assertEqual(R.decide_status(120, None, 0.30, 0.05, 0.08)[0], 'MANUAL_NEEDED')
        self.assertEqual(R.decide_status(120, 4.0, 0.03, 0.05, 0.02)[0], 'MANUAL_NEEDED')    # ratio 1.5 and not better than the stretch
        self.assertEqual(R.decide_status(120, 4.0, 0.06, 0.05, 0.02)[0], 'OK')                # ratio exactly 3.0 passes (>=)

    def test_zero_control_gives_infinite_ratio(self):
        st, ratio, _ = R.decide_status(200, 3.0, 0.2, 0.05, 0.0)
        self.assertEqual(st, 'OK')
        self.assertEqual(ratio, float('inf'))

    def test_missing_control_blocks_ok(self):
        st, ratio, _ = R.decide_status(200, 3.0, 0.2, 0.05, None)
        self.assertIsNone(ratio)
        self.assertNotEqual(st, 'OK')


class CliErrors(unittest.TestCase):
    def run_cli(self, *args):
        env = dict(os.environ)
        return subprocess.run([sys.executable, '-I', REGISTER_PY] + list(args), capture_output=True, text=True, env=env, timeout=120)

    def test_pale_leaf_is_refused(self):
        r = self.run_cli('--pages', '29', '--out-dir', tempfile.gettempdir() + '/_reg_cli_unused')
        self.assertEqual(r.returncode, 2)
        self.assertIn('pale leaf', r.stderr)

    def test_bad_page_and_missing_pages(self):
        r = self.run_cli('--pages', '99', '--out-dir', tempfile.gettempdir() + '/_reg_cli_unused')
        self.assertEqual(r.returncode, 2)
        self.assertIn('bad page', r.stderr)
        r = self.run_cli('--out-dir', tempfile.gettempdir() + '/_reg_cli_unused')
        self.assertEqual(r.returncode, 2)
        self.assertIn('--pages', r.stderr)

    def test_manual_needs_three_landmarks(self):
        r = self.run_cli('--manual', '--pages', '24', '--landmark', '1', '2', '3', '4', '--landmark', '5', '6', '7', '8',
                         '--out-dir', tempfile.gettempdir() + '/_reg_cli_unused')
        self.assertEqual(r.returncode, 2)
        self.assertIn('3', r.stderr)


class RealOutputs(unittest.TestCase):
    """Checks on a finished run; skipped until tools/READY_T1.json exists."""

    @classmethod
    def setUpClass(cls):
        cls.ready = os.path.join(TOOLS, 'READY_T1.json')
        if not os.path.exists(cls.ready):
            raise unittest.SkipTest('no READY_T1.json yet: run register_facsimile.py --all first')
        cls.ready_data = load_json(cls.ready)

    def test_every_plate_page_has_image_and_record(self):
        allowed = {'OK', 'WEAK', 'MANUAL_NEEDED'}
        counts = 0
        for pdf in G.plate_pages():
            f = G.get_page(pdf)['f_number']
            paths = G.reg_paths(f)
            self.assertTrue(os.path.exists(paths['image']), paths['image'])
            rec = load_json(paths['json'])
            self.assertEqual((rec['F'], rec['page_pdf']), (f, pdf))
            self.assertIn(rec['status'], allowed)
            M = np.asarray(rec['matrix'])
            self.assertEqual(M.shape, (2, 3))
            self.assertEqual(rec['plate_sha256'], G.sha256_file(rec['plate_path']))
            self.assertEqual(rec['registered_sha256'], G.sha256_file(paths['image']))
            for key in ('method', 'inliers', 'rms_residual_slub_px', 'ink_overlap', 'params', 'mesh_used'):
                self.assertIn(key, rec)
            counts += 1
        self.assertEqual(counts, 74)

    def test_csv_matches_records(self):
        with open(os.path.join(TOOLS, 'registration_table.csv'), newline='', encoding='utf-8') as fh:
            rows = list(csv.DictReader(fh))
        self.assertEqual(len(rows), 74)
        by_pdf = {int(r['pdf']): r for r in rows}
        for pdf in G.plate_pages():
            f = G.get_page(pdf)['f_number']
            rec = load_json(G.reg_paths(f)['json'])
            self.assertEqual(by_pdf[pdf]['status'], rec['status'])
            self.assertEqual(int(by_pdf[pdf]['inliers']), rec['inliers'])

    def test_ready_file_is_consistent(self):
        n_ok = 0
        manual = []
        for pdf in G.plate_pages():
            f = G.get_page(pdf)['f_number']
            st = load_json(G.reg_paths(f)['json'])['status']
            n_ok += st == 'OK'
            if st == 'MANUAL_NEEDED':
                manual.append(f)
        self.assertEqual(self.ready_data['ok_pages'], n_ok)
        self.assertEqual(sorted(self.ready_data['manual_pages']), sorted(manual))

    def test_registered_image_geometry_and_manual_roundtrip(self):
        f = 24
        rec = load_json(G.reg_paths(f)['json'])
        from PIL import Image
        with Image.open(G.reg_paths(f)['image']) as im:
            self.assertEqual(im.size, (G.FRAME_W, G.FRAME_H))
        # the plate centre lands where the matrix says it should: fed back as landmarks the solver returns the matrix
        M = np.asarray(rec['matrix'])
        plate = np.array([[200.0, 300.0], [1300.0, 400.0], [300.0, 3000.0], [1200.0, 3100.0]])
        slub = plate @ M[:, :2].T + M[:, 2]
        M2, resid = R.fit_affine_from_landmarks(slub, plate)
        self.assertTrue(np.allclose(M, M2, atol=1e-8))
        tmp = tempfile.mkdtemp(prefix='reg_manual_test_')
        try:
            lm = []
            for (sx, sy), (px, py) in zip(slub, plate):
                lm += ['--landmark', repr(sx), repr(sy), repr(px), repr(py)]
            r = subprocess.run([sys.executable, '-I', REGISTER_PY, '--manual', '--pages', '24', '--out-dir', tmp] + lm,
                               capture_output=True, text=True, timeout=600)
            self.assertEqual(r.returncode, 0, r.stderr)
            out = load_json(G.reg_paths(f, tmp)['json'])
            self.assertEqual(out['method'], 'manual_landmarks')
            self.assertTrue(np.allclose(np.asarray(out['matrix']), M, atol=1e-6))
            self.assertLess(out['rms_residual_slub_px'], 1e-6)
        finally:
            shutil.rmtree(tmp, ignore_errors=True)


if __name__ == '__main__':
    unittest.main(verbosity=2)
