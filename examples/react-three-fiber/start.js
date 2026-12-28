const root = document.querySelector('#root')
const start = document.querySelector('#start')
start.disabled = false
start.onclick = async () => {
  start.disabled = true
  start.textContent = 'Loading scene…'
  try {
    if (!document.createElement('canvas').getContext('webgl2')) throw new Error('WebGL 2 unavailable')
    await import('./main.jsx')
  } catch {
    root.textContent = 'The viewer could not start. Check WebGL 2 support or try the local example below.'
  }
}
