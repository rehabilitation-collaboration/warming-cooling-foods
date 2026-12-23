# Lay-media coverage of warming and cooling foods in Japan and human studies of their thermal effects: a cross-sectional bibliometric study

Mizuki Shirai, MHS

Specified Nonprofit Corporation Rehabilitation Collaboration, Suita, Osaka, Japan

Corresponding author: Mizuki Shirai, rehabilitation.collaboration@gmail.com. ORCID: 0009-0005-3615-0670

## Notice of Retraction and Replacement

Date of this notice: 24 December 2026.

This article replaces the version posted on SSRN on 18 August 2026 (abstract 7287878), which is retracted. An audit found that it misreported who did the screening. It said that the author settled disagreements, labelled the records that tested the models' accuracy and re-read all 380 records that both models had then kept. Language models did this, and opened the abstracts of only 201 of them. The author approved it and read some records, without a record of which. We withdraw the claim that removing irrelevant records weakened the correlation between numbers of sources and studies: keeping as many at random weakened it about as much (v2/random_check.py). The main results changed little (adjusted odds ratio 1.062, now {{main.adjusted.or|r3}}). The first version is kept in the repository under the tag v1.0-as-posted, and CORRECTIONS.md lists the corrected items.

End of Notice.

## Abstract

Background: Japanese lay media list foods said to warm or cool the body. Whether the foods listed most often are the ones studied in people is unknown.

Methods: We counted how many of nine Japanese lay sources call each food warming or cooling. Language models screened PubMed records for studies that met four criteria: people, intake of the food or its main constituent, a thermal outcome, and attribution of that outcome to the food. They also kept reviews and studies of combined interventions. Logistic regression related the number of sources to having at least one kept study, adjusted for the volume of literature on the food. The author read 100 screened records without looking at the model's answers.

Results: Of {{main.foods|n}} foods, {{main.zero_foods|n}} ({{flow.zero_share|pct1}}%) had no study found. The adjusted odds ratio per additional source was {{main.adjusted.or|r3}} (95% CI {{main.adjusted.or_lo|r3}} to {{main.adjusted.or_hi|r3}}), and the unadjusted one was {{main.unadjusted.or|r3}} ({{main.unadjusted.or_lo|r3}} to {{main.unadjusted.or_hi|r3}}). The author judged that {{reading.kept.yes|n}} of {{reading.kept.n|n}} kept records met the four criteria. Among records left out, {{reading.first_kept_then_left_out.yes|n}} of {{reading.first_kept_then_left_out.n|n}} that a model had first kept met them, and {{reading.left_out_food_without_study.yes|none}} of {{reading.left_out_food_without_study.n|n}} from foods with no study.

Conclusions: Foods listed by more sources were more likely to have a study, but no association was detected after adjustment for literature volume. The interval is wide. For about two thirds of the foods, this search and screening found no human study with a thermal outcome.

Keywords: bibliometrics; food; body temperature; thermogenesis; lay media; Japan.

## Introduction

Lay media in Japan sort foods into those that warm the body and those that cool it. The idea has also been studied. A scoping review of nutritional evidence for hot and cold theory described the support as heterogeneous and of mixed quality [1]. A Japanese cohort study applied published lists of hot and cold foods to diet and mortality [2]. A review of clinical studies of cold hypersensitivity in Korea and Japan includes a trial that compared a warming with a cooling food [3].

Belief systems of this kind can be mapped with bibliographic methods, as was done for the hot-cold system in Mexico [4]. We know of no study that has asked whether the foods that lay media list most often are the ones that have been studied in people. A simple comparison could mislead, because a food with a large literature has more chances to have been studied for any outcome.

The first version of this study addressed this question but misreported how its records were screened [5]. Here we ask again whether foods listed by more Japanese lay sources are more likely to have at least one human study of a thermal outcome, and whether this holds after adjustment for literature volume.

## Methods

### Design

This is a cross-sectional bibliometric study with the food as the unit of analysis. The report follows the STROBE statement where it applies [6]. The study was not registered.

### Lay sources and foods

The sources were 15 Japanese web pages read in August 2026, a purposive sample found by web search. Each had to call individual foods warming or cooling. Nine were run by companies or associations and form the main set, and six were pages by individual writers. Two language models labelled each candidate food name in the pages, and a language model settled their differences. It also restored 26 names that both had left out because they were in an earlier coding by language models. The coding rules are in the repository (data/coding_protocol.md).

