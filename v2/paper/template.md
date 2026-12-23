# Lay-media coverage of warming and cooling foods in Japan and human studies of their thermal effects: a cross-sectional bibliometric study

Mizuki Shirai, MHS

Specified Nonprofit Corporation Rehabilitation Collaboration, Suita, Osaka, Japan

Corresponding author: Mizuki Shirai, rehabilitation.collaboration@gmail.com. ORCID: 0009-0005-3615-0670

## Notice of Retraction and Replacement

Date of this notice: 23 December 2026.

This article replaces the version posted on SSRN on 18 August 2026 (abstract 7287878), which is retracted. An audit in December 2026 found that it misreported who did the screening. It said that the author settled disagreements, labelled the test set and re-read all 380 records that both models had kept. A language model did this work, and it opened only 201 of the 380 abstracts. The claim that screening decided the result is withdrawn, because keeping the same number of records at random gave similar results. The main result, no association after adjustment for literature volume, is unchanged. The author has now read 100 records, and the text was rewritten. The first version is kept in the repository under the tag v1.0-as-posted, and every corrected item is listed in CORRECTIONS.md there.

End of Notice.

## Abstract

Background: Japanese lay media list foods said to warm or cool the body. Whether the foods listed most often are the ones studied in people is unknown.

Methods: We counted how many of nine Japanese lay sources gave each food a warming or cooling direction. Language models screened PubMed records for human studies that measured a thermal outcome after the food was eaten. Logistic regression related the number of sources to having at least one study, adjusted for the volume of literature on the food. The author read 100 screened records without looking at the model's answers, and the error found was carried into a sensitivity analysis.

Results: Of {{main.foods|n}} foods, {{main.zero_foods|n}} ({{flow.zero_share|pct1}}%) had no study found. The adjusted odds ratio per additional source was {{main.adjusted.or|r3}} (95% CI {{main.adjusted.or_lo|r3}} to {{main.adjusted.or_hi|r3}}), and the unadjusted one was {{main.unadjusted.or|r3}} ({{main.unadjusted.or_lo|r3}} to {{main.unadjusted.or_hi|r3}}). The author agreed with {{reading.kept.agree|n}} of {{reading.kept.n|n}} records kept by the screening. With screening error included, the number of foods with no study ranged from {{screening_error_some_missed.zero_foods.1|f0}} to {{screening_error_some_missed.zero_foods.2|f0}}.

Conclusions: After adjustment for literature volume, no association was found between lay coverage and having been studied. The interval is wide, so an association is not excluded. No qualifying study was found for about two thirds of the foods, a share that depends on screening error.

Keywords: bibliometrics; food; body temperature; thermogenesis; lay media; Japan.

## Introduction

Lay media in Japan sort foods into those that warm the body and those that cool it. The idea has also been studied. A scoping review of nutritional evidence for hot and cold theory described the support as heterogeneous and of mixed quality [1]. A Japanese cohort study applied published lists of hot and cold foods to diet and mortality [2]. A review of clinical studies of cold hypersensitivity in Korea and Japan includes a trial that compared a warming with a cooling food [3].

Belief systems of this kind can be mapped with bibliographic methods, as was done for the hot-cold system in Mexico [4]. We know of no study that has asked whether the foods that lay media list most often are the ones that have been studied in people. A simple comparison could mislead, because a food with a large literature has more chances to have been studied for any outcome.

The first version of this study addressed this question but misreported how its records were screened [5]. Here we ask again whether foods listed by more Japanese lay sources are more likely to have at least one human study of a thermal outcome, and whether this holds after adjustment for literature volume.

## Methods

### Design

This is a cross-sectional bibliometric study with the food as the unit of analysis. The report follows the STROBE statement where it applies [6]. The study was not registered.

### Lay sources and foods

