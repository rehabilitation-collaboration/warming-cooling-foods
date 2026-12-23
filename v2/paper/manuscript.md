# Lay-media coverage of warming and cooling foods in Japan and human studies of their thermal effects: a cross-sectional bibliometric study

Mizuki Shirai, MHS

Specified Nonprofit Corporation Rehabilitation Collaboration, Suita, Osaka, Japan

Corresponding author: Mizuki Shirai, rehabilitation.collaboration@gmail.com. ORCID: 0009-0005-3615-0670

## Notice of Retraction and Replacement

Date of this notice: 24 December 2026.

This article replaces the version posted on SSRN on 18 August 2026 (abstract 7287878), which is retracted. An audit found that it misreported who did the screening. It said that the author settled disagreements, labelled the records that tested the models' accuracy and re-read all 380 records that both models had then kept. Language models did this, and opened the abstracts of only 201 of them. The author approved it and read some records, without a record of which. We withdraw the claim that removing irrelevant records weakened the correlation between numbers of sources and studies: keeping as many at random weakened it about as much (v2/random_check.py). The main results changed little (adjusted odds ratio 1.062, now 1.068). The author has now read 100 records. The first version is kept in the repository under the tag v1.0-as-posted, and CORRECTIONS.md lists the corrected items.

End of Notice.

## Abstract

Background: Japanese lay media list foods said to warm or cool the body. Whether the foods listed most often are the ones studied in people is unknown.

Methods: We counted how many of nine Japanese lay sources call each food warming or cooling. Language models screened PubMed records for human studies with a thermal outcome after intake of the food or its main constituent. By rule, they also kept reviews and studies that combined the food with something else. Logistic regression related the number of sources to having at least one such study, adjusted for the volume of literature on the food. The author read 100 screened records without looking at the model's answers.

Results: Of 145 foods, 96 (66.2%) had no study found. The adjusted odds ratio per additional source was 1.068 (95% CI 0.879 to 1.296), and the unadjusted one was 1.316 (1.111 to 1.558). The author judged that 32 of 40 kept records met the criteria (people, intake, thermal outcome, attribution to the food): 7 of 13 reviews or combined interventions and 25 of 27 others. Among records left out, 6 of 30 that a model had first kept met them, and none of 30 from foods with no study.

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

The sources were 15 Japanese web pages read in August 2026. They were found by web search and had to call individual foods warming or cooling. They are a purposive sample. Nine were run by companies or associations and form the main set, and six were pages by individual writers. Words such as yin and yang, and advice for or against a food in warming care, were read as warming or cooling. Two language models labelled each candidate food name in the text of the pages. A language model settled their differences, and restored 26 names that both had left out because they were in an earlier coding by language models.

The author checked these data in August 2026. Of 60 randomly drawn rows from the nine sources, 59 were supported by the page. The author also read two of the nine sources in full, the longest and one drawn at random. By exact name, the data held 43 of the 71 names the author listed for the longest and 37 of the 40 for the other. A language model then matched 10 more names for the longest, two of them to a broader name, and set aside 15 and 3 names as outside the coding rules, for example because they described serving temperature. This left 53 of 56 and 37 of 37.

For each food we counted the sources that call it warming or cooling. The nine sources gave 213 names, those with the same Japanese form counted once. Of these, 67 were classes of food, dishes or descriptions that no single search could represent. Some of them were listed often, such as root vegetables and fermented foods. Soybean was described only as neutral. This left 145 foods for the main analysis. With the other six sources, 190 foods were searched, of which 185 were called warming or cooling.

### Search and screening

PubMed was searched in August 2026 with the English name of each food in the title or abstract. The number of records for the name alone was the measure of literature volume. A second search added terms for thermal outcomes, such as body temperature, thermogenesis, energy expenditure and blood flow. It had four terms at first and was widened to 22 after the first records had been labelled. Some foods had added synonyms. For white sugar these were sucrose and refined sugar. All search strings are in the repository.

The screening looked for studies in which living people ate or drank the food or its main constituent and a thermal outcome was measured. Thermal outcomes were body or skin temperature and its regulation, heat production, the feeling of warmth or cold, and blood flow in the skin or limbs, but not in organs or as a test of vessel function. Energy expenditure counted when it was an outcome the food was given to change. This rule was not applied evenly, because some records were left out partly for not being framed as thermogenesis, which the first version wrongly gave as the rule. The outcome had to be attributable to the food. These are the four criteria: people, intake, thermal outcome and attribution. The screening made two exceptions. It kept reviews of human studies, and studies that combined the food with something else whose effect could not be separated. Studies of the main constituent alone, also in doses above those in food, were counted, and a study of a product, such as apple vinegar, also counted for the food it is made from. Below, "study" covers all of these. A record was marked as one of these exceptions if either model marked it. For combined interventions, both models did so in only 17 of the 58 kept pairs.