The author checked these data in August 2026. Of 60 randomly drawn rows from the nine sources, 59 were supported by the page. The author also listed the foods in two of the nine sources, the longest and one drawn at random. By exact name, the data held 43 of the 71 names for the longest and 37 of the 40 for the other. After a language model had matched further names and set aside those outside the coding rules, these became 53 of 56 and 37 of 37.

For each food we counted the sources that call it warming or cooling. The nine sources gave 213 names, of which 67 were classes of food, dishes or descriptions that no single search could represent, such as root vegetables and fermented foods. Soybean was described only as neutral. This left {{main.foods|n}} foods for the main analysis. In all 15 sources, {{flow.queried_foods|n}} foods were searched, of which {{sources_15.foods|n}} were called warming or cooling.

### Search and screening

PubMed was searched in August 2026 with the English name of each food in the title or abstract, for some foods with synonyms. White sugar was searched as sucrose and refined sugar. The number of records for the name alone was the measure of literature volume. The records screened also held one of 22 terms for thermal outcomes, such as body temperature, thermogenesis, energy expenditure and blood flow. The first search had used only four terms. All search strings are in the repository.

A study had to meet four criteria: living people, intake of the food or its main constituent at any dose, a thermal outcome, and attribution of that outcome to the food. Thermal outcomes were body or skin temperature and its regulation, heat production, the feeling of warmth or cold, and blood flow in the skin or limbs. Energy expenditure counted when it was an outcome the food was given to change, but some records were left out partly for not being framed as thermogenesis. The screening also kept two exceptions: reviews of human studies, and combined interventions, in which the effect of the food could not be separated from that of something else. The mark of one model was enough to make a record an exception. Both models had marked only 17 of the {{flow.combined|n}} kept pairs of combined interventions. Below, "study" covers all of these. The detailed rules are in the repository (data/screening_protocol.md).

Language models from one company (Claude, Anthropic) did the screening, mostly from titles and abstracts. Two models labelled each of the {{flow.records_all|n}} records found for the {{flow.queried_foods|n}} foods: Sonnet 4.6 and Opus 4.7 for the first 623, which came from five foods, and Sonnet 5 and Opus 5 for the others. A language model, mostly Opus 5, settled the {{flow.labels_differed|n}} differences and the records that lacked information such as the species. The detailed rules on blood flow and energy expenditure were written after the first labels. Opus 5 then reviewed 380 of the {{flow.both_kept|n}} records that both models had kept, opening 201 abstracts and checking the others only by a word search, and left out 115. Finally, Opus 5 re-read the {{flow.third_records|n}} records of the {{flow.third_foods|n}} foods of the nine sources that had records but no study, and restored one of the 115. The author approved these decisions and read some of the records, but which ones was not recorded. This version uses the labels of the first version without change. One paper can count for more than one food, so we counted pairs of food and paper.

### Reading by the author

In December 2026 the author read 100 pairs and judged whether each met the four criteria (yes, no or cannot tell). The pairs were drawn at random in three groups: {{reading.kept.n|n}} kept by the screening, {{reading.first_kept_then_left_out.n|n}} left out although one or both models had first kept them, and {{reading.left_out_food_without_study.n|n}} left out for foods with no study kept. The first and third groups came from the foods of the nine sources, and the second from all foods. The group and the screening label were not shown. The sheet also held the answers of a language model, which the instructions allowed the author to consult in case of doubt. The author judged without looking at them and changed no answer after comparing. For {{reading.with_other_material|n}} pairs the author's notes cite material beyond the title and abstract.

The instructions gave the criteria in a short form. They did not name heat production, the two exceptions or the detailed rules on blood flow and energy expenditure, so the author's standard could be stricter or looser than that of the screening.

Before the reading we set a rule for going ahead with this replacement: at least 32 of the 40 kept pairs, and at most one of the 30 pairs drawn from foods with no study, had to meet the criteria. The instructions gave these numbers, so the author knew them when judging.

### Statistical analysis