The sources were 15 Japanese web pages that give individual foods a warming or cooling direction, found by web search and read in August 2026. They are a purposive sample. Nine were run by companies or associations and form the main set, and six were pages by individual writers. Two language models labelled each candidate food name in the text of the pages, and a language model settled their differences. In August 2026 the author checked 60 randomly drawn rows from the nine sources against the page text, and 59 were supported. The author also read two of the nine sources in full. By exact name, the data held 43 of 71 and 37 of 40 of the foods the author listed. After a language model matched other names for the same foods, the counts were 53 of 56 and 37 of 37.

For each food we counted the sources that gave it a direction. Labels for whole classes of food and names of dishes were not searched. One food, soybean, was described only as neutral and was left out of this version. This left {{main.foods|n}} foods in the nine sources.

### Search and screening

PubMed was searched in August 2026 with the English name of each food in the title or abstract. The number of records for the name alone was the measure of literature volume. A second search added 22 terms for thermal outcomes, such as body temperature, thermogenesis, energy expenditure and blood flow. White sugar was searched as sucrose, and some foods had other added synonyms. All search strings are in the repository.

A record was kept if it met four criteria. The study was done in living people. They ate or drank the food or its main constituent. A thermal outcome was measured, such as body or skin temperature, heat production, blood flow in the skin or limbs, or the feeling of warmth or cold. The outcome could be attributed to the food. Energy expenditure counted when it was an outcome the food was given to change. The first version wrongly said that such studies had to be framed as thermogenesis.

Two language models from one company (Claude, Anthropic) labelled every record from its title and abstract. Their labels differed for {{flow.labels_differed|n}} of {{flow.records_all|n}} records from all {{flow.queried_foods|n}} foods searched. A language model settled these. It also reviewed 380 of the 385 records that both had kept, opening the abstracts of 201 and checking the others only by a word search. The rules on blood flow and energy expenditure used in these steps were written after the first labels. We used the published labels without change. One paper can count for more than one food, so we counted pairs of food and paper.

### Reading by the author

In December 2026 the author read 100 pairs and judged each against the four criteria. They were drawn at random in three groups: {{reading.kept.n|n}} kept by the screening, {{reading.first_kept_then_left_out.n|n}} left out although one or both models had first kept them, and {{reading.left_out_food_without_study.n|n}} left out for foods with no study kept. The first and third groups came from the foods of the nine sources, and the second from all foods. The group and the screening label were not shown. The sheet also held answers that a language model had given for this check. The author judged without looking at them and changed no answer after comparing. For {{reading.with_other_material|n}} pairs the answer sheet cites material beyond the title and abstract. Before the reading we set the line for replacing rather than reconsidering the article: at least 32 of the 40 kept pairs, and at most one of the 30 pairs in the third group, had to meet the criteria.

### Statistical analysis

The outcome was having at least one kept study. The main model was a logistic regression on the number of sources, adjusted for the natural logarithm of literature volume plus one. The unadjusted model is shown beside it. Three sensitivity analyses were done. The first used all 15 sources. The second left out studies whose title and abstract mention energy expenditure or metabolism but no other thermal outcome.

The third carried the error found by the author into the main model in 1,000 repeated draws. In each draw, kept pairs were removed and pairs left out after first being kept were added, at rates drawn from beta distributions. These had parameters equal to the author's counts of pairs that did and did not meet the criteria, each plus 0.5. Pairs marked as unclear counted as not meeting them. For the remaining pairs of foods with no study, we ran the draws twice, once with no missed study and once with a rate drawn in the same way. Intervals run from the 2.5th to the 97.5th percentile and include sampling error of the model.

The original plan used all 15 sources. The nine sources became the main set after estimates from both sets had been seen. The analyses of this version were fixed on 23 December 2026, before they were run, but after the first version's results and those of the audit were known. Analyses used Python 3.14.3, pandas 3.0.1 and statsmodels 0.14.6.

## Results

### Foods and studies

