#!/usr/bin/env node
/**
 * d2p-skills compact axe-core accessibility runner.
 * Requires: playwright, @axe-core/playwright
 *
 * Usage:
 *   node run-axe.mjs --url http://localhost:3000 [--level a|aa|aaa] [--wait-for selector] [--channel chrome]
 */

import { parseArgs } from 'node:util';
import { chromium } from 'playwright';
import AxeBuilder from '@axe-core/playwright';

function isProductionUrl(rawUrl) {
  try {
    const { hostname, protocol, username, password } = new URL(rawUrl);
    if (!['http:', 'https:'].includes(protocol) || username || password) return true;
    return /(^|\.)(prod|production)\b/i.test(hostname);
  } catch {
    return true;
  }
}

const LEVEL_TAGS = {
  a: ['wcag2a', 'wcag21a'],
  aa: ['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa', 'wcag22aa'],
  aaa: ['wcag2a', 'wcag2aa', 'wcag2aaa', 'wcag21a', 'wcag21aa', 'wcag22aa'],
};

const IMPACT_ORDER = ['critical', 'serious', 'moderate', 'minor'];

async function main() {
  const { values: args } = parseArgs({
    options: {
      url: { type: 'string' },
      level: { type: 'string', default: 'aa' },
      channel: { type: 'string' },
      'wait-for': { type: 'string' },
      'storage-state': { type: 'string' },
      'include-incomplete': { type: 'boolean' },
      'no-incomplete': { type: 'boolean' },
    },
  });
  args.level = args.level.toLowerCase();
  if (!Object.hasOwn(LEVEL_TAGS, args.level)) {
    console.error('Use --level a, aa or aaa');
    process.exit(2);
  }
  if (!args.url) {
    console.error('Error: --url is required');
    process.exit(2);
  }
  if (isProductionUrl(args.url)) {
    console.error('Refused a production host or invalid URL.');
    process.exit(2);
  }

  const tags = LEVEL_TAGS[args.level];
  const browser = await chromium.launch({ headless: true, channel: args.channel });
  try {
    const context = await browser.newContext(
      args['storage-state'] ? { storageState: args['storage-state'] } : {}
    );
    const page = await context.newPage();
    const response = await page.goto(args.url, { waitUntil: 'load', timeout: 30000 });
    if (!response?.ok()) throw new Error(`Page load failed (HTTP ${response?.status()})`);
    if (isProductionUrl(page.url())) throw new Error('Unexpected target after navigation');
    if (args['wait-for']) await page.waitForSelector(args['wait-for'], { timeout: 15000 });

    const results = await new AxeBuilder({ page }).withTags(tags).analyze();

    console.log(`# axe-core Accessibility Audit`);
    console.log(`- Origin: ${new URL(page.url()).origin}`);
    console.log(`- WCAG Level: ${args.level.toUpperCase()} (${tags.join(', ')})`);
    console.log(
      `- Summary: ${results.violations.length} violations | ${results.incomplete.length} needs-review | ${results.passes.length} passed\n`
    );

    const sorted = [...results.violations].sort(
      (a, b) => IMPACT_ORDER.indexOf(a.impact || 'minor') - IMPACT_ORDER.indexOf(b.impact || 'minor')
    );

    if (sorted.length === 0) {
      console.log('No WCAG violations detected.\n');
    } else {
      console.log('## Violations');
      for (const v of sorted) {
        const wcagTags = v.tags.filter((t) => t.startsWith('wcag')).join(', ');
        console.log(`\n- **[${(v.impact || 'unknown').toUpperCase()}] ${v.id}** (${wcagTags})`);
        console.log(`  - Description: ${v.help}`);
        console.log(`  - Help: ${v.helpUrl}`);
        for (const node of v.nodes.slice(0, 5)) {
          console.log(`  - Selector: \`${node.target.join(' ')}\``);
        }
        if (v.nodes.length > 5) {
          console.log(`  - ...and ${v.nodes.length - 5} more nodes`);
        }
      }
      console.log('');
    }

    if (!args['no-incomplete'] && results.incomplete.length > 0) {
      console.log('## Needs Human Review (Incomplete)');
      for (const inc of results.incomplete.slice(0, 15)) {
        console.log(`- **${inc.id}**: ${inc.help} (${inc.nodes.length} node(s))`);
      }
      if (results.incomplete.length > 15) {
        console.log(`- ...and ${results.incomplete.length - 15} more incomplete rules`);
      }
    }

    process.exitCode = results.violations.some((v) => v.impact === 'critical' || v.impact === 'serious') ? 1 : 0;
  } finally {
    await browser.close();
  }
}

main().catch((err) => {
  console.error('axe-core runner failed:', err.message);
  process.exit(1);
});
