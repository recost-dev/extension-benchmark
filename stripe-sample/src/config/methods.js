// stripe-sample/src/config/methods.js
//
// A6 test file — HAND-ADDED, NOT vendored from upstream.
//
// This file intentionally contains string literals shaped like Stripe SDK
// method chains (e.g. "charges.create"). They are values inside arrays and
// object literals, NOT call expressions. The scanner should treat these as
// inert string data and emit NO endpoint detections for this file.
//
// If the scanner reports any detection whose file is `src/config/methods.js`,
// that detection is an A6 false positive.

'use strict';

const SUPPORTED_METHODS = {
  charges: [
    'charges.create',
    'charges.retrieve',
    'charges.update',
    'charges.list',
  ],
  customers: [
    'customers.create',
    'customers.retrieve',
    'customers.update',
    'customers.list',
    'customers.del',
  ],
  refunds: [
    'refunds.create',
    'refunds.retrieve',
  ],
  checkout: {
    sessions: [
      'checkout.sessions.create',
      'checkout.sessions.retrieve',
      'checkout.sessions.list',
      'checkout.sessions.expire',
    ],
  },
  subscriptions: [
    'subscriptions.create',
    'subscriptions.retrieve',
    'subscriptions.update',
    'subscriptions.del',
    'subscriptions.list',
  ],
  prices: [
    'prices.create',
    'prices.retrieve',
    'prices.list',
  ],
  paymentIntents: [
    'paymentIntents.create',
    'paymentIntents.retrieve',
    'paymentIntents.confirm',
    'paymentIntents.capture',
  ],
};

// Map-style: keys that look like method chains.
const ENDPOINT_DESCRIPTIONS = {
  'charges.create':                 'Create a charge directly on a customer or source',
  'charges.retrieve':               'Retrieve a charge by id',
  'checkout.sessions.create':       'Create a one-time payment checkout session',
  'checkout.sessions.retrieve':     'Look up a checkout session by id',
  'customers.create':               'Create a new customer object',
  'customers.list':                 'List all customers',
  'refunds.create':                 'Create a refund against a charge',
  'subscriptions.create':           'Create a new recurring subscription',
  'subscriptions.cancel':           'Cancel an active subscription',
  'webhooks.constructEvent':        'Verify and parse a webhook payload',
};

// Mapping used by the legacy router. The values look like SDK calls; they are
// merely names the router uses to look things up. There is no `stripe` symbol
// in scope here.
const ROUTE_TO_METHOD = {
  'POST /charges':                   'charges.create',
  'GET /charges/:id':                'charges.retrieve',
  'POST /checkout-sessions':         'checkout.sessions.create',
  'GET /checkout-sessions/:id':      'checkout.sessions.retrieve',
  'POST /customers':                 'customers.create',
  'GET /customers':                  'customers.list',
  'POST /refunds':                   'refunds.create',
  'POST /subscriptions':             'subscriptions.create',
  'DELETE /subscriptions/:id':       'subscriptions.del',
};

// Even more bait: an array of `{provider, method}` records.
const REGISTERED_OPERATIONS = [
  { provider: 'stripe', method: 'paymentIntents.create' },
  { provider: 'stripe', method: 'paymentIntents.confirm' },
  { provider: 'stripe', method: 'paymentIntents.capture' },
  { provider: 'stripe', method: 'prices.list' },
  { provider: 'stripe', method: 'prices.retrieve' },
  { provider: 'stripe', method: 'invoices.retrieveUpcoming' },
];

module.exports = {
  SUPPORTED_METHODS,
  ENDPOINT_DESCRIPTIONS,
  ROUTE_TO_METHOD,
  REGISTERED_OPERATIONS,
};