The {{main.foods|n}} foods were listed by a median of {{flow.sources_median|f0}} sources (range 1 to {{flow.sources_max|n}}), and {{flow.one_source|n}} foods by one source only. The search for thermal outcomes returned {{flow.records_main|n}} pairs of food and paper for them. The screening kept {{flow.pairs|n}} pairs from {{flow.pmids|n}} papers. At least one study was kept for {{flow.with_study|n}} foods, and none for {{main.zero_foods|n}} ({{flow.zero_share|pct1}}%).

### Agreement with the author

The author judged that {{reading.kept.yes|n}} of the {{reading.kept.n|n}} kept pairs met the criteria, which is the lowest number that reached the line set in advance (Table 1). None of the {{reading.left_out_food_without_study.n|n}} pairs from foods with no study met them. Of the {{reading.first_kept_then_left_out.n|n}} pairs left out after first being kept, {{reading.first_kept_then_left_out.yes|n}} did. The answers of the author and of the language model used for this check were the same for {{reading.same_as_model|n}} of {{reading.n|n}} pairs.

### Coverage and studies

The share of foods with a study was higher among foods listed by more sources (Figure 1). The unadjusted odds ratio per additional source was {{main.unadjusted.or|r3}} (95% CI {{main.unadjusted.or_lo|r3}} to {{main.unadjusted.or_hi|r3}}; P {{main.unadjusted.p|peq}}). After adjustment for literature volume it was {{main.adjusted.or|r3}} ({{main.adjusted.or_lo|r3}} to {{main.adjusted.or_hi|r3}}; P {{main.adjusted.p|peq}}). Over the range from one to nine sources, the adjusted interval corresponds to odds ratios from {{flow.nine_lo|r2}} to {{flow.nine_hi|r2}}.

All adjusted intervals in the sensitivity analyses included 1 (Table 2). Leaving out the {{flow.energy_only|n}} pairs with energy expenditure only raised the number of foods with no study to {{without_energy_only.zero_foods|n}}. With screening error included, this number was {{screening_error_none_missed.zero_foods.0|f0}} ({{screening_error_none_missed.zero_foods.1|f0}} to {{screening_error_none_missed.zero_foods.2|f0}}) if no study was missed among foods with none. It was {{screening_error_some_missed.zero_foods.0|f0}} ({{screening_error_some_missed.zero_foods.1|f0}} to {{screening_error_some_missed.zero_foods.2|f0}}) if some may have been missed.

## Discussion

Foods that more lay sources list as warming or cooling were more often studied in people for a thermal outcome. This association was not seen once the volume of literature on each food was taken into account. The data are too few to exclude an association in either direction.

The studies counted here are part of the literature on each food. Some link between literature volume and having a study is therefore expected, and we do not present it as a finding. The count also says nothing about whether a food warms or cools the body. A kept study may have found an effect, no effect or an effect opposite to the belief, and most were not designed to test the belief.

This study has five main limitations. First, language models from one company did the screening, and one person checked 100 pairs. Pairs that both models left out for foods with other studies were not checked. A missed study there would not change whether the food counts as studied. Second, the food names were searched mostly in the singular. At least one trial of walnuts was missed for this reason, so the number of foods with no study may be too high. Third, the interval for the main result is wide, and the analysis cannot show that there is no association. Fourth, the main set of sources was changed after estimates had been seen, and this version was planned with earlier results known. The result with all 15 sources was similar. Fifth, only PubMed was searched, and screening used titles and abstracts. Studies published only in Japanese journals outside PubMed were not counted, which would also make the number of foods with no study too high.

The findings apply to these Japanese web pages and to PubMed in August 2026. For most of the foods, a reader of these pages would not find a human study of the claim through a search like ours. That is a statement about what was found, not evidence that the claims are wrong.

## Declarations

**Research conduct and use of AI:** Language models (Claude, Anthropic) labelled the lay sources and the PubMed records, settled the differences and labelled the test set of the first version. They also wrote the code and drafted the text of both versions under the direction of the author. The first version was revised after comments from ChatGPT (OpenAI), not after peer review. The author checked the lay-source data in August 2026 and read the 100 pairs in December 2026. An AI tool was used to check the author's answer sheet for typing errors, and the judgements were the author's. An audit in December 2026 by a ChatGPT agent and by the author with Claude found the errors listed in CORRECTIONS.md. This version was prepared with Claude Opus 5.6. The author takes responsibility for the content.

