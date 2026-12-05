# Jeff's phrasing cheat sheet

Written 2026-12-05 from `jeff-phrasing.py` in the Plover config folder. Every example below was produced by running the file's own `lookup` with the stroke shown or implied (a stroke that returned nothing is left out). Jeff's dictionary has the highest priority after `user.json`, so a phrasing stroke beats any other dictionary's entry for the same stroke.

## How a stroke is built

Left hand and thumbs choose the words around the verb, the right hand chooses the verb:

`starter` + `A` / `O` (middle) + `*` + `E` / `U` + `F` (structure) + `ender` (verb, right hand)

Example: `SWR` (I) + `AO` (will) + `-G` (go) = `SWRAOG` = **I will go**. With no vowel or `*` in the stroke the ender needs a hyphen: `SWR-G`. Add `D` to the ender for past tense: `SWR-GD` = I went (a few verbs use `DZ` or `SZ` instead; the verb table below lists the real ender). Add `T` for the verb's extra word (go to, want to, know that): `SWR-GT` = I go to.

## Starters (left hand)

| Stroke | Word | Example with `-G` |
|---|---|---|
| `SWR` | I | `SWR-G` I go |
| `KPWR` | you | `KPWR-G` you go |
| `KWHR` | he | `KWHR-G` he goes |
| `SKWHR` | she | `SKWHR-G` she goes |
| `KPWH` | it | `KPWH-G` it goes |
| `TWR` | we | `TWR-G` we go |
| `TWH` | they | `TWH-G` they go |
| `STKH` | this | `STKH-G` this goes |
| `STWH` | that | `STWH-G` that goes |
| `STHR` | there (singular) | `STHR-G` there goes |
| `STPHR` | there (plural) | `STPHR-G` there go |
| `STKPWHR` | none, 3rd person singular | `STKPWHR-G` goes |
| `STWR` | none, plural | `STWR-G` go |

`STHR` and `STPHR` (there) only take some enders (be, come, go, happen, have, live, may, must, just, need, really, seem, use). A starter with no word (`STKPWHR`, `STWR`) gives the bare verb: `STWR-G` go, `STKPWHR-G` goes. With `U` the two blank starters give an infinitive: `STWRUG` to go (`SWRUG` is a question instead: do I go).

## Middle: `A`, `O`, `*` (after the starter)

| Keys | Present | Past |
|---|---|---|
| (none) | do / does (only shows with `U`: do I go) | did |
| `*` | don't | didn't |
| `A` | can | could |
| `A*` | can't | couldn't |
| `O` | shall | should |
| `O*` | shall not | shouldn't |
| `AO` | will | would |
| `AO*` | won't | wouldn't |

The past forms come from adding `D` to the ender: `SWRAOGD` = I would go.

## Middle x structure matrix

Starter `SWR` (I), verb `G` (go). Rows are the middle keys, columns the structure keys (`E` `U` `F` after the star). Stroke = `SWR` + middle + `*` (if any) + structure + `G`, with the hyphen rule above.

| Middle | (none) | `F` | `E` | `EF` | `U` | `UF` | `EU` | `EUF` |
|---|---|---|---|---|---|---|---|---|
| (none) | I go | I have gone | I am going | I have been going | do I go | I just go | I still go | I never go |
| `*` | I don't go | I haven't gone | I am not going | I haven't been going | don't I go | I just don't go | I still don't go | I don't even go |
| `A` | I can go | I can have gone | I can be going | I can have been going | can I go | I can just go | I can still go | I can never go |
| `A*` | I can't go | I can't have gone | I can't be going | I can't have been going | can't I go | I just can't go | I still can't go | I can't even go |
| `O` | I shall go | I shall have gone | I shall be going | I shall have been going | shall I go | I shall just go | I shall still go | I shall never go |
| `O*` | I shall not go | I shall not have gone | I shall not be going | I shall not have been going | shall not I go | I just shall not go | I still shall not go | I shall not even go |
| `AO` | I will go | I will have gone | I will be going | I will have been going | will I go | I will just go | I will still go | I will never go |
| `AO*` | I won't go | I won't have gone | I won't be going | I won't have been going | won't I go | I just won't go | I still won't go | I won't even go |

Meaning of the structure keys: `E` = be (-ing), `F` = have (past participle), `EF` = have been (-ing), `U` = question (inverts), `UF` = just, `EU` = still, `EUF` = never (`even` with `*`).

## Short forms: conjunction + pronoun in one stroke

A conjunction starter (with its vowel key) plus a pronoun key (`E` he, `*E` she, `U` you, `*U` they, `EU` I, `*EU` we, `*` it) gives "conjunction + pronoun + verb". Examples with `-G`:

