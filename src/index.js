const core = require('@actions/core');
const github = require('@actions/github');
const fs = require('fs');
const path = require('path');
const { calculateCost } = require('./pricing');

/**
 * Best-effort conversion to a non-negative integer.
 * @param {unknown} value
 * @returns {number}
 */
function coerceInt(value) {
  if (value === null || value === undefined || value === '') return 0;
  const n = Number(value);
  if (!Number.isFinite(n) || n < 0) return 0;
  return Math.floor(n);
}

/**
 * Parse a numeric input with warnings on invalid values.
 * @param {string} raw
 * @param {string} fieldName
 * @param {number} [defaultValue=0]
 * @returns {number}
 */
function safeInt(raw, fieldName, defaultValue = 0) {
  if (raw === undefined || raw === null || String(raw).trim() === '') {
    return defaultValue;
  }
  const cleaned = String(raw).replace(/,/g, '').trim();
  const n = Number.parseInt(cleaned, 10);
  if (!Number.isFinite(n)) {
    core.warning(`Invalid integer for ${fieldName}: ${JSON.stringify(raw)}; using ${defaultValue}`);
    return defaultValue;
  }
  if (n < 0) {
    core.warning(`${fieldName} is negative (${n}); treating as 0`);
    return 0;
  }
  return n;
}

/**
 * @param {object} obj
 * @returns {{ inputTokens: number, outputTokens: number, cacheReadTokens: number, cacheWriteTokens: number }}
 */
function normalizeTokenData(obj) {
  if (!obj || typeof obj !== 'object') {
    return { inputTokens: 0, outputTokens: 0, cacheReadTokens: 0, cacheWriteTokens: 0 };
  }
  return {
    inputTokens: coerceInt(obj.input_tokens || obj.inputTokens || obj.prompt_tokens || 0),
    outputTokens: coerceInt(obj.output_tokens || obj.outputTokens || obj.completion_tokens || 0),
    cacheReadTokens: coerceInt(obj.cache_read_tokens || obj.cacheReadTokens || obj.cache_read || 0),
    cacheWriteTokens: coerceInt(obj.cache_write_tokens || obj.cacheWriteTokens || obj.cache_write || 0)
  };
}

/**
 * Parse a JSON or JSONL token file. Returns null on failure (and logs).
 * @param {string} filePath
 * @returns {{ inputTokens: number, outputTokens: number, cacheReadTokens: number, cacheWriteTokens: number } | null}
 */
function parseTokenFile(filePath) {
  let content;
  try {
    content = fs.readFileSync(filePath, 'utf8').trim();
  } catch (err) {
    core.error(`Could not read token-file: ${err.message}`);
    return null;
  }

  if (!content) {
    core.warning(`token-file is empty: ${filePath}`);
    return null;
  }

  // Single JSON object or array
  try {
    const data = JSON.parse(content);
    if (data && typeof data === 'object' && !Array.isArray(data)) {
      return normalizeTokenData(data);
    }
    if (Array.isArray(data)) {
      let input = 0, output = 0, cacheRead = 0, cacheWrite = 0;
      for (const item of data) {
        if (item && typeof item === 'object') {
          const n = normalizeTokenData(item);
          input += n.inputTokens;
          output += n.outputTokens;
          cacheRead += n.cacheReadTokens;
          cacheWrite += n.cacheWriteTokens;
        }
      }
      return { inputTokens: input, outputTokens: output, cacheReadTokens: cacheRead, cacheWriteTokens: cacheWrite };
    }
    core.warning('token-file JSON root is neither object nor array; ignoring');
    return null;
  } catch {
    // Fall through to JSONL
  }

  let input = 0, output = 0, cacheRead = 0, cacheWrite = 0;
  let validLines = 0;
  const lines = content.split('\n');
  for (let i = 0; i < lines.length; i++) {
    const line = lines[i].trim();
    if (!line) continue;
    try {
      const obj = JSON.parse(line);
      if (!obj || typeof obj !== 'object' || Array.isArray(obj)) {
        core.debug(`token-file line ${i + 1}: not a JSON object, skipped`);
        continue;
      }
      const n = normalizeTokenData(obj);
      input += n.inputTokens;
      output += n.outputTokens;
      cacheRead += n.cacheReadTokens;
      cacheWrite += n.cacheWriteTokens;
      validLines += 1;
    } catch (err) {
      core.debug(`token-file line ${i + 1}: invalid JSON (${err.message}), skipped`);
    }
  }

  if (validLines === 0) {
    core.error(`token-file contained no valid JSON objects: ${filePath}`);
    return null;
  }

  core.info(`Parsed ${validLines} record(s) from token-file`);
  return { inputTokens: input, outputTokens: output, cacheReadTokens: cacheRead, cacheWriteTokens: cacheWrite };
}

/**
 * Post or update a PR comment. Failures are non-fatal.
 * @param {string} summaryMarkdown
 */
async function postOrUpdatePrComment(summaryMarkdown) {
  const token = process.env.GITHUB_TOKEN || core.getInput('github-token');
  if (!token) {
    core.warning('post-pr-comment is true but no GITHUB_TOKEN available. Skipping comment.');
    return;
  }

  const context = github.context;
  if (!context.payload.pull_request) {
    core.info('Not a pull_request event – skipping PR comment.');
    return;
  }

  const octokit = github.getOctokit(token);
  const marker = '<!-- ai-cost-tracker-comment -->';
  const body = `${marker}\n${summaryMarkdown}`;
  const issueNumber = context.payload.pull_request.number;

  try {
    const { data: comments } = await octokit.rest.issues.listComments({
      owner: context.repo.owner,
      repo: context.repo.repo,
      issue_number: issueNumber
    });

    const existing = comments.find((c) => c.body && c.body.includes(marker));

    if (existing) {
      await octokit.rest.issues.updateComment({
        owner: context.repo.owner,
        repo: context.repo.repo,
        comment_id: existing.id,
        body
      });
      core.info('Updated existing PR cost comment.');
    } else {
      await octokit.rest.issues.createComment({
        owner: context.repo.owner,
        repo: context.repo.repo,
        issue_number: issueNumber,
        body
      });
      core.info('Created new PR cost comment.');
    }
  } catch (err) {
    core.warning(`PR comment step failed: ${err.message}`);
  }
}

