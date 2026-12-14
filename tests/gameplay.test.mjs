import test from 'node:test'
import assert from 'node:assert/strict'
import { artPoint, install, pull } from '../skills/point-and-click-gameplay/assets/interactions.mjs'

const rect = { left: 30, top: 50, width: 400, height: 400 }
const source = [1600, 900]
test('contain accounts for the viewport offset and letterboxing', () => {
  assert.deepEqual(artPoint(230, 250, rect, source), [50, 50])
  assert.equal(artPoint(230, 70, rect, source), null)
  assert.deepEqual(artPoint(30, 137.5, rect, source), [0, 0])
})
test('cover handles off-center crops and rejects outside hits', () => {
  assert.equal(artPoint(29, 250, rect, source, 'cover'), null)
  assert.deepEqual(artPoint(30, 250, rect, source, 'cover', [0, 0]), [0, 50])
  assert.equal(artPoint(30, 250, rect, source, 'cover')[0], 21.875)
})
test('fill maps the declared anchor and rejects bad geometry', () => {
  assert.deepEqual(artPoint(154, 194, rect, source, 'fill'), [31, 36])
  assert.throws(() => artPoint(0, 0, rect, [0, 0]), RangeError)
})
const state = { room: 'lens', bag: ['cord', 'strip'], facts: { inspected: true } }
const rule = { room: 'lens', item: 'cord', target: 'eyelet', done: 'open', requires: ['inspected'] }
test('wrong room, missing fact and wrong target preserve the original state', () => {
  for (const patch of [{ room: 'chart' }, { requires: ['locked'] }, { target: 'handle' }]) {
    assert.equal(install(state, 'cord', 'eyelet', { ...rule, ...patch }), state)
  }
  assert.equal(install(state, 'strip', 'eyelet', rule), state)
})
test('one atomic transition survives a save round trip and repeated input', () => {
  const next = install(state, 'cord', 'eyelet', rule)
  assert.deepEqual(state.bag, ['cord', 'strip'])
  assert.deepEqual(next.bag, ['strip'])
  assert.equal(next.facts.open, true)
  const loaded = JSON.parse(JSON.stringify(next))
  assert.equal(install(loaded, 'cord', 'eyelet', rule), loaded)
})
test('gesture boundaries are deterministic', () => {
  assert.deepEqual([-4, 9, 10, 44, 45].map(d => pull(d, 45)),
    ['cancel', 'cancel', 'short', 'short', 'long'])
  assert.throws(() => pull(42, 9), RangeError)
})
