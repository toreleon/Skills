// Inputs use CSS pixels. Return null outside the visible painted region.
export function artPoint(x, y, rect, source, fit = 'contain', offset = [0.5, 0.5]) {
  const { left, top, width: w, height: h } = rect
  const [sw, sh] = source
  const [ox, oy] = offset
  if (![x, y, left, top, w, h, sw, sh, ox, oy].every(Number.isFinite) ||
      Math.min(w, h, sw, sh) <= 0 || Math.min(ox, oy) < 0 || Math.max(ox, oy) > 1 ||
      !['cover', 'contain', 'fill'].includes(fit)) {
    throw new RangeError('Invalid artwork geometry')
  }
  if (x < left || y < top || x > left + w || y > top + h) return null
  const scale = (fit === 'cover' ? Math.max : Math.min)(w / sw, h / sh)
  const width = fit === 'fill' ? w : sw * scale
  const height = fit === 'fill' ? h : sh * scale
  const u = (x - left - (w - width) * ox) / width
  const v = (y - top - (h - height) * oy) / height
  if (u < 0 || u > 1 || v < 0 || v > 1) return null
  return [u * 100, v * 100]
}

// Validate every input method with the same rule and commit the result once.
export function install(state, item, target, rule) {
  if (state.room !== rule.room || item !== rule.item || target !== rule.target ||
      !state.bag.includes(item) || state.facts[rule.done] ||
      !(rule.requires ?? []).every(key => state.facts[key] === true)) {
    return state
  }
  const bag = state.bag.filter(id => id !== item)
  if (rule.reward && !bag.includes(rule.reward)) bag.push(rule.reward)
  return { ...state, bag, facts: { ...state.facts, [rule.done]: true } }
}

export function pull(dy, threshold, deadZone = 9) {
  if (![dy, threshold, deadZone].every(Number.isFinite) || deadZone < 0 || threshold <= deadZone) {
    throw new RangeError('Invalid pull thresholds')
  }
  if (dy <= deadZone) return 'cancel'
  return dy >= threshold ? 'long' : 'short'
}

// Optional Web Animations API accents on a dedicated overlay or inventory slot.
// Render and save the accepted state first. No completion callback changes gameplay.
export function playCue(element, kind, reduced = globalThis.matchMedia?.('(prefers-reduced-motion: reduce)').matches) {
  if (reduced || !element?.animate) return null
  switch (kind) {
    case 'reveal':
      return element.animate([{ opacity: 0 }, { opacity: 1 }], { duration: 260, easing: 'ease-out' })
    case 'reject':
      return element.animate({ translate: ['0', '-3px', '3px', '0'] }, { duration: 160 })
    case 'sway':
      // Set transform-origin on the layer to the attachment in its local coordinates.
      return element.animate({ rotate: ['0deg', '2deg', '-1deg', '0.4deg', '0deg'] },
        { duration: 420, easing: 'ease-in-out' })
    default:
      throw new RangeError('Unknown interaction cue')
  }
}