The outcome was having at least one kept study. The main model was a logistic regression on the number of sources, adjusted for the natural logarithm of literature volume plus one. The unadjusted model is shown beside it. Three sensitivity analyses were done. The first used all 15 sources. The second left out studies whose title and abstract, in a word search, named energy expenditure or metabolism but no other thermal outcome. The third left out reviews and combined interventions. Analyses used Python 3.14.3, pandas 3.0.1 and statsmodels 0.14.6.

The coding rules of 3 August 2026 named the nine sources as the main set, but the analysis plan of 7 August used all 15. The main set was changed to the nine after estimates from both had been seen. The results of the main model and of the 15 sources were known when this version was planned. The third sensitivity analysis was added after comments on a draft, and Table 1 was split by type of study after the reading. A planned analysis that carried the author's disagreement with the screening into the main model was run and then left out, because it mixed errors with the difference in standard. Its intervals also included 1, and it is kept in the repository.

## Results

### Foods and studies

The {{main.foods|n}} foods were listed by a median of {{flow.sources_median|f0}} sources (range 1 to {{flow.sources_max|n}}), and {{flow.one_source|n}} foods by one source only. The median literature volume was {{flow.l1_median|n}} records (range 0 to {{flow.l1_max|n}}). The search for thermal outcomes returned {{flow.records_main|n}} pairs of food and paper. The screening kept {{flow.pairs|n}} pairs from {{flow.pmids|n}} papers, of which {{flow.reviews|n}} pairs were reviews and {{flow.combined|n}} were studies of combined interventions. In {{flow.constituent|n}} pairs a model had marked the study as one of a constituent.

At least one study was kept for {{flow.with_study|n}} foods, of which {{flow.one_pair_foods|n}} had only one, and none for {{main.zero_foods|n}} ({{flow.zero_share|pct1}}%). For {{flow.zero_no_record|n}} of the {{main.zero_foods|n}} the search returned no record, and for the other {{flow.zero_all_left_out|n}} every record was left out. Among the {{flow.listed3|n}} foods listed by three or more sources, {{flow.listed3_zero|n}} had no study (Table 3). The repository lists all {{main.foods|n}} foods (v2/results/foods.csv).

### Agreement with the author

The author judged that {{reading.kept.yes|n}} of the {{reading.kept.n|n}} kept pairs met the four criteria, the lowest number that satisfied the rule set in advance. These were {{reading.kept_exceptions.yes|n}} of the {{reading.kept_exceptions.n|n}} reviews or combined interventions and {{reading.kept_ordinary.yes|n}} of the other {{reading.kept_ordinary.n|n}} (Table 1). Of the {{reading.first_kept_then_left_out.n|n}} pairs left out after a model had kept them, {{reading.first_kept_then_left_out.yes|n}} met them, three of which the screening had left out under its detailed rules on blood flow or energy expenditure. Of these {{reading.first_kept_then_left_out.yes|n}}, {{reading.found_foods_without_study|none}} came from a food with no study, but only {{reading.first_kept_zero_food_pairs|n}} of the {{reading.first_kept_then_left_out.n|n}} pairs read did. Of the {{reading.left_out_food_without_study.n|n}} pairs drawn from foods with no study, {{reading.left_out_food_without_study.yes|none}} met the criteria. These came from {{reading.left_out_food_without_study.foods|n}} foods, and {{reading.left_out_food_without_study.most_from_one_food|n}} of them were found under lamb. The answers of the author and of the language model were the same for {{reading.same_as_model|n}} of {{reading.n|n}} pairs.

### Coverage and studies

A study was found for {{flow.one_source_study|n}} of the {{flow.one_source|n}} foods listed by one source, for {{flow.share_3_4|pct0}}% of those listed by three or four, and for {{flow.share_5_9|pct0}}% of those listed by five or more (Figure 1). The median literature volume was {{flow.l1_median_1_1|n}} records for foods listed by one source, {{flow.l1_median_2_2|n}} for two, {{flow.l1_median_3_4|n}} for three or four and {{flow.l1_median_5_9|n}} for five or more. The unadjusted odds ratio per additional source was {{main.unadjusted.or|r3}} (95% CI {{main.unadjusted.or_lo|r3}} to {{main.unadjusted.or_hi|r3}}; P {{main.unadjusted.p|peq}}). After adjustment for literature volume it was {{main.adjusted.or|r3}} ({{main.adjusted.or_lo|r3}} to {{main.adjusted.or_hi|r3}}; P {{main.adjusted.p|peq}}). Over the range from one to nine sources, the adjusted interval corresponds to odds ratios from {{flow.nine_lo|r2}} to {{flow.nine_hi|r2}}. In the same model the odds ratio per unit of log literature volume was {{main.volume.or|r3}} ({{main.volume.or_lo|r3}} to {{main.volume.or_hi|r3}}).

