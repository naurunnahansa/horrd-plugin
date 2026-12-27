import { Group } from 'three'
import { placeOnGround } from './placement.mjs'

// Five copies of Horrd H218, with the left edge at x=0.
export function guardrailRun(template) {
  const run = new Group()
  for (let i = 0; i < 5; i++) {
    const section = template.clone(true)
    const { x: width } = placeOnGround(section, 0, 0)
    section.position.x += (i + 0.5) * width
    run.add(section)
  }
  return run
}
