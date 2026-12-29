# Meta Ads Kit

Make your own Meta video ads with Claude, find what's wrong with them before you pay to film, then see which ones bring clients.

Made by Mark Kentwell, a business owner who got tired of paying to find out if an ad was any good. It's a general version of the system in his YouTube episode, built to learn **your** business.

## The steps

| Step | Skill | What you get |
|---|---|---|
| 1. Set up | `ad-setup` | Ten questions, one at a time, about your business, client, offer, voice, numbers and rules. Saved as one page: `AD-BRAIN.md` |
| 2. Script | `ad-script` | Twenty hooks to choose five from, one script with two endings, on-screen text and the Meta copy |
| 3. Score | `ad-score` | Ten marks out of 10, two gates, and the exact lines to fix first |
| 4. Shoot | `ad-shoot` | A one page shot list for the gear you've got |
| 5. Edit | `ad-edit` | An edit plan for you, your editor or Claude, and a final check |
| 6. Measure | `funnel-dashboard` (its own plugin) | A page that follows people from your ad to becoming a client. Works with Meta Ads, HubSpot, another CRM or a typed list. [Read more](plugins/funnel-dashboard/README.md) |

Every mistake you catch becomes a rule in your ad brain, so the next ad starts ahead of this one.

## Install

**Claude Code (best).** Make a folder for your ads, open Claude Code in it, and run:

```
/plugin marketplace add markkentwell-presence/meta-ads-kit
/plugin install meta-ads-kit@meta-ads-kit
/plugin install funnel-dashboard@meta-ads-kit
```

Then say **"set up my ads"**.

**The Claude app.** Download [`downloads/meta-ads-kit.zip`](downloads/meta-ads-kit.zip). In Claude, open **Plugins**, choose **Add**, then **Upload plugin**, and pick the ZIP. Do the same with [`downloads/funnel-dashboard.zip`](downloads/funnel-dashboard.zip) when you're ready to measure. Skills need code execution switched on in your settings. Work inside a Project, and add your `AD-BRAIN.md` to its files so every chat starts with it.

**ChatGPT, Gemini, Grok, or a plain Claude Project.** Add [`META-ADS-KIT-ONE-FILE.md`](downloads/META-ADS-KIT-ONE-FILE.md) to the project's files and say **"Follow the Meta Ads Kit. Set up my ads."**

## What to say

- "Set up my ads. Here's my website."
- "Write an ad for [client] about [offer]."
- "Score this script. Be hard on it."
- "That's better? Score it against the last one."
- "I'm filming at 2 pm with my phone. What do I shoot?"
- "Write the brief for my editor."
- "That line's wrong. Make it a rule."
- "Build my funnel dashboard."

## The prompts from the video

No install needed. Paste them into any AI.

1. **Set up.** "Ask me ten questions, one at a time. My client, my offer, how I talk, where my numbers come from, and what I'm not allowed to say. Don't write anything until you've finished."
2. **Check the numbers.** "List every number in this ad, and tell me where each one came from. If you can't find it, take it out."
3. **Score it.** "Mark every check. Tell me why it lost each point. If a number's got no source, or there's a claim I can't back up, cap it at six." Paste in [the scorecard](plugins/meta-ads-kit/skills/ad-score/references/scorecard.md) with it.

## The scorecard

| Script | Production | Edit |
|---|---|---|
| Client | Sound | Look |
| Offer | Picture | Flow |
| Hook | | Reads on mute |
| Proof | | |
| Voice | | |

**The five checks from the video** are Client, Offer, Voice and the two gates. They're the quick version. The full card adds the rest.

**Two gates.** Numbers: can you show the source? Sign off: are you allowed to say it? Fail either one and the ad is capped at 6.

**One rule.** A new version that scores lower never replaces the old one.

There's a worked example, for a made-up business, in [`example/`](example/). It went from 7.7 to 8.5 over four versions, and the notes say what's still holding it back.

## What it doesn't do

- It doesn't run your ads or touch your ad account.
- A score isn't a forecast. It tells you an ad is ready to test. Your cost per client tells you if it worked.
- It isn't legal, financial or medical advice. If your industry is regulated, a qualified person has the final say.
- AI makes mistakes. Check every claim before you publish it.

## Your information

Your `AD-BRAIN.md` lives in your own folder or project. Nothing in this kit sends it to Mark. It holds your prices and margins, so don't put it in a public repo.

## Credits

The hook patterns are adapted from Sabrina Ramonov's [ContentSkills](https://github.com/blotato/contentskills), under the MIT licence. The thinking owes a lot to the published work of Alex Hormozi and Allan Dib. None of them has reviewed or endorsed this kit. Details in [THIRD-PARTY-NOTICES.md](THIRD-PARTY-NOTICES.md).

Free to use, change and share under the [MIT licence](LICENSE).