All adjusted intervals in the sensitivity analyses included 1 (Table 2). The number of foods with no study was {{without_energy_only.zero_foods|n}} without studies that name energy expenditure or metabolism only, and {{without_reviews_combined.zero_foods|n}} without reviews and combined interventions.

## Discussion

Foods that more lay sources call warming or cooling were more likely to have been studied in people for a thermal outcome. No such association was detected once the volume of literature on each food was taken into account. This pattern is consistent with the often listed foods being foods that are studied more for any reason. The interval is too wide to exclude an association in either direction.

An earlier scoping review judged the evidence for warming and cooling foods as heterogeneous [1]. Our count adds, food by food, where a search finds no human study with a thermal outcome. This was so for {{flow.listed3_zero|n}} of the {{flow.listed3|n}} foods that three or more sources list, among them {{flow.listed3_zero_top|s}}. Table 3 could help to choose foods for new trials.

The counts have limits in meaning. A study found here may report warming, cooling or no effect, and need not have set out to test the lay belief. Having no study does not mean that the belief about a food is wrong. Studies with a thermal outcome are also part of the literature on a food, so a link between literature volume and having a study is expected and is not a finding.

This study has five main limitations. First, language models from one company did the screening, and the check of it was small and made by one author who knew how many pairs had to meet the criteria. It covered {{reading.single_study_foods_read|n}} of the {{flow.one_pair_foods|n}} foods with only one study and {{reading.foods_without_study_read|n}} of the {{main.zero_foods|n}} with none, so the number of foods with no study could be higher or lower. It included no pair that both models had left out for a food with a kept study. Second, the number of foods with no study depends on the search. Food names were searched mostly in the singular, and most foods under one English name. At least one trial of walnuts was missed for this reason, and three foods had no record even by name. The names also find other things, and at least three studies kept under milk were of human milk, so the adjustment for literature volume is rough. Third, some kept studies were reviews or combined interventions, and some of these cannot show an effect of the food alone. Leaving them out gave a similar result. Fourth, the main set of sources was changed after estimates had been seen, and most results were known when this version was planned. Fifth, only PubMed records were screened, so studies published only in Japanese journals outside PubMed were not counted.

The findings apply to these Japanese web pages and to PubMed in August 2026.

## Declarations

**Research conduct and use of AI:** Language models (Claude, Anthropic) labelled the lay sources and the PubMed records, settled the differences and labelled the records used to measure accuracy in the first version. The author approved these decisions and read some of the records. Claude also wrote the code and drafted the text of both versions under the direction of the author. The first version was revised after comments from ChatGPT (OpenAI), not after peer review. An AI tool was used to check the author's answer sheet for typing errors, and the judgements were the author's. An audit in December 2026 by a ChatGPT agent and by the author with Claude found the errors listed in CORRECTIONS.md. This version was prepared with Claude Opus 5.6. The author takes responsibility for the content.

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

**Table 1.** Judgements of the author on 100 pairs of food and paper, by what the screening had done with them. The criteria are people, intake, thermal outcome and attribution to the food. CI, confidence interval (Wilson).

[[Table 1: ../results/table1.md]]

**Table 2.** Odds ratios for having at least one human study of a thermal outcome, per additional lay source. Adjusted models include literature volume. CI, confidence interval.

[[Table 2: ../results/table2.md]]

**Table 3.** Foods listed by three or more of the nine sources for which no human study with a thermal outcome was found. Literature volume is the number of PubMed records for the name alone. No study found does not mean that none exists.

[[Table 3: ../results/table3.md]]

**Figure 1.** Share of foods with at least one human study of a thermal outcome, by number of lay sources, without adjustment. Bars are 95% confidence intervals (Wilson).

[[Figure 1: ../results/figure1.png]]