Language models from one company (Claude, Anthropic) did the screening from titles and abstracts, and in a few cases from index terms or the full text. Two models labelled each record: Sonnet 4.6 and Opus 4.7 for the first 623 records screened, which came from five foods, and Sonnet 5 and Opus 5 for the others. The numbers in this paragraph are for all 190 foods searched. The labels differed for 176 of 12,732 records. A language model, mostly Opus 5, settled these, and also records that lacked information needed to decide, such as the species. Opus 5 then reviewed 380 of the 385 records that both had kept (the others were added later), opening 201 abstracts and checking the others only by a word search, and left out 115. The rules on blood flow and energy expenditure used in these steps were written after the first labels. Finally, Opus 5 re-read the 1,719 records of the 70 foods of the nine sources that had records but no study, looking for wrong exclusions. One of the 115 was restored in this way, which gave watermelon a study. The author approved these decisions and read some of the records, but which ones was not recorded. This version uses the labels of the first version without change. One paper can count for more than one food, so we counted pairs of food and paper.

### Reading by the author

In December 2026 the author read 100 pairs and judged whether each met the four criteria. The answers were yes, no or cannot tell. The instructions gave the four criteria in a short form that did not name heat production, and three examples. They also gave the numbers in the next paragraph, so the author knew how many kept pairs had to meet the criteria. They said that the model's answers could be consulted in case of doubt. They did not mention the two exceptions, which could make the author's standard stricter, or the detailed rules on blood flow and energy expenditure, which could make it looser. The pairs were drawn at random in three groups: 40 kept by the screening, 30 left out although one or both models had first kept them, and 30 left out for foods with no study kept. The first and third groups came from the foods of the nine sources, and the second from all foods. The group and the screening label were not shown. The sheet also held answers that a language model had given for this check. The author judged without looking at them and changed no answer after comparing. For 9 pairs the author's notes cite material beyond the title and abstract.

Before the reading we set a rule for going ahead with this replacement. At least 32 of the 40 kept pairs, and at most one of the 30 pairs drawn from foods with no study, had to meet the criteria. Otherwise the choice between replacing and only retracting would have been made again.

### Statistical analysis

The outcome was having at least one kept study. The main model was a logistic regression on the number of sources, adjusted for the natural logarithm of literature volume plus one. The unadjusted model is shown beside it. Three sensitivity analyses were done. The first used all 15 sources. The second left out studies whose title and abstract, in a word search, named energy expenditure or metabolism but no other thermal outcome. The third left out reviews and studies of combined interventions.

The coding rules of 3 August 2026 named the nine sources as the main set, but the analysis plan of 7 August used all 15. The main set was changed to the nine after estimates from both had been seen. The results of the main model and of the 15 sources were known from the audit when this version was planned. The analysis without reviews and combined interventions was added after comments on a draft. A planned analysis that carried the author's disagreement with the screening into the main model was run and then left out, because it mixed errors with the difference in standard. Its intervals also included 1, and it is kept in the repository. Splitting the kept pairs by type in Table 1 was also decided after the reading. The studies left out in the second sensitivity analysis stayed in the main one partly because 12 of the 13 read by the author met the criteria. Analyses used Python 3.14.3, pandas 3.0.1 and statsmodels 0.14.6.

## Results

### Foods and studies

The 145 foods were listed by a median of 2 sources (range 1 to 9), and 67 foods by one source only. The median literature volume was 1,749 records (range 0 to 201,716). The search for thermal outcomes returned 11,413 pairs of food and paper. The screening kept 282 pairs from 255 papers, of which 27 pairs were reviews and 58 were studies of combined interventions. In 101 pairs a model had marked the study as one of a constituent.

At least one study was kept for 49 foods, of which 16 had only one, and none for 96 (66.2%). For 27 of the 96 the search returned no record, and for the other 69 every record was left out. Among the 53 foods listed by three or more sources, 24 had no study (Table 3). The repository lists all 145 foods (v2/results/foods.csv).

### Agreement with the author

The author judged that 32 of the 40 kept pairs, which came from 16 foods, met the four criteria, the lowest number that satisfied the rule set in advance. Among them, 13 were marked by a model as reviews or combined interventions, and 7 of these met the criteria, against 25 of the other 27 (Table 1). Of the 30 pairs left out after a model had kept them, 6 met them. The screening had left out three of these 6 under its detailed rules on blood flow or energy expenditure. Of these, none came from a food with no study, but only 2 of the 30 pairs read did. Of the 30 pairs drawn from foods with no study, none met the criteria. These came from 14 foods, and 11 of them were found under lamb. The answers of the author and of the language model used for this check were the same for 91 of 100 pairs.

