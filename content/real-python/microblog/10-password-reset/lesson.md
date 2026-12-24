---
title: "Microblog 10: password reset"
summary: A mail with a link that proves who you are, works for an hour, and works once. Five functions are missing.
order: 10
project: microblog
step: missing
files: [app/passwords.py, app/mail.py, app/__init__.py, app/templates/login.html, app/templates/mail/reset_password.txt, .gitignore]
run: flask run
hints:
  - "Connect first: `passwords` in the last import of `app/__init__.py`, a line `outbox/` in `.gitignore`, and in `login.html` a link with `url_for('reset_request')`."
  - "`make_token` is one line: `return signer().dumps([user.id, fingerprint(user)])`."
  - "`user_from_token`: `try:` with `user_id, mark = signer().loads(token, max_age=TOKEN_SECONDS)`, and `except BadData: return None`. Then `db.session.get(User, user_id)`. Return `None` when there is no user, or when `hmac.compare_digest(mark, fingerprint(user))` is false."
  - "`send_reset_mail`: `url = url_for(\"reset_password\", token=make_token(user), _external=True)`, then `text = render_template(\"mail/reset_password.txt\", user=user, url=url)`, then `send_mail(user.email, \"Reset your password\", text)`."
  - "`request_reset` looks the user up with `sa.select(User).where(User.email == email)` and calls `send_reset_mail(user)` only when there is one. `change_password` calls `set_password` from step 5, then commits."
---

## What you'll learn

People forget passwords, and the app cannot tell them: it only has a hash. So
it sends a link to their mail address. Whoever can read that mail is believed
to be the owner. This one link opens an account without a password, so it has
to be made with care.

After this step you can:

- make a link that nobody can forge;
- let it expire, and let it work once;
- send mail from an app, and test it without a mail server;
- keep a page from telling strangers who has an account.

Builds on: step 5, *Logins*, and Python Beginner's *Errors and
exceptions*.

This step covers mail as text to one person. Slow work in the background comes
in step 14, *Background jobs*.

## Chapter 0: the words in this step

| Term | Meaning |
|---|---|
| **token** | here: the text in the link that proves the app made it |
| **sign** | to add a code that only the owner of the secret key can work out |
| **forge** | to make a false one that passes for real |
| **expire** | to stop being valid after some time |
| **fingerprint** | a short value that changes when the thing it is made from changes |
| **SMTP** | the way mail servers hand mail to each other |

---

## What the link must do

A bad first idea is `/reset_password?user=5`. Anyone could change the 5. The
link has to answer four questions:

| Question | Answer |
|---|---|
| Whose password? | the user's id is in it |
| Did our app make it? | it is signed |
| Is it recent? | the time is in it |
| Was it used already? | a fingerprint of the old password is in it |

## Signing

You met signed data in step 5: the session cookie. The library behind it,
itsdangerous, signs any value:

```python
from itsdangerous import BadData, URLSafeTimedSerializer

signer = URLSafeTimedSerializer("the secret key", salt="parcel")
token = signer.dumps(["parcel", 17])
# WyJwYXJjZWwiLDE3XQ.aUuK3w.1fSx0d...

signer.loads(token, max_age=60)       # ['parcel', 17], for one minute
signer.loads(token + "x", max_age=60) # raises BadData
```

The token has three parts: the value, the time and the signature. Change one
character in any of them, and the signature no longer fits. To make a new one
you would need the secret key.

`salt` here is a name for the purpose. A token made for parcels is refused
where one for passwords is expected, although the key is the same.

> Try it: in `flask shell`, run
> `import base64; base64.urlsafe_b64decode("WyJwYXJjZWwiLDE3XQ==")`. What does
> this tell you about secrets in a token?

**Signed is not secret.** Anyone can read what is inside. They cannot change
it.

## Working once

An hour is a long time. The mail may lie in a shared inbox, or the address may
stay in the browser's history. After the password has changed, the link should
be dead.

You could store each token in the database and cross it out. There is a
neater way. `fingerprint(user)` is a short value worked out from the stored
hash. The token holds it, and when the password changes, the user's
fingerprint does too. Then the two no longer match. Nothing needs to be stored.

Compare them with `hmac.compare_digest(a, b)` and not with `==`. The operator
stops at the first different character, so its speed says how much was right.
`compare_digest` always takes the same time.

## Saying nothing

Suppose the page said "There is no account with this address". Anyone could
then test a list of addresses against your site. So the page says the same in
both cases. `request_reset` returns nothing, and its caller cannot tell either.

## Mail without a mail server

`app/mail.py` is finished. With the setting `MAIL_SERVER` it hands the mail to
that server. Without it, each mail becomes a file in the folder `outbox/`. So
you can see every mail, and no practice mail reaches a stranger.

Read the newest one with:

```bash
cat "outbox/$(ls outbox | tail -1)"
```

These files hold links that work. Add `outbox/` to `.gitignore`, or a commit
would share them.

In a page, `url_for` gives a path such as `/login`. In a mail there is no
page, so the link needs the machine too. `_external=True` adds it.

## Your turn

Connect the file:

- `app/__init__.py`: import `passwords` at the end, with the others.
- `app/templates/login.html`: a link to `/reset_password`, whose view function
  is named `reset_request`.
- `.gitignore`: a line `outbox/`.

Then write the five functions in `app/passwords.py`:

- `make_token`, `user_from_token`, `send_reset_mail`, `request_reset` and
  `change_password`.

Press **Run**, then **Open app**. Register with a made-up address, log out,
and ask for a new password. Open the link from `outbox/`, and then open it a
second time. Then press **Check**. You pass when every test passes.

## Key points

- A signed token can be read by anyone, and changed by nobody without the key.
- Give it an age limit and tie it to the old password, so it works once.
- Answer the same whether an account exists or not.
- On your own machine, mail goes to a folder that Git leaves out.

Next: step 11, *Blueprints*, where the app gets a better shape before it grows
further.
