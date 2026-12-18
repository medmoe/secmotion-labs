# Worked answers

## The links

| # | Host | Owner | Log in? | Why |
|---|---|---|---|---|
| 1 | `shop.bytebakery.example` | `bytebakery.example` | yes | Byte Bakery, over HTTPS |
| 2 | `bytebakery.example` | `bytebakery.example` | yes | Byte Bakery, over HTTPS |
| 3 | `shop.bytebakery.example.verify-account.example` | `verify-account.example` | no | owned by verify-account.example |
| 4 | `help.example` | `help.example` | no | owned by help.example |
| 5 | `198.51.100.99` | `198.51.100.99` | no | owned by 198.51.100.99 |
| 6 | `cdn.bytebakery.example` | `bytebakery.example` | yes | Byte Bakery, over HTTPS |
| 7 | `bytebakery-example.example` | `bytebakery-example.example` | no | owned by bytebakery-example.example |
| 8 | `shop.bytebakery.example` | `bytebakery.example` | no | Byte Bakery, but not HTTPS |
| 9 | `pay.bytebakery.example` | `bytebakery.example` | yes | Byte Bakery, over HTTPS |
| 10 | `www.bytebakery.example.example` | `example.example` | no | owned by example.example |

Link 9: the host `pay.bytebakery.example` decides where you go. Everything after `?` is the query, data handed to Byte Bakery's page; `stats.example` is just text in it.

## The visit

| Step | Host | Cookie sent? | Why |
|---|---|---|---|
| 1 | `shop.bytebakery.example` | no | not yet: the cookie arrives with this request's response, so the first request goes without. |
| 2 | `stats.example` | no | `stats.example` is another company's host. The shop's cookie goes back only to the shop. |
| 3 | `cdn.bytebakery.example` | no | `cdn.bytebakery.example` is Byte Bakery's, but it is a different host from the one that set the cookie. |
| 4 | `shop.bytebakery.example` | yes | `shop.bytebakery.example` set the cookie in step 1, so the browser adds `Cookie: session=…` by itself. |
| 5 | `pay.bytebakery.example` | no | `pay.bytebakery.example` is the same company but a different host. The cookie goes back only to the exact host that set it. |
| 6 | `shop.bytebakery.example.verify-account.example` | no | this host is owned by `verify-account.example`, not Byte Bakery, so it gets no cookie. That is why a fake page asks for your password: it cannot borrow your session. |

Whoever holds the session cookie is Alice, which is why it stays with one host, and why it should only ever travel over HTTPS.
