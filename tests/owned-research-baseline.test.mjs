import test from 'node:test';
import assert from 'node:assert/strict';
import { readdirSync, readFileSync } from 'node:fs';

const dir = new URL('../docs/workworry-owned-research-2026-12-19/answer-baseline/', import.meta.url);
const captures = readdirSync(dir).filter(name => name.endsWith('.json'))
  .map(name => JSON.parse(readFileSync(new URL(name, dir), 'utf8')));

test('live answer captures retain replay inputs and source evidence', () => {
  assert.equal(captures.length, 14);
  assert.equal(new Set(captures.map(r => r.id)).size, captures.length);
  assert.equal(captures.filter(r => r.cohort === 'distribution').length, 12);
  assert.equal(captures.filter(r => r.cohort === 'comparison').length, 2);
  for (const run of captures) {
    assert.ok(run.prompt && !/workworry|getmanov/i.test(run.prompt), run.id);
    assert.ok(run.answer.length > 100, run.id);
    assert.ok(Number.isFinite(Date.parse(run.timestamp)), run.id);
    assert.ok(run.provider && run.model && run.mode, run.id);
    assert.ok(Array.isArray(run.links) && Array.isArray(run.sourceLabels), run.id);
  }
});