async function run() {
  try {
    let inputTokens = safeInt(core.getInput('input-tokens'), 'input-tokens');
    let outputTokens = safeInt(core.getInput('output-tokens'), 'output-tokens');
    let cacheReadTokens = safeInt(core.getInput('cache-read-tokens'), 'cache-read-tokens');
    let cacheWriteTokens = safeInt(core.getInput('cache-write-tokens'), 'cache-write-tokens');

    const provider = (core.getInput('provider') || 'anthropic').toLowerCase();
    const model = core.getInput('model') || 'claude-sonnet-5-6';
    const budgetUsd = core.getInput('budget-usd');
    let onBudgetExceeded = (core.getInput('on-budget-exceeded') || 'warn').toLowerCase();
    if (onBudgetExceeded !== 'warn' && onBudgetExceeded !== 'fail') {
      core.warning(`Unknown on-budget-exceeded value "${onBudgetExceeded}"; defaulting to "warn"`);
      onBudgetExceeded = 'warn';
    }
    const postPrComment = ['true', '1', 'yes'].includes(
      (core.getInput('post-pr-comment') || 'false').toLowerCase()
    );
    const tokenFile = core.getInput('token-file');
    const pricingVersion = core.getInput('pricing-version');

    if (tokenFile) {
      const resolved = path.resolve(tokenFile);
      if (!fs.existsSync(resolved)) {
        core.setFailed(`token-file not found: ${resolved}`);
        return;
      }
      if (!fs.statSync(resolved).isFile()) {
        core.setFailed(`token-file is not a regular file: ${resolved}`);
        return;
      }
      const parsed = parseTokenFile(resolved);
      if (!parsed) {
        core.setFailed(`Failed to parse token-file: ${tokenFile}`);
        return;
      }
      inputTokens = parsed.inputTokens;
      outputTokens = parsed.outputTokens;
      cacheReadTokens = parsed.cacheReadTokens;
      cacheWriteTokens = parsed.cacheWriteTokens;
      core.info(`Loaded tokens from ${tokenFile}`);
    }

    const totalTokens = inputTokens + outputTokens + cacheReadTokens + cacheWriteTokens;
    if (totalTokens === 0) {
      core.warning(
        'All token counts are zero. Check that inputs or token-file contain expected values.'
      );
    }

    let costResult;
    try {
      costResult = calculateCost({
        provider,
        model,
        inputTokens,
        outputTokens,
        cacheReadTokens,
        cacheWriteTokens,
        pricingVersion
      });
    } catch (err) {
      core.setFailed(`Cost calculation failed: ${err.message}`);
      return;
    }

    const { cost, modelUsed, versionUsed } = costResult;
    if (pricingVersion && pricingVersion !== versionUsed) {
      core.warning(`Unknown pricing-version "${pricingVersion}"; using ${versionUsed}`);
    }
    const costStr = cost.toFixed(4);

    let budget = null;
    let overBudget = false;
    if (budgetUsd) {
      const parsedBudget = Number.parseFloat(String(budgetUsd).replace(/,/g, ''));
      if (!Number.isFinite(parsedBudget)) {
        core.warning(`Invalid budget-usd value: ${budgetUsd}`);
      } else {
        budget = parsedBudget;
        overBudget = cost > budget;
      }
    }

    const summaryLines = [
      '### AI Cost Tracker Summary',
      '',
      '| Metric | Value |',
      '| ------ | ----- |',
      `| Provider | ${provider} |`,
      `| Model | ${modelUsed} |`,
      `| Input tokens | ${inputTokens.toLocaleString()} |`,
      `| Output tokens | ${outputTokens.toLocaleString()} |`,
      `| Cache read tokens | ${cacheReadTokens.toLocaleString()} |`,
      `| Cache write tokens | ${cacheWriteTokens.toLocaleString()} |`,
      `| **Total tokens** | **${totalTokens.toLocaleString()}** |`,
      `| **Estimated cost** | **$${costStr}** |`
    ];

    if (budget !== null) {
      summaryLines.push(`| Budget | $${budget.toFixed(4)} |`);
      summaryLines.push(`| Over budget | ${overBudget ? '**YES**' : 'No'} |`);
    }

    summaryLines.push('');
    summaryLines.push(
      '> Estimates use public list prices and may differ from your negotiated rates.'
    );
    summaryLines.push(`> Pricing table version: ${versionUsed}`);

    const summaryMarkdown = summaryLines.join('\n');

    await core.summary.addRaw(summaryMarkdown).write();

    core.setOutput('estimated-cost-usd', costStr);
    core.setOutput('total-tokens', String(totalTokens));
    core.setOutput('over-budget', String(overBudget));
    core.setOutput('summary-markdown', summaryMarkdown);

    core.info(`Estimated cost: $${costStr} | Total tokens: ${totalTokens}`);

    if (postPrComment) {
      await postOrUpdatePrComment(summaryMarkdown);
    }

    if (overBudget) {
      const msg = `Estimated cost $${costStr} exceeds budget of $${budget.toFixed(4)}`;
      if (onBudgetExceeded === 'fail') {
        core.setFailed(msg);
      } else {
        core.warning(msg);
      }
    }
  } catch (error) {
    core.setFailed(error.message || String(error));
  }
}

run();
