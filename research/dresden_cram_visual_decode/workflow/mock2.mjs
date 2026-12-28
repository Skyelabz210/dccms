
const scenario = process.env.SCEN || 'A'
const calls = []
const logs = []
const phase = () => {}
const log = m => logs.push(m)
const counts = {}
let dead = false           // scenario D: after the first failure the platform refuses everything
let args = undefined
if (scenario === 'F') {
  args = {lanes: [{id: 'S5V', dir: 's5_pdf49-63/streamV', chunks: [
    {k: 1, pages: [49], todo: [], page_states: {'49': 'done'}, audit_done: true, done: true},
    {k: 2, pages: [50], todo: [50], page_states: {'50': 'partial'}, audit_done: true, done: false},
    {k: 3, pages: [51], todo: [51], page_states: {'51': 'none'}, audit_done: false, done: false}]}]}
}
const agent = async (prompt, opts) => {
  calls.push({prompt, opts})
  const label = opts.label
  if (opts.phase === 'Probe') return dead ? null : {ok: true}
  if (dead) return null
  counts[label] = (counts[label] || 0) + 1
  const m = /agent (\S+): chunk (\d+)/.exec(prompt)
  const lane = opts.phase
  const chunk = +m[2]
  const todo = /Your pages: [^\n]*?\(to finish: ([^)]*)\)\./.exec(prompt)
  const src = todo ? todo[1] : /Your pages: ([^\n]*)\./.exec(prompt)[1]
  const pages = src.match(/pdf (\d+)/g).map(s => +s.slice(4))
  if (scenario === 'C' && lane === 'S3' && chunk === 2 && !counts['c_seen']) { counts['c_seen'] = 1; return null }
  if (scenario === 'D' && lane === 'S2' && chunk === 2) { dead = true; return null }
  if (scenario === 'E' && lane === 'S6B' && chunk === 1) return {lane, chunk, pages_done: [], pages_partial: [], gate: 'BLOCKED: contract gate', findings: [], cram_checks: [], audit: {}, tensions: [], tests: [], files: [], tool_issues: [], not_done: []}
  let done = pages, partial = []
  if (scenario === 'B' && lane === 'S1' && chunk === 1 && pages.length === 2) { done = [pages[0]]; partial = [pages[1]] }
  return {lane, chunk, pages_done: done, pages_partial: partial, gate: 'gate PASS', findings: [{page: pages[0], label: 'OBSERVED', text: 'x'}],
    cram_checks: [{page: pages[0], chain: 'C1', links: 4, coef_ok: 3, sign_ok: 3, joint_ok: 3}],
    audit: chunk === 1 ? {asked: 0, agreed: 0, disagreed: []} : {asked: 8, agreed: 7, disagreed: ['c1']},
    tensions: [], tests: [], files: [], tool_issues: [], not_done: []}
}
const parallel = async thunks => Promise.all(thunks.map(t => t().catch(e => { logs.push('THUNK THREW ' + e.message); return null })))
const result = await (async () => {
const meta = {
  name: 'dresden-decode-relays',
  description: 'Eight relays (the six sections; S5 and S6 each split in two) read the Dresden Codex photographs in tandem: a fresh reader per chunk, blind read first, CRAM rule tests with exact chance, an audit of the previous chunk before each new one. The plan comes from disk state (args), so a relaunch after any interruption continues where the files stop.',
  whenToUse: 'After the shared toolchain (crop, kit, pagelog) is ready, to transcribe the 78 pages by section lanes; relaunch with a fresh lane_state.py plan to resume.',
  phases: [
    { title: 'S1', detail: 'pdf 1-12' },
    { title: 'S2', detail: 'pdf 13-23' },
    { title: 'S3', detail: 'pdf 24-35' },
    { title: 'S4', detail: 'pdf 36-48' },
    { title: 'S5V', detail: 'pdf 49-53 Venus' },
    { title: 'S5E', detail: 'pdf 54-63 eclipse' },
    { title: 'S6A', detail: 'pdf 64-73' },
    { title: 'S6B', detail: 'pdf 74-78' },
    { title: 'Probe', detail: 'platform check after a failed agent' },
  ],
}

const R = '/home/user/dccms/research/dresden_cram_visual_decode'
const SP = '/tmp/claude-0/s/781055622031/scratchpad'
const RESEARCH = '/home/user/dccms/research'

// Fallback plan (same as R/briefs/plan.json) when no args are given: everything is todo.
const DEFAULT_CHUNKS = {
  S1: ['s1_pdf01-12', [[1, 2], [3, 4], [5, 6], [7, 8], [9, 10], [11, 12]]],
  S2: ['s2_pdf13-23', [[13, 14], [15, 16], [17, 18], [19, 20], [21, 22], [23]]],
  S3: ['s3_pdf24-35', [[24], [25, 26], [27, 28], [29, 30, 31], [32, 33], [34, 35]]],
  S4: ['s4_pdf36-48', [[36, 37], [38, 39], [40, 41], [42, 43], [44, 45], [46, 47], [48]]],
  S5V: ['s5_pdf49-63/streamV', [[49], [50], [51], [52], [53]]],
  S5E: ['s5_pdf49-63/streamE', [[54, 55], [56, 57], [58, 59], [60, 61], [62, 63]]],
  S6A: ['s6_pdf64-78/streamA', [[64, 65], [66, 67], [68, 69], [70, 71], [72, 73]]],
  S6B: ['s6_pdf64-78/streamB', [[74], [75], [76], [77], [78]]],
}
function defaultPlan() {
  return Object.keys(DEFAULT_CHUNKS).map(id => ({
    id,
    dir: DEFAULT_CHUNKS[id][0],
    chunks: DEFAULT_CHUNKS[id][1].map((pages, i) => ({
      k: i + 1, pages, todo: pages.slice(), audit_done: i === 0, done: false,
      page_states: Object.fromEntries(pages.map(p => [String(p), 'none'])),
    })),
  }))
}
const PLAN = (args && args.lanes && args.lanes.length) ? args.lanes : defaultPlan()

const RETURN = {
  type: 'object',
  properties: {
    lane: { type: 'string' },
    chunk: { type: 'integer' },
    pages_done: { type: 'array', items: { type: 'integer' } },
    pages_partial: { type: 'array', items: { type: 'integer' } },
    gate: { type: 'string' },
    findings: {
      type: 'array',
      items: {
        type: 'object',
        properties: {
          page: { type: 'integer' },
          label: { type: 'string', enum: ['OBSERVED', 'MEASURED', 'ARITHMETIC', 'HYPOTHESIS_ACTIVE', 'SPECULATIVE', 'REJECTED_BY_GATE'] },
          text: { type: 'string' },
        },
        required: ['page', 'label', 'text'],
      },
    },
    cram_checks: {
      type: 'array',
      items: {
        type: 'object',
        properties: {
          page: { type: 'integer' },
          chain: { type: 'string' },
          links: { type: 'integer' },
          coef_ok: { type: 'integer' },
          sign_ok: { type: 'integer' },
          joint_ok: { type: 'integer' },
          exact_tail_joint: { type: 'string' },
        },
        required: ['page', 'chain'],
      },
    },
    numbers: { type: 'array', items: { type: 'object' } },
    audit: {
      type: 'object',
      properties: {
        asked: { type: 'integer' },
        agreed: { type: 'integer' },
        disagreed: { type: 'array', items: { type: 'string' } },
      },
    },
    conflicts: { type: 'array', items: { type: 'object' } },
    tensions: { type: 'array', items: { type: 'string' } },
    tests: { type: 'array', items: { type: 'string' } },
    files: { type: 'array', items: { type: 'string' } },
    tool_issues: { type: 'array', items: { type: 'string' } },
    not_done: { type: 'array', items: { type: 'string' } },
  },
  required: ['lane', 'chunk', 'pages_done', 'pages_partial', 'gate', 'findings', 'cram_checks', 'audit', 'tensions', 'tests', 'files', 'tool_issues', 'not_done'],
}

function label(p) {
  if (p === 29 || p === 30 || p === 31 || p === 64) return 'unnumbered pale leaf'
  if (p <= 28) return 'F' + p
  if (p <= 63) return 'F' + (p - 3)
  return 'F' + (p - 4)
}

function chunkPrompt(lane, chunk, n, remaining, attempt) {
  const k = chunk.k
  const dir = R + '/sections/' + lane.dir
  const agentId = lane.id + '-c' + k
  const allPages = chunk.pages.map(p => 'pdf ' + p + ' [' + label(p) + ']').join(', ')
  const states = chunk.page_states || {}
  const resumed = attempt > 1 || remaining.length < chunk.pages.length || chunk.pages.some(p => (states[String(p)] || 'none') !== 'none')
  const todoText = remaining.map(p => 'pdf ' + p + ' [' + label(p) + ']' + (attempt === 1 && states[String(p)] && states[String(p)] !== 'none' ? ' (record state: ' + states[String(p)] + ')' : '')).join(', ')
  let audit
  if (k === 1) {
    audit = 'This is the first chunk of the lane, so there is no audit.'
  } else if (chunk.audit_done || attempt > 1) {
    audit = `The audit for this chunk is done or was started by an earlier agent of this chunk: look at ${dir}/audit/ (audit_chunk_${k}_result.json). If the result file exists, skip the audit and say so; if only audit_chunk_${k}_select.json or audit_chunk_${k}.json exists, finish the audit (answer from your own crops, then run compare).`
  } else {
    audit = `This is chunk ${k}, so before you read any new page you run the audit on the previous chunk (PROTOCOL section 10): \`python3 -I ${R}/tools/audit.py select --lane ${dir} --chunk ${k}\`, read the 8 cells blind from your own crops, write ${dir}/audit/audit_chunk_${k}.json, run \`audit.py compare --lane ${dir} --chunk ${k}\`, report the agreement. Do not open the previous chunk's page JSON or reports before you have answered the audit.`
  }
  const resume = resumed
    ? `\n\nRESUME: this chunk was started before (an earlier agent stopped, or the run was interrupted). Your pages still to finish: ${todoText}. Look in ${dir}/pages/ at your pages' records (state survey, read, partial, or done with the .md report missing) and in ${dir}/lane_notes.md and ${dir}/chunk_returns/. PageLog reloads an existing record: its zones, cells and their blind reads stay and cannot change; continue from the first unfinished step (a finished survey means go on to reads; every cell already logged is kept; a record already finalized 'done' whose pdf_NN.md is missing needs only the report). A read already on disk stays blind-first: do not open the expectation file for a page until its blind read is complete. chunk_returns/chunk_${k}.json may exist from the earlier agent: read it, and write your final file as the merged result (union of pages_done, pages_partial, findings, cram_checks, numbers, tests, files, tension and not_done lists; your audit block replaces an empty one).`
    : ''
  return `You are agent ${agentId}: chunk ${k} of ${n} in lane ${lane.id} of a systematic, CRAM-informed visual decode of the Dresden Codex photographs. Your pages: ${allPages}${resumed ? ' (to finish: ' + todoText + ')' : ''}.

READ FIRST, completely, in this order:
1. ${R}/PROTOCOL.md (the binding rules and the reading procedure R0 to R7; sections 1, 4, 5, 6 and 12 are the ones agents most often get wrong)
2. ${R}/tools/README_tools.md, ${R}/tools/README_pagelog.md, ${R}/tools/README_kit.md (tool syntax; they win over PROTOCOL where they differ)
3. ${R}/briefs/${lane.id}.md (your lane brief: pages, register types to look for, targets, caps)
4. ${dir}/lane_notes.md (carry-forward from earlier agents of your lane)

DO NOT open ${R}/briefs/${lane.id}_expect.md, ${R}/prior_session/, the prior-reading fields of ${R}/page_key.csv and ${R}/page_key.json (paths and hashes there are fine), or anything under ${RESEARCH}/ other than ${R} itself (that is: dresden_theory_of_one_reading with READING.md and per_page_reading.csv, dresden_codex_pieces with chain_items.csv, dresden_shell_tool with its sweep files and notes, dresden_monuments_registers with codex_values.csv, dresden_color_lanes, dresden_hcrm) for a page until that page's blind read is complete and saved (PROTOCOL step R4). The point of this pass is an independent reading; reference material is for comparison afterwards.

Your lane directory: ${dir} (pages/, audit/, chunk_returns/, scripts/ exist and are yours; lane_notes.md is shared with the lane: append a section headed "## ${agentId}"). Your agent id for PageLog: "${agentId}". Chunk index K = ${k}. Scratch space: ${SP}/work/${lane.id}/ (create it). Python for anything that reads images: ${SP}/venv/bin/python with -I. Python for the kit and pagelog: python3 -I.

R0, first: run the gate (\`k.run_gate()\` from ${R}/tools/dresden_kit.py) and print its output verbatim; if any of the four contract controls fails, stop and return "BLOCKED: contract gate" with the output. ${audit}

Then, for each of your pages (${remaining.map(p => 'pdf ' + p).join(', ')}) in order, do R1 to R7 of PROTOCOL section 4: survey zones, blind read from the photograph only (numerals first, then signs; count twice; log each cell with PageLog as you go, save after every zone), rule run (chain_check and sum_check, lanes separate, verbatim output into the page report), independent re-look and reference comparison (only now open ${R}/briefs/${lane.id}_expect.md and the reference files), pictures and counts, edge fill only where the edge table flags an edge and the registered plate has ink, write-up. After every page write both ${dir}/pages/pdf_NN.json (PageLog.finalize) and ${dir}/pages/pdf_NN.md and append to lane_notes.md.

Rules that matter most: (a) integers only on CRAM paths, none of Garner, mixed radix, DynCRT, Fermat inverse, a stored K, an epoch counter; (b) nothing is filled so that a chain passes: unreadable means UNREADABLE or NO_READ(pale); an INFERRED value never overwrites a read; (c) pale, white and smudged-looking areas of a page interior are register content, described by place and shape (never "damaged", "worn", "faded" or "lost"); "missing" is used only for a cut leaf edge that the edge table flags; (d) plate colours are the lithographer's: take colour from the photograph only; (e) say "wrong" for an incorrect technique and "off by one" for a correct application missing a piece; a misread numeral is a misread; (f) every hedge becomes a test node that you run before you return; (g) no git, no network, edit nothing outside your lane directory and scratch space (a tool bug goes in tool_issues; work around it in your own scripts). The edge-loss table (${R}/analysis/edge_loss/edge_loss_table.csv) and the registration table (${R}/tools/registration_table.csv, status column) are produced by other processes and may be incomplete while you work, so check them at step R6, not at the start. A plate fill needs: the edge flagged in the edge table, the plate's registration status OK, and ink in the plate at that place. If any of the three is missing or the table does not exist yet, you may still view the plate for shape evidence (crop.py --src fors, or fors_reg/pair where registered), which never becomes a fill; where your own survey shows a cut leaf edge with strokes running into the cut, write a not_done entry 'fill pending: pdf NN, edge E, ROI' and move on. The fill pass is run later with the tables in hand. Never fill from an unregistered plate.

Budget: about 20 image views per page, caps in your brief (one view = one image you open with Read). If you reach about 80 percent of your context, finish the page you are on, mark the rest partial with not_done, and return. A short honest partial beats a long invented complete.

Finish by writing ${dir}/chunk_returns/chunk_${k}.json (the structure of PROTOCOL section 13) and give exactly that structure as your final structured answer. Findings carry one of the labels OBSERVED, MEASURED, ARITHMETIC, HYPOTHESIS_ACTIVE, SPECULATIVE, REJECTED_BY_GATE and are no larger than their evidence.${resume}`
}

function digest(ret) {
  if (!ret) return null
  const cc = ret.cram_checks || []
  const sum = key => cc.reduce((a, c) => a + (c[key] || 0), 0)
  return {
    pages_done: ret.pages_done || [],
    pages_partial: ret.pages_partial || [],
    audit: ret.audit,
    chains: cc.length,
    links: sum('links'),
    coef_ok: sum('coef_ok'),
    sign_ok: sum('sign_ok'),
    joint_ok: sum('joint_ok'),
    findings: (ret.findings || []).length,
    tensions: (ret.tensions || []).length,
    tests: (ret.tests || []).length,
    tool_issues: ret.tool_issues || [],
    not_done: ret.not_done || [],
    gate_ok: !/BLOCKED/i.test(ret.gate || ''),
  }
}

const stop = { flag: false, reason: '' }
let probeRun = null

// After an agent returned nothing: is the platform itself refusing work (usage limit, outage)? A trivial agent tells.
async function platformAlive() {
  if (stop.flag) return false
  if (probeRun) return probeRun
  probeRun = (async () => {
    try {
      const r = await agent('Reply with ok = true and nothing else.', {
        label: 'platform probe',
        phase: 'Probe',
        schema: { type: 'object', properties: { ok: { type: 'boolean' } }, required: ['ok'] },
      })
      return !!(r && r.ok)
    } catch (e) {
      return false
    }
  })()
  const alive = await probeRun
  probeRun = null
  return alive
}

async function runLane(lane) {
  const out = []
  const n = lane.chunks.length > 0 ? Math.max(...lane.chunks.map(c => c.k)) : 0
  let halted = ''
  for (const chunk of lane.chunks) {
    if (stop.flag || halted) break
    if (chunk.done || !chunk.todo || chunk.todo.length === 0) continue
    let remaining = chunk.todo.slice()
    const attempts = []
    for (let attempt = 1; attempt <= 3 && remaining.length > 0 && !stop.flag && !halted; attempt++) {
      let ret = null
      try {
        ret = await agent(chunkPrompt(lane, chunk, n, remaining, attempt), {
          label: lane.id + ' c' + chunk.k + ' pdf ' + remaining.join(',') + (attempt > 1 ? ' (attempt ' + attempt + ')' : ''),
          phase: lane.id,
          schema: RETURN,
        })
      } catch (e) {
        log(lane.id + ' c' + chunk.k + ' attempt ' + attempt + ' threw: ' + e.message)
      }
      if (!ret) {
        log(lane.id + ' c' + chunk.k + ' attempt ' + attempt + ' returned nothing; probing the platform')
        const alive = await platformAlive()
        if (!alive) {
          stop.flag = true
          stop.reason = lane.id + ' c' + chunk.k + ': the platform refused a trivial agent after a failed chunk agent (usage limit or outage)'
          log('STOP: ' + stop.reason)
          attempts.push({ attempt, digest: null, platform_refused: true })
          break
        }
        attempts.push({ attempt, digest: null })
        continue
      }
      const d = digest(ret)
      attempts.push({ attempt, digest: d })
      const a = d.audit || {}
      log(lane.id + ' c' + chunk.k + ' a' + attempt + ' done=[' + d.pages_done + '] partial=[' + d.pages_partial + '] audit ' + (a.agreed === undefined ? 'n/a' : a.agreed + '/' + a.asked) + ' chains ' + d.chains + ' links ' + d.links + ' coef ' + d.coef_ok + ' sign ' + d.sign_ok + ' joint ' + d.joint_ok + (d.gate_ok ? '' : ' GATE BLOCKED'))
      if (!d.gate_ok) {
        halted = 'contract gate blocked in ' + lane.id + ' c' + chunk.k
        log('HALT lane ' + lane.id + ': ' + halted)
        break
      }
      remaining = remaining.filter(p => d.pages_done.indexOf(p) < 0)
    }
    out.push({ chunk: chunk.k, pages: chunk.pages, todo_at_start: chunk.todo, unfinished: remaining, attempts })
    if (remaining.length > 0 && !stop.flag && !halted) {
      log(lane.id + ' c' + chunk.k + ' unfinished after 3 attempts: pdf ' + remaining.join(',') + ' (moving on; flagged)')
    }
  }
  return { lane: lane.id, dir: lane.dir, halted, chunks: out }
}

phase(PLAN[0].id)
const results = await parallel(PLAN.map(l => () => runLane(l)))
return { stopped: stop.flag, reason: stop.reason, lanes: results.filter(Boolean) }

})()
const nAgentCalls = calls.filter(c => c.opts.phase !== 'Probe').length
const nProbe = calls.filter(c => c.opts.phase === 'Probe').length
console.log('SCENARIO', scenario, 'agent calls', nAgentCalls, 'probes', nProbe, 'stopped', result.stopped, JSON.stringify(result.reason || ''))
for (const l of result.lanes) console.log(l.lane, 'halted=' + JSON.stringify(l.halted), l.chunks.map(c => 'c' + c.chunk + '[' + c.pages + ']:' + c.attempts.length + 'a' + (c.unfinished.length ? ' UNFIN ' + c.unfinished : '')).join(' '))
if (scenario === 'F') {
  const p = calls.find(c => c.opts.label.startsWith('S5V c2')).prompt
  console.log('--- RESUME present in c2:', p.includes('RESUME'), '| audit text c2:', /audit for this chunk is done/.test(p))
  const p3 = calls.find(c => c.opts.label.startsWith('S5V c3')).prompt
  console.log('--- c3 audit instructions present:', /before you read any new page you run the audit/.test(p3), '| RESUME in c3:', p3.includes('RESUME'))
  console.log('--- calls', calls.map(c => c.opts.label).join(' | '))
}
if (scenario === 'B') {
  const l = calls.filter(c => c.opts.label.startsWith('S1 c1')).map(c => c.opts.label)
  console.log('--- S1 c1 calls:', l.join(' | '))
}
