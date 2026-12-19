/**
 * Pricing tables (USD per 1M tokens).
 * Values are approximate list prices as of late 2026.
 * Always document the source and date in docs/pricing.md.
 * Users should treat these as estimates only.
 */

const PRICING = {
  '2026-12': {
    anthropic: {
      'claude-sonnet-4': {
        input: 3.00,
        output: 15.00,
        cache_read: 0.30,
        cache_write: 3.75
      },
      'claude-opus-4': {
        input: 15.00,
        output: 75.00,
        cache_read: 1.50,
        cache_write: 18.75
      },
      'claude-haiku-4': {
        input: 0.80,
        output: 4.00,
        cache_read: 0.08,
        cache_write: 1.00
      },
      'claude-3-5-sonnet': {
        input: 3.00,
        output: 15.00,
        cache_read: 0.30,
        cache_write: 3.75
      },
      'claude-3-5-haiku': {
        input: 0.80,
        output: 4.00,
        cache_read: 0.08,
        cache_write: 1.00
      },
      default: {
        input: 3.00,
        output: 15.00,
        cache_read: 0.30,
        cache_write: 3.75
      }
    },
    openai: {
      'gpt-4o': {
        input: 2.50,
        output: 10.00,
        cache_read: 1.25,
        cache_write: 0
      },
      'gpt-4o-mini': {
        input: 0.15,
        output: 0.60,
        cache_read: 0.075,
        cache_write: 0
      },
      'gpt-4.1': {
        input: 2.00,
        output: 8.00,
        cache_read: 0.50,
        cache_write: 0
      },
      'gpt-4.1-mini': {
        input: 0.40,
        output: 1.60,
        cache_read: 0.10,
        cache_write: 0
      },
      'o1': {
        input: 15.00,
        output: 60.00,
        cache_read: 7.50,
        cache_write: 0
      },
      'o3-mini': {
        input: 1.10,
        output: 4.40,
        cache_read: 0.55,
        cache_write: 0
      },
      default: {
        input: 2.50,
        output: 10.00,
        cache_read: 1.25,
        cache_write: 0
      }
    },
    google: {
      'gemini-1.5-pro': {
        input: 1.25,
        output: 5.00,
        cache_read: 0.3125,
        cache_write: 0
      },
      'gemini-1.5-flash': {
        input: 0.075,
        output: 0.30,
        cache_read: 0.01875,
        cache_write: 0
      },
      'gemini-2.0-flash': {
        input: 0.10,
        output: 0.40,
        cache_read: 0.025,
        cache_write: 0
      },
      'gemini-2.5-pro': {
        input: 1.25,
        output: 10.00,
        cache_read: 0.315,
        cache_write: 0
      },
      default: {
        input: 1.25,
        output: 5.00,
        cache_read: 0.3125,
        cache_write: 0
      }
    },
    other: {
      default: {
        input: 3.00,
        output: 15.00,
        cache_read: 0.30,
        cache_write: 3.75
      }
    }
  }
};

/**
 * Calculate estimated cost in USD.
 * @param {object} opts
 * @param {string} [opts.provider]
 * @param {string} [opts.model]
 * @param {number} [opts.inputTokens]
 * @param {number} [opts.outputTokens]
 * @param {number} [opts.cacheReadTokens]
 * @param {number} [opts.cacheWriteTokens]
 * @param {string} [opts.pricingVersion]
 * @returns {{ cost: number, rate: object, modelUsed: string }}
 */
function calculateCost({
  provider = 'anthropic',
  model = 'claude-sonnet-4',
  inputTokens = 0,
  outputTokens = 0,
  cacheReadTokens = 0,
  cacheWriteTokens = 0,
  pricingVersion = '2026-12'
} = {}) {
  const versionTable = PRICING[pricingVersion] || PRICING['2026-12'];
  const providerTable = versionTable[String(provider).toLowerCase()] || versionTable.other;
  const rates = providerTable[model] || providerTable.default;

  const cost =
    (Number(inputTokens) / 1_000_000) * rates.input +
    (Number(outputTokens) / 1_000_000) * rates.output +
    (Number(cacheReadTokens) / 1_000_000) * (rates.cache_read || 0) +
    (Number(cacheWriteTokens) / 1_000_000) * (rates.cache_write || 0);

  return {
    cost: Number(cost.toFixed(6)),
    rate: rates,
    modelUsed: providerTable[model] ? model : `${model} (fallback rates)`
  };
}

module.exports = {
  calculateCost,
  PRICING
};
