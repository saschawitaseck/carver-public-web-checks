# Can I reach Carver?

[![Latest public page check](https://github.com/saschawitaseck/carver-public-web-checks/actions/workflows/pages.yml/badge.svg)](https://github.com/saschawitaseck/carver-public-web-checks/actions/workflows/pages.yml)

[See the most recent check and its time](https://github.com/saschawitaseck/carver-public-web-checks/actions/workflows/pages.yml) · [Get help](https://meetcarver.com/support)

Open a run to see individual results for the homepage, pricing, support, terms and privacy pages. If the site won't open, write to support@meetcarver.com or call (212) 440-2044. Leave out passwords, customer details and payment information.

Carver maintains this page. GitHub runs the checks from outside our hosting provider. We request each public page and check the response, destination and an expected phrase in the HTML. A failure can also mean the wording changed or the network was unavailable to the runner.

**Scope** · This only checks public web pages. It cannot tell you whether the app works, an email went out, a date was reserved or a payment arrived. It does not open customer accounts or test browser interactions.

The schedule requests one check per hour. GitHub can delay or suspend scheduled checks, including after 60 days without repository activity. If the most recent result is over two hours old, treat the current state as unknown.

Run the same check with Python 3.9 or later using `python3 -I check.py`. [Source](check.py) · [Schedule](.github/workflows/pages.yml)

## License

Apache-2.0. See [LICENSE](LICENSE).