### Coverage and studies

A study was found for 11 of the 67 foods listed by one source, for 57% of those listed by three or four, and for 52% of those listed by five or more (Figure 1). The median literature volume was 306 records for foods listed by one source, 1,749 for two, 4,491 for three or four and 3,898 for five or more. The unadjusted odds ratio per additional source was 1.316 (95% CI 1.111 to 1.558; P = 0.001). After adjustment for literature volume it was 1.068 (0.879 to 1.296; P = 0.508). Over the range from one to nine sources, the adjusted interval corresponds to odds ratios from 0.36 to 7.98. In the same model the odds ratio per unit of log literature volume was 2.059 (1.548 to 2.739).

All adjusted intervals in the sensitivity analyses included 1 (Table 2). The number of foods with no study was 102 without studies that name energy expenditure or metabolism only, and 99 without reviews and combined interventions.

## Discussion

Foods that more lay sources call warming or cooling were more likely to have been studied in people for a thermal outcome. No such association was detected once the volume of literature on each food was taken into account. This pattern is consistent with the often listed foods being foods that are studied more for any reason. The interval is too wide to exclude an association in either direction.

An earlier scoping review judged the evidence for warming and cooling foods as heterogeneous [1]. Our count adds, food by food, where a search finds no human study with a thermal outcome. This was so for 24 of the 53 foods that three or more sources list, among them carrot, cucumber, pumpkin and burdock. Table 3 could help to choose foods for new trials.

The counts have limits in meaning. A study found here may report warming, cooling or no effect, and need not have set out to test the lay belief. Having no study does not mean that the belief about a food is wrong. Studies with a thermal outcome are also part of the literature on a food, so a link between literature volume and having a study is expected and is not a finding.

This study has five main limitations. First, screening was done by language models from one company, and one person read 100 pairs, knowing how many had to agree, on a sheet that also held a model's answers. The pairs covered 23 of the 49 foods with a study, and 3 of the 16 for which one pair decides, but only 16 of the 96 with none. They included none that both models had left out for foods with a kept study. In the main analysis a study missed there would matter only if the kept studies of that food were wrong. Of the pairs drawn from foods with no study, none met the criteria, but the interval reaches 11% of such pairs (Table 1), so the number of such foods could be lower. Second, the number of foods with no study depends on the search. Food names were searched mostly in the singular, and most foods under one English name. At least one trial of walnuts was missed for this reason, and three foods had no record even by name. The names also find other things, as with salt and orange, so the adjustment for literature volume is rough, and at least three studies kept under milk were of human milk. Third, some kept studies were reviews or combined interventions, and some of these cannot show an effect of the food alone. Leaving them out gave a similar result. Fourth, the main set of sources was changed after estimates had been seen, and most results were known when this version was planned. Errors in the counts of sources could also hide an association. Fifth, only PubMed records were screened. Studies published only in Japanese journals outside PubMed were not counted, so the number of foods with no study may be too high.

The findings apply to these Japanese web pages and to PubMed in August 2026.

## Declarations

**Research conduct and use of AI:** Language models (Claude, Anthropic) labelled the lay sources and the PubMed records, settled the differences and labelled the records used to measure accuracy in the first version. The author approved these decisions and read some of the records. Claude also wrote the code and drafted the text of both versions under the direction of the author. The first version was revised after comments from ChatGPT (OpenAI), not after peer review. The author checked the lay-source data in August 2026 and read the 100 pairs in December 2026. An AI tool was used to check the author's answer sheet for typing errors, and the judgements were the author's. An audit in December 2026 by a ChatGPT agent and by the author with Claude found the errors listed in CORRECTIONS.md. This version was prepared with Claude Opus 5.6. The author takes responsibility for the content.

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

**Table 1.** Judgements of the author on 100 pairs of food and paper, by what the screening had done with them. Reviews and combined interventions are pairs that a model had marked as such. The screening kept them by its own rules, which the instructions to the author did not mention. CI, confidence interval (Wilson).

[[Table 1: ../results/table1.md]]

**Table 2.** Odds ratios for having at least one human study of a thermal outcome, per additional lay source. Adjusted models include literature volume. CI, confidence interval.

[[Table 2: ../results/table2.md]]

**Table 3.** Foods listed by three or more of the nine sources for which no human study with a thermal outcome was found. Literature volume is the number of PubMed records for the name alone. No study found does not mean that none exists.

[[Table 3: ../results/table3.md]]

**Figure 1.** Share of foods with at least one human study of a thermal outcome, by number of lay sources, without adjustment. Bars are 95% confidence intervals (Wilson).

[[Figure 1: ../results/figure1.png]]