**Ethics:** This study used only published web pages and bibliographic records. No individual-level data were accessed. Under the Japanese Ethical Guidelines for Medical and Biological Research Involving Human Subjects (2021; partially amended in 2022, 2023 and 2026), research using only existing information that is not information relating to an individual is not subject to the Guidelines (Chapter 1, Part 3, 1.C(ii)) [7]. No ethics committee review was therefore sought. The study was conducted in accordance with the principles of the Declaration of Helsinki where applicable.

**Author contributions (CRediT):** Mizuki Shirai: Conceptualization, Methodology, Validation, Investigation, Writing - review and editing.

**Conflict of interest:** The author declares no conflicts of interest per ICMJE guidelines.

**Funding:** This research received no external funding.

**Data and code availability:** The labels, search strings, counts, the author's answers and the code are at https://github.com/rehabilitation-collaboration/warming-cooling-foods, with the analysis of this version in the v2 folder. The titles and abstracts from PubMed and the stored copies of the web pages are not shared because they belong to others. The checks that need them cannot be repeated from the repository alone.

## References

1. Ormsby SM. Hot and cold theory: evidence in nutrition. Adv Exp Med Biol. 2021;1343:87-107. doi:10.1007/978-3-030-80983-6_6
2. Nagata C, Wada K, Tamura T, Konishi K, Goto Y. Hot-cold foods in diet and all-cause mortality in a Japanese community: the Takayama study. Ann Epidemiol. 2017;27(3):194-199.e2. doi:10.1016/j.annepidem.2017.01.005
3. Jin MH, Park SH, Choi SJ. A comparative review of clinical studies on cold hypersensitivity in Korea and Japan. J Intern Korean Med. 2025;46(4):844-865. doi:10.22246/jikm.2025.46.4.844
4. García-Hernández KY, Vargas-Guadarrama LA, Vibrans H. Academic history, domains and distribution of the hot-cold system in Mexico. J Ethnobiol Ethnomed. 2023;19(1):50. doi:10.1186/s13002-023-00624-1
5. Shirai M. Frequently listed, rarely examined: a screened bibliometric map of warming and cooling food claims in Japan. SSRN; posted 18 August 2026. Abstract 7287878. Retracted and replaced by this article.
6. von Elm E, Altman DG, Egger M, Pocock SJ, Gøtzsche PC, Vandenbroucke JP. The Strengthening the Reporting of Observational Studies in Epidemiology (STROBE) statement: guidelines for reporting observational studies. Lancet. 2007;370(9596):1453-1457. doi:10.1016/S0140-6736(07)61602-X
7. Ministry of Education, Culture, Sports, Science and Technology; Ministry of Health, Labour and Welfare; Ministry of Economy, Trade and Industry. Ethical Guidelines for Medical and Biological Research Involving Human Subjects. 23 March 2021, partially amended on 10 March 2022, 27 March 2023 and 27 August 2026 (in Japanese). https://www.mhlw.go.jp/content/001743409.pdf

## Tables and figures

**Table 1.** Judgements of the author on 100 pairs of food and paper, by what the screening had done with them. Pairs marked as cannot tell count as not agreeing. CI, confidence interval (Wilson).

[[Table 1: ../results/table1.md]]

**Table 2.** Odds ratios for having at least one human study of a thermal outcome, per additional lay source. Adjusted models include literature volume. The last two rows give the median and the 2.5th to 97.5th percentiles of 1,000 draws. CI, confidence interval.

[[Table 2: ../results/table2.md]]

**Figure 1.** Share of foods with at least one human study of a thermal outcome, by number of lay sources, without adjustment. Bars are 95% confidence intervals (Wilson).

[[Figure 1: ../results/figure1.png]]
