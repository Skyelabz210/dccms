import os, sys, time, types, json
REPO = os.environ.get('TOTO_REPO', '/home/user/skyelabz210/theory-of-the-one')
ct = types.ModuleType('cram_instance_contract')
exec(compile(open(os.path.join(REPO, 'AGENTS.md'), encoding='utf-8').read(), 'AGENTS.md', 'exec'), ct.__dict__)
cfg = ct.Config(sisters=(34, 57, 115, 203, 341, 481, 584), extension=(17, 19))
t0 = time.time()
rep = ct.run_controls(cfg)
print(json.dumps(rep))
print('seconds', int(time.time() - t0))
