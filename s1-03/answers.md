# Worked answers

| # | From domain | SPF (for) | DKIM (d=) | DMARC | Provider | Really Byte Bakery? |
|---|---|---|---|---|---|---|
| 1 | `bytebakery.example` | pass (`bytebakery.example`) | pass (`bytebakery.example`) | pass | delivered | yes |
| 2 | `bytebakery.example` | pass (`login-check.example`) | pass (`login-check.example`) | fail | rejected | no |
| 3 | `bytebakery.example` | pass (`mailer.example`) | pass (`bytebakery.example`) | pass | delivered | yes |
| 4 | `xn--bytebkery-4yh.example` | pass (`xn--bytebkery-4yh.example`) | pass (`xn--bytebkery-4yh.example`) | pass | delivered | no |
| 5 | `bytebakkery.example` | pass (`bytebakkery.example`) | none (`-`) | none | delivered | no |

- Email 1: From `bytebakery.example` and DMARC passes (SPF aligned with bytebakery.example).
- Email 2: From claims `bytebakery.example`, but SPF and DKIM passed for `login-check.example`, not Byte Bakery: DMARC fails.
- Email 3: From `bytebakery.example` and DMARC passes (DKIM aligned with bytebakery.example).
- Email 4: From is `xn--bytebkery-4yh.example`: punycode for a name with a Cyrillic letter. Everything passes, for Mallory's own domain.
- Email 5: From is `bytebakkery.example`: a doubled letter. It passes SPF for its own domain.
