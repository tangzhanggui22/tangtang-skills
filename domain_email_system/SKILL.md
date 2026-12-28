# Domain Email System

## Verify the domains before you promise anything

- List every domain in the hosting account and identify which ones the user actually means, because a hosting dashboard does not show which free domains are permanent, long dated or about to expire.

- Check expiry and ownership at the original registrar or free provider, not only in the DNS host, and get a screenshot from the user when only their provider account shows the term.

- Check whether each domain can be hosted at all before you plan around it, since some free subdomains cannot be delegated to an outside DNS host and can only take mail records at their own provider.

- Verify sending eligibility before the user registers with a sending service, because free subdomains are often rejected for sending and a short dated domain may not be worth building sending on at all.

- State the cost, card requirement and free tier limits of each part before the user signs up or sets a password, and let a short expiry drop the sending half rather than building on it.

- Explain the difference between an address management panel, forwarding to an existing inbox and a true webmail login in plain words before building, so the user chooses the thing they actually pictured.

## Build receive first and protect the mail flow

- Set up receiving and forwarding to an inbox the user already reads before any web inbox or sending work, so mail is never lost while the nicer layers are built.

- Turn on catch all routing so any prefix on the domain receives mail without creating each address, and say plainly that generated address lists are then just lists, not accounts that need creating.

- Keep the forwarding copy running when you cut receiving over to a web inbox, and remove it only after test mail proves the new inbox catches everything.

- Treat catch all in the routing layer and catch all inside a webmail app as two separate switches, because mail can forward correctly while the webmail app still rejects prefixes that have no account inside it.

- Label a panel or webmail interface as a shell until real mail lands in it, and never present a finished looking interface as a working mailbox.

## Add sending without breaking receiving or losing passwords

- Point one domain's mail records at one provider only. Adding a sending provider to a domain that already receives through catch all routing replaces that receiving, so dedicate a separate domain to sending mailboxes and leave the receiving domains untouched.

- Add every record the sending provider lists, usually MX, SPF, DKIM and DMARC, exactly as shown, then verify each one on public DNS rather than trusting the panel display. When public DNS is correct but the provider still reports the records not found, wait and recheck instead of re-adding or changing records, because provider detection can lag well behind propagation.

- Treat a promotional free plan claim as unconfirmed until the account itself shows the plan. When the dashboard has no plan or billing page, report the docs claim, the limits and that no payment was taken, and say plainly that the plan name cannot be confirmed inside the account.

- Check the password model before creating a batch of mailboxes or promising any password scheme. Confirm whether creation and admin reset allow a custom or shared password, or only auto generated passwords shown once.

- When passwords are auto generated and shown once, create or reset one mailbox at a time and keep the popup open until the user confirms that password is saved. Track confirmed and unconfirmed saves per mailbox, because handing back the browser or the user closing it confirms nothing, and never declare every mailbox usable while some saves are unconfirmed. Name the reset path for the unconfirmed ones instead.

## Prove it with real test mail

- Send test mail from an outside account to a prefix that was never created on each domain, and confirm it arrives in every destination the user will read.

- Read the bounce message when a test fails and fix the layer it names, instead of resending the same test and hoping.

## Hand over a tool that runs without you

- Give the plain copyable web address as text in the same message as any card or link, every time, because a card alone leaves the user asking where the address is.

- Say plainly what keeps running when the assistant is offline, what works from another computer, and which changes still need the assistant, such as adding a domain or changing forwarding.

- Guide the user's own clicks one step per message and confirm each screenshot before the next step, naming the exact field and warning about lookalike fields such as build variables beside runtime variables.

- Generate bulk address lists in the pattern the user asked for, show a few examples first when the pattern matters, and spread the list across the working domains.

- Generate addresses only on domains the user controls and for the user's own receiving, never as fake identities, spam senders or a way around another service's verification or account limits.

- Keep secrets the user sets in the provider's secret fields, have the user type them, and never ask for them in chat.

- Warn the user once, briefly, when a verification link or password lands in chat, and have them open it themselves instead of using or storing it.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Websites

- [Cloudflare dashboard](https://dash.cloudflare.com/) for DNS hosting, email routing and worker based webmail deployment. Carry the exact domain names into `browser.browse` and verify routing rules, catch all state and the deployed address there.

## Alternatives for better results

- Stay with forwarding only when the user already lives in one inbox, and add webmail only when they want to read or reply under the domain address itself.

- Put the webmail on a long dated domain the user controls rather than the shortest lived free name, so the address they memorise survives.
