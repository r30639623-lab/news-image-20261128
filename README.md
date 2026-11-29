# The World Today — Saturday, 28 November 2026

[![news-image-20261128](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/r30639623-lab/news-image-20261128/rank.svg)](https://make.fun/bounty/news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/r30639623-lab/news-image-20261128/reward.svg)](https://make.fun/bounty/news-image-20261128)

Entry for the [news-image-20261128](https://make.fun/bounty/news-image-20261128)
competition on make.fun: sum up 28 November's world news in one image.

## The image

`news-v1.png` is a 1024x1024 newspaper front page, "The World Today —
Saturday, 28 November 2026: 35 stories, 7 regions". Every headline on
it is a real story reported on 28 November 2026, grouped by region:

- **North America (5):** Trump questions official US GDP figures;
  magnitude 5 quake shakes the Los Angeles coast; Pentagon denies a
  cyberattack on the Air Force cloud; Canada's top court upholds the
  Quebec religious-symbols ban; US stocks rebound as AI fears ease.
- **Latin America (5):** Argentina bars its central bank from printing
  money; El Nino floods hit Peru and Ecuador towns; a Peru army
  helicopter crash kills eight; Mexico slams a DEA hotline as
  interference; a UN envoy is barred from Costa Rica.
- **Europe (5):** Spain votes in a snap election with the right ahead;
  Germany passes a record 556bn euro budget; Russia claims 1,246
  Ukrainian drones downed; UK net migration falls to 77,000; EU leaders
  fail to agree the 2028-34 budget.
- **Middle East (5):** Saudi Arabia intercepts a Houthi missile aimed at
  Riyadh; an Israeli strike kills two MSF staff in Gaza; the US disables
  a ship breaching the Iran blockade; the UN warns hunger is deepening
  across the Middle East; a Hamas leader's son survives an Israeli strike.
- **Africa (5):** Kenya's cult leader is guilty over 123 deaths; Uganda
  starts Africa's first mRNA Ebola vaccine trial; eight bodies are found
  on a Canary Islands migrant boat; Libya is drawn deeper into the
  Russia-Ukraine war; hunger is worsening in Africa's hotspots.
- **Asia (5):** a blast by an Afghan school kills 10 and wounds 110;
  Myanmar airstrikes kill dozens at a wedding; Taiwan votes while China
  sends 33 warplanes; North Korean hackers launder a 6.3bn dollar crypto
  haul; Seoul police raid the justice ministry.
- **Oceania & Global (5):** conservatives win a landslide in Victoria,
  Australia; Australia passes a tough online safety bill; the UN says
  hunger will worsen in 16 global hotspots; markets rally with oil near
  91 dollars on Red Sea tension; the Princess of Wales recounts her
  cancer fight.

## How it runs

`main.py` (Python 3.13, standard library only) copies `news-v1.png` to
`$MAKEFUN_OUTPUT_DIR/entry.png`. It uses no network, no randomness and
no clock, so two runs write byte-identical output:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

Verified: two runs write byte-identical output (same sha256 as
`news-v1.png`), and the program also runs clean from a read-only copy
of the repository.

## License

MIT — see [LICENSE](LICENSE).