| Conjunction | Stroke part | Example | Result |
|---|---|---|---|
| that | `STHA` | `STHAEG` | that he goes |
| if | `STPA` | `STPAEG` | if he goes |
| when | `SWH` | `SWHEG` | when he goes |
| what | `SWHA` | `SWHAEG` | what he goes |
| where | `SWHR` | `SWHREG` | where he goes |
| who | `SWHO` | `SWHOEG` | who he goes |
| why | `SWHAO` | `SWHAOEG` | why he goes |
| but | `SPWH` | `SPWHEG` | but he goes |
| for | `STPR` | `STPREG` | for he goes |
| and | `SKP` | `SKPEG` | and he goes |

Add `F` for have: `STPAEFG` = if he has gone.

## Verbs (enders)

Each row is the ender (right hand, written after the hyphen), the result after `I` (`SWR` + ender) and after `he` (`KWHR` + ender). `D` makes it past, `T` adds the extra word, `Z` / `S` appear in some past and extended forms; these are fixed per ender, so use the table.

| Ender | I ... | he ... |
|---|---|---|
| `-` (no ender) | I | he |
| `-D` | I | he |
| `-B` | I am | he is |
| `-BT` | I am a | he is a |
| `-RB` | I ask | he asks |
| `-RBD` | I asked | he asked |
| `-RPBGD` | I became | he became |
| `-RPBGTD` | I became a | he became a |
| `-RPBG` | I become | he becomes |
| `-RPBGT` | I become a | he becomes a |
| `-BL` | I believe | he believes |
| `-BLT` | I believe that | he believes that |
| `-BLD` | I believed | he believed |
| `-BLTD` | I believed that | he believed that |
| `-RBLG` | I call | he calls |
| `-RBLGD` | I called | he called |
| `-BGD` | I came | he came |
| `-BGTD` | I came to | he came to |
| `-BGS` | I can | he can |
| `-RZ` | I care | he cares |
| `-RDZ` | I cared | he cared |
| `-PBGZ` | I change | he changes |
| `-PBGDZ` | I changed | he changed |
| `-BG` | I come | he comes |
| `-BGT` | I come to | he comes to |
| `-RBGZ` | I consider | he considers |
| `-RBGDZ` | I considered | he considered |
| `-BGSZ` | I could | he could |
| `-RPD` | I did | he did |
| `-RPTD` | I did it | he did it |
| `-RP` | I do | he does |
| `-RPT` | I do it | he does it |
| `-PGS` | I expect | he expects |
| `-PGTS` | I expect that | he expects that |
| `-PGSZ` | I expected | he expected |
| `-PGTSDZ` | I expected that | he expected that |
| `-LT` | I feel | he feels |
| `-LTS` | I feel like | he feels like |
| `-LTD` | I felt | he felt |
| `-LTSDZ` | I felt like | he felt like |
| `-PBLG` | I find | he finds |
| `-PBLGT` | I find that | he finds that |
| `-RG` | I forget | he forgets |
| `-RGT` | I forget to | he forgets to |
| `-RGD` | I forgot | he forgot |
| `-RGTD` | I forgot to | he forgot to |
| `-PBLGD` | I found | he found |
| `-PBLGTD` | I found that | he found that |
| `-GDZ` | I gave | he gave |
| `-GS` | I get | he gets |
| `-GTS` | I get to | he gets to |
| `-GZ` | I give | he gives |
| `-G` | I go | he goes |
| `-GT` | I go to | he goes to |
| `-GSZ` | I got | he got |
| `-GTSDZ` | I got to | he got to |
| `-TD` | I had | he had |
| `-TSDZ` | I had to | he had to |
| `-PZ` | I happen | he happens |
| `-PDZ` | I happened | he happened |
| `-T` | I have | he has |
| `-TS` | I have to | he has to |
| `-PG` | I hear | he hears |
| `-PGT` | I hear that | he hears that |
| `-PGD` | I heard | he heard |
| `-PGTD` | I heard that | he heard that |
| `-RPS` | I hope | he hopes |
| `-RPTS` | I hope to | he hopes to |
| `-RPSZ` | I hoped | he hoped |
| `-RPTSDZ` | I hoped to | he hoped to |
| `-PLG` | I imagine | he imagines |
| `-PLGT` | I imagine that | he imagines that |
| `-PLGD` | I imagined | he imagined |
| `-PLGTD` | I imagined that | he imagined that |
| `-PBLGSZ` | I just | he just |
| `-PBLGTSDZ` | I just | he just |
| `-PBGS` | I keep | he keeps |
| `-PBGSZ` | I kept | he kept |
| `-PBD` | I knew | he knew |
| `-PBTD` | I knew that | he knew that |
| `-PB` | I know | he knows |
| `-PBT` | I know that | he knows that |
| `-RPBS` | I learn | he learns |
| `-RPBTS` | I learn to | he learns to |
| `-RPBSZ` | I learned | he learned |
| `-RPBTSDZ` | I learned to | he learned to |
| `-LGZ` | I leave | he leaves |
| `-LGDZ` | I left | he left |
| `-LS` | I let | he lets |
| `-LSZ` | I let | he let |
| `-BLG` | I like | he likes |
| `-BLGT` | I like to | he likes to |
| `-BLGD` | I liked | he liked |
| `-BLGTD` | I liked to | he liked to |
| `-LZ` | I live | he lives |
| `-LDZ` | I lived | he lived |
| `-L` | I look | he looks |
| `-LD` | I looked | he looked |
| `-LG` | I love | he loves |
| `-LGT` | I love to | he loves to |
| `-LGD` | I loved | he loved |
| `-LGTD` | I loved to | he loved to |
| `-RPBLD` | I made | he made |
| `-RPBLTD` | I made a | he made a |
| `-RPBL` | I make | he makes |
| `-RPBLT` | I make a | he makes a |
| `-PL` | I may | he may |
| `-PLT` | I may be | he may be |
| `-PBL` | I mean | he means |
| `-PBLT` | I mean to | he means to |
| `-PBLD` | I meant | he meant |
| `-PBLTD` | I meant to | he meant to |
| `-PLD` | I might | he might |
| `-PLTD` | I might be | he might be |
| `-PBLS` | I mind | he minds |
| `-PBLSZ` | I minded | he minded |
| `-PLZ` | I move | he moves |
| `-PLDZ` | I moved | he moved |
| `-PBLGS` | I must | he must |
| `-PBLGTS` | I must be | he must be |
| `-RPG` | I need | he needs |
| `-RPGT` | I need to | he needs to |
| `-RPGD` | I needed | he needed |
| `-RPGTD` | I needed to | he needed to |
| `-PS` | I put | he puts |
| `-PSZ` | I put | he put |
| `-PTS` | I put it | he puts it |
| `-PTSDZ` | I put it | he put it |
| `-RD` | I ran | he ran |
| `-RS` | I read | he reads |
| `-RSZ` | I read | he read |
| `-RLS` | I realize | he realizes |
| `-RLTS` | I realize that | he realizes that |
| `-RLSZ` | I realized | he realized |
| `-RLTSDZ` | I realized that | he realized that |
| `-RLG` | I really | he really |
| `-RLGD` | I really | he really |
| `-RL` | I recall | he recalls |
| `-RLD` | I recalled | he recalled |
| `-RPLS` | I remain | he remains |
| `-RPLSZ` | I remained | he remained |
| `-RPL` | I remember | he remembers |
| `-RPLT` | I remember that | he remembers that |
| `-RPLD` | I remembered | he remembered |
| `-RPLTD` | I remembered that | he remembered that |
| `-R` | I run | he runs |
| `-BSZ` | I said | he said |
| `-BTSDZ` | I said that | he said that |
| `-SZ` | I saw | he saw |
| `-BS` | I say | he says |
| `-BTS` | I say that | he says that |
| `-S` | I see | he sees |
| `-PLS` | I seem | he seems |
| `-PLTS` | I seem to | he seems to |
| `-PLSZ` | I seemed | he seemed |
| `-PLTSDZ` | I seemed to | he seemed to |
| `-BLS` | I set | he sets |
| `-BLSZ` | I set | he set |
| `-RBL` | I shall | he shall |
| `-RBLD` | I should | he should |
| `-RBZ` | I show | he shows |
| `-RBDZ` | I showed | he showed |
| `-RBT` | I take | he takes |
| `-RLT` | I tell | he tells |
| `-PBG` | I think | he thinks |
| `-PBGT` | I think that | he thinks that |
| `-PBGD` | I thought | he thought |
| `-PBGTD` | I thought that | he thought that |
| `-RLTD` | I told | he told |
| `-RBTD` | I took | he took |
| `-RTD` | I tried | he tried |
| `-RTSDZ` | I tried to | he tried to |
| `-RT` | I try | he tries |
| `-RTS` | I try to | he tries to |
| `-RPB` | I understand | he understands |
| `-RPBT` | I understand the | he understands the |
| `-RPBD` | I understood | he understood |
| `-RPBTD` | I understood the | he understood the |
| `-Z` | I use | he uses |
| `-DZ` | I used | he used |
| `-TDZ` | I used to | he used to |
| `-TZ` | I used to | he used to |
| `-P` | I want | he wants |
| `-PT` | I want to | he wants to |
| `-PD` | I wanted | he wanted |
| `-PTD` | I wanted to | he wanted to |
| `-BD` | I was | he was |
| `-BTD` | I was a | he was a |
| `-GD` | I went | he went |
| `-GTD` | I went to | he went to |
| `-RBGS` | I will | he will |
| `-RBS` | I wish | he wishes |
| `-RBTS` | I wish to | he wishes to |
| `-RBSZ` | I wished | he wished |
| `-RBTSDZ` | I wished to | he wished to |
| `-RBG` | I work | he works |
| `-RBGT` | I work on | he works on |
| `-RBGD` | I worked | he worked |
| `-RBGTD` | I worked on | he worked on |
| `-RBGSZ` | I would | he would |

