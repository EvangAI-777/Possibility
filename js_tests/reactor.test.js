/**
 * Tests for the Babel setup of REACTOR.html and handshake_copilot.html.
 *
 * Both pages turn JSX into JavaScript in the browser. In 2026 an unpinned
 * Babel link moved on to Babel 8, which adds an `import` to the output, and
 * every component in REACTOR failed to load.
 */

const fs = require('fs');
const path = require('path');

const read = (name) => fs.readFileSync(path.join(__dirname, '..', 'HTML Files', name), 'utf8');

describe('In-browser Babel', () => {
  test.each(['REACTOR.html', 'handshake_copilot.html'])('%s pins Babel to a major version', (name) => {
    const links = read(name).match(/@babel\/standalone[^"']*/g);
    expect(links).toHaveLength(1);
    expect(links[0]).toMatch(/^@babel\/standalone@\d+/);
  });

  test('REACTOR asks for the classic JSX runtime', () => {
    expect(read('REACTOR.html')).toContain("presets: [['react', { runtime: 'classic' }]]");
  });
});
