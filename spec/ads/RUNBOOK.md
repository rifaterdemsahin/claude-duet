# YouTube ad launch runbook (MASTER_SPEC §6.2)

How a capped cold-audience YouTube ad goes from the `/ads` plan to a live campaign. First run: **Claude Duet**, video `BWLZbg5IXcU`, 14 Dec 2026. The launch record with screenshots is `public/data/ads-launch.json`, shown on `/ads` under **🚀 Launch log**.

## Route: Claude in Chrome, not the Google Ads API

| | Claude in Chrome (used) | Google Ads API |
|---|---|---|
| Secrets | none: uses your signed-in Chrome | developer token, OAuth client id + secret, refresh token, login customer id |
| Approval | none | developer token needs Google's Basic access review (days) [CONFIRM] |
| Video campaigns | everything in the UI | creating Video campaigns through the API is limited [CONFIRM per API version] |
| Repeatable | this runbook + launch log | code |

**Decision:** Chrome. No secrets are needed, so nothing goes to Azure Key Vault. If the API route is ever taken, store the five values above in the vault (`google-ads-developer-token`, `google-ads-client-id`, `google-ads-client-secret`, `google-ads-refresh-token`, `google-ads-login-customer-id`), read them into the environment at run time (`az keyvault secret show --vault-name <vault> --name <name> --query value -o tsv`), and never write them to files.

## Before you start (✋ = the owner, by hand)

1. `/ads` → set the plan (video, cap in the **account currency**, dates, countries, keywords) → 💾 Save.
2. Check the video is public and embeddable: the 🤖 row on the readiness card, or
   `curl -s "https://www.youtube.com/oembed?format=json&url=<video-url>"` → HTTP 200.
3. ✋ Google Ads account exists with a payment method. Note the **account currency** (this account bills in TRY), and convert the USD cap *down* so it stays at or under the cap at any recent rate.
4. ✋ Decide whether Claude may click **Create campaign** (it spends money). Claude asks once with the exact cap and dates.

## Steps (in Chrome, `ads.google.com`)

1. **Pick the account** (`/nav/selectaccount`): the active one, never a cancelled one.
2. **Link the YouTube channel:** Tools → Data manager → YouTube → Link channel → pick the channel → **Connect directly to this Google Ads account** (not a new Business Manager) → keep *Your YouTube audience segments* on → Link. Tick `link` on `/ads`.
   - **If the channel isn't listed** (the Ads login doesn't own it), search suggestions can show *unrelated* channels with a similar name: never pick one without matching its subscriber and video count. Link from the channel side instead: YouTube Studio (channel owner) → Settings → Channel → Advanced settings → **Link account** → link name + customer ID → Done → Save, then in Google Ads → Data manager → YouTube → **Received** → View request → Approve.
3. **New campaign:** objective **YouTube reach, views and engagements** → goal **Video views** → type **Video**.
4. **Campaign name:** exactly the plan's `campaignName` (`claude-duet · min-spend`). The spend guard finds it by this name.
5. **Ad formats:** in-feed only (untick skippable in-stream and Shorts).
6. **Locations:** *Enter another location* → include each country (UK, US, IE, CA, AU). **Languages:** English.
7. **Budget and dates:** **Campaign total** = the cap (₺190), end date = start + 5 days. Google shows the daily equivalent (₺31.67/day for 6 days).
8. **Networks:** YouTube only; untick *Video partners on the Google Display Network*.
9. **EU political ads:** No.
10. **Demographics:** ages 25–54. **Keywords:** the plan's 3–6 keywords.
11. **Video ad:** paste the video URL → **AI label**: *Label this asset as created or edited with AI* when the video uses AI voice or art → final URL (the channel) → long headline + description from the plan → business name of 25 characters or fewer. Untick *Get vertical versions of your videos*.
12. **Bid:** target CPV = the plan's `maxCpv` in account currency (₺1.20). Ignore the "bid too low" hint: the total cap is what limits spend.
13. ✋ **Confirm that it's you:** Google re-authenticates before saving (triggered by the final URL). Passkey-only fails while Workspace **Skip passwords** is off; see [`GOOGLE_PASSKEYS.md`](GOOGLE_PASSKEYS.md).
14. **Create campaign** (spends money; only with the owner's yes for this exact cap and these dates).
15. **Exclude your own audience** (after creation): Campaign → Audiences → **Exclusions** → Your data → YouTube users: *subscribers of the channel* and *viewers of any video* → Save. If the account has no YouTube segments yet, create them first: Tools → Shared library → Audience manager → + → YouTube users → channel → *Subscribe to the channel* (and a second one: *View any video*) → 540 days → keep the 30-day pre-fill. Brand-new segments can fail to save as exclusions ("An error occurred, please try again or check your targeting options") while they populate; retry a few hours later. Until then the first hours can reach some existing viewers.
16. **Spend guard:** Tools → Bulk actions → Scripts → ➕ → paste `GET /api/ads/guard.js` → Authorize (✋) → Preview → Run → Frequency **Hourly**. Tick `guard` and `hourly` on `/ads`.
17. **Record:** add the step and screenshot to `public/data/ads-launch.json`, tick the matching steps on `/ads`.
18. **After the end date:** YouTube Studio → Analytics → Traffic source *YouTube advertising* → fill **Results** on `/ads`.

## Reuse for the next video

Copy `public/data/ads-launch.json` to a new launch, change the video, name and cap, and follow these steps. Screenshots go to `public/ads/shots/<launch-id>/NN-<step>.png`. Leave out email addresses, card digits and account IDs.