199 enders plus the bare starter. A few (`-BGS` can, `-PL` may, `-RBGS` will, `-RBL` shall, `-PBLGS` must) are modal verbs and combine less naturally with the middle and structure keys.

## Lapwing words this dictionary hides

Jeff's file sits above the Lapwing dictionaries, so where a phrasing stroke is also a Lapwing stroke, the phrase wins. Checked every single-stroke entry in the five Lapwing JSON files: 34 strokes are hidden. Most are alternate strokes: the word still has another stroke (for example `spread` is `SPRED`; `STPRED` is only a second stroke for it). The last column lists up to three other strokes that still work.

| Stroke | Types (phrasing) | Lapwing word hidden | Other strokes that still work |
|---|---|---|---|
| `SKPE` | and he | and he | none found |
| `SKPEBG` | and he comes | and he can | none found |
| `SKPEFRG` | and he has forgotten | and everything | none found |
| `SKPEU` | and I | and I | none found |
| `SKPU` | and you | and you | none found |
| `STHA*RT` | that it tries | isn't that right | none found |
| `STHAEFRPB` | that he has understood | search that | none found |
| `STHAERBG` | that he works | is that correct | `STHARBG` |
| `STHAUL` | that you look | is that all | none found |
| `STHAUT` | that you have | thought is | none found |
| `STHRAEUT` | there can still have | stellate | `STE/HRAEUT` |
| `STHRED` | there was | thread is | none found |
| `STKPWHRAEU` | can still | display | `STKPHRAEU`, `STKHRAEUS`, `TKEUS/PHRAEU` |
| `STKPWHRAOEF` | will have been | disbelief | `TKEUS/PWHRAOEF`, `TKEUS/PWE/HRAOEF` |
| `STPA*EUT` | if we have | phosphate | `TPO*S/TPA*EUT` |
| `STPA*FRT` | if it has tried | so far as to | none found |
| `STPA*FT` | if it has had | so fast | none found |
| `STPA*R` | if it runs | so far | `SOFR` |
| `STPA*RS` | if it reads | so far as | `SOFRS` |
| `STPA*RZ` | if it cares | so far as | `SOFRS` |
| `STPHREU` | there still | envy | `TPHAEF`, `EPB/SREU` |
| `STPR*D` | for it | centred | `STPR-D/#TPH`, `STR*D`, `STR-D/#TPH` |
| `STPRED` | for he | spread | `SPRED` |
| `STPRERBS` | for he wishes | as fresh as | none found |
| `SWHA*` | what it | schwa | `SH/WA` |
| `SWHAE` | what he | what she | none found |
| `SWHAEL` | what he looks | sexually | `SEBG/SWHAEL`, `SEBG/SWHAL/KWREU`, `SEBGS/WAEL` |
| `SWHAU` | what you | schwa | `SH/WA` |
| `TWHABG` | they can come | thwack | none found |
| `TWHAPBG` | they can think | thwang | none found |
| `TWHARGT` | they can forget to | thwarting | none found |
| `TWHART` | they can try | thwart | none found |
| `TWHARTS` | they can try to | thwarts | `TWHART/-Z` |
| `TWREUR` | we still run | typewriter | `TAOEUP/WRAO*EUR`, `TAOEUP/WRAO*EURT`, `TAOEUP/WRAO*EUT/*ER` |

18 of them have no other stroke in the five files (marked `none found`); check these if you rely on them.

## Not phrasing (excluded on purpose)

These strokes look like phrases but are ordinary words, so Jeff's dictionary skips them: `STHR` (is there), `STHRET` (stiletto), `STHREUPLT` (stimulate), `STPHREFPLT` (investment in), `SKPUR` (and you're), `SKPUL` (and you'll), `SKPEUT` (and it), `SKP*` (the `&` symbol).
