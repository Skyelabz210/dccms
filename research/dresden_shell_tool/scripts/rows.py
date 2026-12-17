"""Print the recorded dot/bar groups of one page (Tests A-I) as rows, native coordinates, for reading place-value columns."""
import csv, sys
p = sys.argv[1]; band = int(sys.argv[2]) if len(sys.argv) > 2 else 16
g = [x for x in csv.DictReader(open('/mnt/project-files/dresden_tests_A_I/dotbar_groups.csv')) if x['pdf_page'] == p]
pts = [(int(x['x'])*684//1774, int(x['y'])*684//1774, 'S' if x['shell'] == '1' else x['value'], x['ink'][0]) for x in g]
pts.sort(key=lambda t: (t[1]//band, t[0])); row = None
for q in pts:
    if row != q[1]//band: print(); row = q[1]//band; print(f'y~{q[1]:4d}:', end=' ')
    print(f'{q[0]}:{q[2]}{q[3]}', end='  ')
print()
