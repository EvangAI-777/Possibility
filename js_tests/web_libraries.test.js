/**
 * Tests for the pages that load libraries from the web.
 *
 * On 2026-12-30 a component failed to load in REACTOR once, and never again.
 * It looks the same when one library doesn't arrive, so the pages fetch a
 * missing one again, and say which one it is when it stays away.
 */

const fs = require('fs');
const path = require('path');

const folder = path.join(__dirname, '..', 'HTML Files');
const pages = fs.readdirSync(folder).filter((name) => name.endsWith('.html'))
  .map((name) => [name, fs.readFileSync(path.join(folder, name), 'utf8')])
  .filter(([, page]) => /<script[^>]*src="https:/.test(page));

const source = (page) => page.match(/async function loadMissing\(\) \{[\s\S]*?\n {4}\}\n/)[0];

describe('Pages with libraries from the web', () => {
  test('there are four of them', () => {
    expect(pages.map(([name]) => name).sort()).toEqual([
      'MARKER.html', 'REACTOR.html', 'compound_interest_explainer.html', 'handshake_copilot.html']);
  });

  test.each(pages)('%s names what it needs from every library, and looks for it', (_, page) => {
    for (const tag of page.match(/<script[^>]*src="https:[^>]*>/g)) expect(tag).toMatch(/ data-needs="[\w.]+"/);
    expect(page.match(/loadMissing\(\)/g).length).toBeGreaterThan(1);
    expect(source(page)).toBe(source(pages[0][1]));
  });
});

describe('loadMissing', () => {
  const loadMissing = new Function(`${source(pages[0][1])}; return loadMissing;`)();
  let append;

  // Stands in for the web: what happens to each script that gets added
  const web = (arrives) => {
    const added = [];
    append = jest.spyOn(document.head, 'append').mockImplementation((script) => {
      added.push(script.src);
      if (arrives) window.Thing = { make: () => {} };
      setTimeout(arrives ? script.onload : script.onerror);
    });
    return added;
  };
  const tag = (more = '') => {
    document.body.innerHTML = `<script type="text/plain" src="https://example.com/thing.js" data-needs="Thing.make"${more}></script>`;
  };

  afterEach(() => {
    append.mockRestore();
    delete window.Thing;
    document.body.innerHTML = '';
  });

  test('leaves a library alone that is there', async () => {
    const added = web(true);
    window.Thing = { make: () => {} };
    tag();
    await loadMissing();
    expect(added).toEqual([]);
  });

  test('fetches a missing one again', async () => {
    const added = web(true);
    tag();
    await loadMissing();
    expect(added).toEqual(['https://example.com/thing.js']);
  });

  test('fetches a half loaded one again, as ReactDOM is without React', async () => {
    const added = web(true);
    window.Thing = {};
    tag();
    await loadMissing();
    expect(added).toHaveLength(1);
  });

  test('says which one stays away, and from where', async () => {
    web(false);
    tag();
    await expect(loadMissing()).rejects.toThrow("Thing didn't load from example.com");
  });

  test('goes on without an optional one', async () => {
    const added = web(false);
    tag(' data-optional');
    await loadMissing();
    expect(added).toHaveLength(1);
  });
});
