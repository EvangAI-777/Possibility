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

describe('The icons in REACTOR', () => {
  const React = require('react');
  const { render } = require('@testing-library/react');

  // The loader's own function, taken out of the page
  const page = read('REACTOR.html');
  const start = page.indexOf('function buildLucideShim()');
  const source = page.slice(start, page.indexOf('// ──', start));
  const draw = (icons, name) => {
    const shim = new Function('React', 'lucide', `${source}; return buildLucideShim();`)(React, { icons });
    return render(React.createElement(shim[name])).container.innerHTML;
  };
  const shapes = [['path', { d: 'M12 5v16' }], ['path', { d: 'M4 3h4' }], ['path', { d: 'M2 5v12' }]];

  test.each([
    ['BookOpen, a list of shapes', { BookOpen: shapes }],
    ['BookOpen, inside an svg', { BookOpen: ['svg', {}, shapes] }],
    ['book-open, inside an svg', { 'book-open': ['svg', {}, shapes] }],
  ])('are drawn from Lucide when it calls one %s', (_, icons) => {
    const svg = draw(icons, 'BookOpen');
    expect(svg.match(/<path/g)).toHaveLength(3);
    expect(svg).toContain('M2 5v12');
  });

  test('are a dot when Lucide has none by that name', () => {
    expect(draw({}, 'BookOpen')).toContain('<circle');
  });
});
