# fixes.json source notes

Every chart point in fixes.json is listed below with its exact source location (table, series ID, sheet/column, page section) so a fact-checker can verify it. Rows are numbered as in importance-audit.json (us.good, us.bad, world.good, world.bad).

General notes:
- Row 70 (US adults with obesity) is not included. Its fix is already in longrun.json (key "Adults with obesity", NCHS Health E-Stat Table 1).
- Where a section says "chart unchanged / not re-downloaded in this pass", the points come from the existing card and were not independently re-verified. Those rows (36, 40, 134, 139, 164, 170, 185) are text and mood rewrites for spin.
- Cut entries (3, 14, 15, 53, 71, 88, 101, 163, 194) have no chart. Their reasoning is in the fixes.json note, and the data checked is listed here where relevant.
- Downloads used: FRED CSV, World Bank API, WHO GHO API, OWID grapher CSVs, the NY Fed HHDC workbook, the CMS NHE summary zip, the EPA PM2.5 xlsx, the USGS ScienceBase CSV, and the FBI and GRFC PDFs. CDC stacks PDFs were blocked (Access Denied), so CDC figures were taken from HTML pages, MMWR, or Healthy People 2030 tables.

## Row 3 (us, good -> good, cut)

No new chart points (cut or merge per audit). Audit verdict MERGE into row 1 (life expectancy). The data issue (big number "10 of 10" vs an all-cause death-rate chart) is moot once merged. If kept, the big number should be the death rate (722.1 per 100k in 2024, down 50% from 1,446 in 1950), and "every leading cause declined" is a one-year (2023 to 2024) fact that belongs in the description only.

## Row 5 (us, good -> good, fix)

Source: FBI, *UCR Summary of Reported Crimes in the Nation, 2025* (released Aug 2026), https://cde.ucr.cjis.gov/LATEST/resources/reports/UCR_Summary_of_Reported_Crimes_in_the_Nation_2025.pdf

- 2025 = 327.6 and 2024 = 362.9: p.6, 'Violent Crime Estimates' text ('estimated offense rate of 327.6 violent crimes per 100,000 ... down from the 2024 estimated offense rate of 362.9').
- 2006, 2010, 2015, 2019, 2020, 2022: p.9, Figure 1, '20-Year Violent Crime Offense Rates, Estimates, 2006–2025'. The data table under the figure gives Murder, Rape, Robbery and Aggravated Assault rates. Each point is their sum: 2006 = 5.7+29.8+150.1+291.7 = 477.3; 2010 = 4.8+27.7+119.1+253.0 = 404.6; 2015 = 4.9+38.8+101.2+237.2 = 382.1; 2019 = 5.0+43.7+78.4+241.5 = 368.6; 2020 = 6.6+40.1+71.2+271.3 = 389.2; 2022 = 6.6+43.1+67.2+272.6 = 389.5. Check: 2024 = 5.1+39.2+61.0+257.6 = 362.9 and 2025 = 4.1+36.1+49.4+238.0 = 327.6, both matching the text.
- 1991 = 758.2: FBI *Crime in the United States 2005*, Table 1, row 1991, 'Violent crime rate' (archived: https://webarchive.library.unt.edu/eot2008/20080918001245/http:/www.fbi.gov/ucr/05cius/data/table_01.html). It also appears in Census Statistical Abstract HS-23 (1990 = 729.6, 1991 = 758.2). Caveat: older CIUS vintage, not the CDE re-estimates.
- 4.1 murder rate tied for lowest: p.6 ('matches the rates observed in 1955 and 1956').
- Caveats: the FBI says 2021 estimates are not nationally representative (footnote 7), so 2021 is omitted. The 2013 change to the rape definition raises post-2013 totals.

## Row 14 (us, good -> good, cut)

No new chart points (merge per audit). See fixes.json note.

## Row 15 (us, good -> good, cut)

No new chart points (cut or merge per audit). Audit verdict MERGE into the cancer and smoking cards. Data issue: the title and big number are for men, but the chart is both sexes. Moot once merged. If kept, retitle to the both-sexes series (lung cancer death rate per 100k, 58.8 in 1990 to 27.9 in 2024, −53%) rather than the men-only −62%.

## Row 23 (us, good -> good, fix)

- 2017–2022: Healthy People 2030 objective HIV-01 data page, table 'New HIV infections, 2017-2022 (persons)', row 'Total': 2017 37,000; 2018 36,200; 2019 35,100; 2020 34,200; 2021 32,700; 2022 31,800 (2020 and 2021 footnoted). Source: CDC National HIV Surveillance System. https://odphp.health.gov/healthypeople/objectives-and-data/browse-objectives/sexually-transmitted-infections/reduce-number-new-hiv-infections-hiv-01/data
- Cross-check 2018 = 36,200 and 2022 = 31,800 (−12%; 30% drop among ages 13–24): CDC NCHHSTP Dear Colleague letter, https://cdc.gov/nchhstp/director-letters/cdc-publishes-new-hiv-surveillance-reports.html. CDC report: *Estimated HIV Incidence and Prevalence in the United States, 2018–2022*, HIV Surveillance Supplemental Report 29(1), Table 1 (https://stacks.cdc.gov/view/cdc/156513).
- Caution on 2020–2022: https://www.cdc.gov/hiv-data/nhss/estimated-hiv-incidence-and-prevalence.html. 2019–2023 report delayed: https://www.cdc.gov/hiv-data/nhss/hiv-diagnoses-deaths-and-prevalence-2025.html (banner).
- Peak 130,400 in 1984–1985: MMWR 70(22), 'Estimated Annual Number of HIV Infections — United States, 1981–2019', summary, https://www.cdc.gov/mmwr/volumes/70/wr/mm7022a1.htm

## Row 31 (us, good -> good, fix)

Source: EPA Air Trends, 'Particulate Matter (PM2.5) Trends', https://www.epa.gov/air-trends/particulate-matter-pm25-trends. Data file: https://www.epa.gov/system/files/documents/2026-06/pm25_national_trends_2025.xlsx, sheet **'Trends Sites, 2000-2025'**, column **'Median'**: 2000 13.5; 2003 12.55; 2005 13.3; 2007 12.2; 2009 9.85; 2011 9.95; 2013 8.9; 2015 8.6; 2017 7.9; 2019 7.6; 2021 8.1; 2023 8.6; 2024 7.1; 2025 7.4.
- Chart image on the same page ('PM2.5 Air Quality, 2000 - 2025, Seasonally-Weighted Annual Average, National Trend based on 360 Sites'), caption '2000 to 2025: 45% decrease in National Median'. Dashed line = National Standard (9 µg/m³).
- Note: the openpyxl library cannot open this workbook (a broken drawing reference); read sheet1.xml directly or open it in Excel.

## Row 36 (us, good -> bad, fix)

Chart unchanged from the current card: HUD, *2025 Annual Homelessness Assessment Report (AHAR) to Congress, Part 1: Point-in-Time Estimates*, https://www.huduser.gov/portal/sites/default/files/pdf/2025-AHAR-Part-1.pdf, national PIT totals: 2007 647,258; 2013 590,364; 2016 549,928; 2020 580,466; 2024 771,480; 2025 745,652 (the exhibit with total people experiencing homelessness by year, 2007–2025). +35.6% = 745,652/549,928 − 1. Not re-downloaded in this pass; a checker should confirm against the AHAR trend exhibit.

## Row 40 (us, good -> good, fix)

Chart unchanged from the current card: NHTSA FARS annual fatality counts (1980 51,091; 2000 41,945; 2010 32,999; 2019 36,355; 2021 43,230; 2024 39,254). Source: NHTSA Traffic Safety Facts publication 813800, https://crashstats.nhtsa.dot.gov/Api/Public/ViewPublication/813800 (FARS overview table of fatalities by year). Not re-downloaded in this pass.

## Row 44 (us, good -> good, replace)

Series: NYTS, current (past-30-day) use of any tobacco product, high school students (grades 9–12).

- 2024 = 10.1%, 2023 = 12.6%: CDC MMWR 73(41), 17 Oct 2024, 'Tobacco Product Use Among Middle and High School Students — NYTS, United States, 2024', summary box ('current use of any tobacco product declined among high school students from 12.6% to 10.1%'), https://www.cdc.gov/mmwr/volumes/73/wr/mm7341a2.htm
- 2011 = 24.2, 2012 = 23.3, 2014 = 24.6, 2016 = 20.2, 2017 = 19.6, 2018 = 27.1, 2019 = 31.2, 2020 = 23.6, 2021 = 13.4: FDA chart 'Current Tobacco Product Use Among High School Students, National Youth Tobacco Survey, 2011–2021' ('Any Tobacco' line labels), reproduced in https://shea.senate.ca.gov/sites/shea.senate.ca.gov/files/fda_and_cdph_youth_charts_with_attribution.pdf. Cross-checks: 2019 = 31.2% in MMWR SS 68(12) abstract (https://www.cdc.gov/mmwr/volumes/68/ss/ss6812a1.htm); 2020 = 23.6% in MMWR 69(50) (https://www.cdc.gov/mmwr/volumes/69/wr/mm6950a1.htm).
- 2025 combined middle and high school = 7.2%: FDA CTP Newsroom, 'National Youth Tobacco Survey: FDA Publishes Peer-Reviewed Journal Article, Releases 2025 Findings', paragraph 3 (https://www.fda.gov/tobacco-products/ctp-newsroom/national-youth-tobacco-survey-fda-publishes-peer-reviewed-journal-article-releases-2025-findings).
- Caveat: CDC says 2011–2020 trend tests were not run because the survey moved online in 2019. 2021 was collected partly at home during the pandemic.

## Row 49 (us, good -> good, replace)

Source: FBI, *UCR Summary of Reported Crimes in the Nation, 2025*, https://cde.ucr.cjis.gov/LATEST/resources/reports/UCR_Summary_of_Reported_Crimes_in_the_Nation_2025.pdf

- 2025 = 1,534.8 and 2024 = 1,761.1: p.8, 'Property Crime Estimates' text ('estimated offense rate of 1,534.8 property crimes per 100,000 ... down from the 2024 estimated offense rate of 1,761.1').
- 2006–2022 points: p.10, Figure 2, '20-Year Property Crime Offense Rates, Estimates, 2006–2025'. Each point is the sum of the Burglary, Larceny-Theft and Motor Vehicle Theft rate rows: 2006 = 731.7+2,203.6+399.4 = 3,334.7; 2010 = 699.7+1,993.2+238.6 = 2,931.5; 2015 = 489.2+1,760.6+220.0 = 2,469.8; 2019 = 331.1+1,535.0+216.0 = 2,082.1; 2020 = 306.0+1,379.3+243.8 = 1,929.1; 2022 = 272.6+1,414.8+284.0 = 1,971.4. Check: 2024 = 231.0+1,274.1+256.0 = 1,761.1 (matches the text) and 2025 = 193.6+1,144.1+197.0 = 1,534.7 (text says 1,534.8, a rounding difference).
- 1991 = 5,140.2: FBI *CIUS 2005* Table 1, row 1991, 'Property crime rate' (archived https://webarchive.library.unt.edu/eot2008/20080918001245/http:/www.fbi.gov/ucr/05cius/data/table_01.html; also Census HS-23: 1991 property crime 5,140.2). It is the series peak.
- '20-year lows' for burglary and larceny: p.10 text above Figure 2.

## Row 52 (us, bad -> bad, replace)

Source: FRED series **FYPUGDA188S**, 'Federal Debt Held by the Public as Percent of Gross Domestic Product' (annual, fiscal year; from OMB and BEA), https://fred.stlouisfed.org/series/FYPUGDA188S. CSV: https://fred.stlouisfed.org/graph/fredgraph.csv?id=FYPUGDA188S

Values read from the CSV (observation_date = Jan 1 of the fiscal year), rounded to 1 decimal. 1946: 106.31331 (description only, not charted); 1950: 73.04212; 1960: 43.65927; 1974: 22.24246 (series low); 1980: 24.91507; 1990: 40.44175; 2000: 33.26325; 2007: 34.78666; 2010: 59.93034; 2015: 71.69547; 2020: 98.32245; 2024: 95.95966; 2025: 97.75093.

## Row 53 (us, bad -> bad, cut)

No new chart points (cut or merge per audit). Audit verdict CUT: duplicate of national debt divided by population, sourced to a news outlet, and the chart showed total debt in $T rather than per person. Row 52 is now debt as % of GDP.

## Row 56 (us, bad -> bad, replace)

Source: CMS Office of the Actuary, National Health Expenditure Accounts, file 'NHE Summary, including share of GDP, CY 1960–2024' (https://www.cms.gov/files/zip/nhe-summary-including-share-gdp-cy-1960-2024.zip), linked from the 'Historical' NHE page (https://www.cms.gov/data-research/statistics-trends-and-reports/national-health-expenditure-data/historical). In NHE24_Summary.csv, Table 1, use the row 'National Health Expenditures as a Percent of Gross Domestic Product (Percent)': 1960 5; 1970 6.9; 1980 8.9; 1990 12.1; 2000 13.3; 2005 15.5; 2010 17.2; 2015 17.4; 2019 17.7; 2020 19.7; 2022 17.6; 2024 18.
- $5.3T (5,278.6 billion) and $15,474 per capita in 2024 come from the same table's rows 'National Health Expenditures (Amount in Billions)' and '(Per Capita Amount)'.
- 20.6% in 2034: NHE Fact Sheet, 'Projected NHE, 2025–2034' paragraph (https://www.cms.gov/data-research/statistics-trends-and-reports/national-health-expenditure-data/nhe-fact-sheet).

## Row 66 (us, bad -> bad, fix)

- 2024 vs 2019 (−3) and vs 1992 (−10), 'lower ... than in all previous assessments': NCES, 'Explore Results for the 2024 NAEP Reading Assessment at Grade 12', https://nationsreportcard.gov/reports/reading/2024/g12 (first finding), and national trends page https://www.nationsreportcard.gov/reports/reading/2024/g12/national-trends/ (Figure 'Average and selected percentile scores in NAEP reading for twelfth-grade students: Various years, 1992–2024').
- 283 average (rounded): WFAE/NPR, 9 Sep 2025 ('Test scores fell three points to 283 between 2019 and 2024. They are down nearly 10 points since ... 1992'), https://www.wfae.org/education/2025-09-09/latest-round-of-nations-report-card-shows-12th-grade-math-reading-scores-at-historic-lows
- Math 150 → 147, lowest since 2005: same WFAE article; NCES press release (https://www.nationsreportcard.gov/reports/science/2024/press-release-math-reading-g12-sci-g8.docx).
- Unrounded chart values (292.1, 290.2, 286.0, 288.4, 285.5, 282.6) are from the existing card. Verify in the NAEP Data Explorer (https://www.nationsreportcard.gov/ndecore/xplore/NDE): Reading, Grade 12, National, All students, Average scale score, years 1992/1998/2005/2013/2019/2024.

## Row 71 (us, bad -> bad, cut)

Data checked (for reference; no card proposed):
- 31.8% (1999–2000), 48.5% (2007–2008), 53.8% (2013–2014), 43.7% (2017–2018): Muntner et al., JAMA 2020;324(12):1190, 'Trends in Blood Pressure Control Among US Adults With Hypertension, 1999-2000 to 2017-2018', Key Points/Abstract Results, https://pmc.ncbi.nlm.nih.gov/articles/PMC7489367/
- 53.7% (2009–2010): NHLBI/CDC workshop proceedings, Hypertension 2022, intro paragraph, https://pmc.ncbi.nlm.nih.gov/articles/PMC8903890/
- 48.4% (2015–2016): Hypertension 2022 editorial on Muntner et al., https://pmc.ncbi.nlm.nih.gov/articles/PMC9370250/
- 20.7% controlled to <130/80 (Aug 2021–Aug 2023), a different definition: NCHS Data Brief 511, Key findings, https://www.cdc.gov/nchs/products/databriefs/db511.htm

## Row 74 (us, bad -> bad, replace)

Source: Our World in Data grapher 'happiness-cantril-ladder' (data: World Happiness Report / Gallup World Poll). CSV: https://ourworldindata.org/grapher/happiness-cantril-ladder.csv, column 'Self-reported life satisfaction', Entity = United States. Values: 2011 7.27; 2012 7.082; 2014 7.119; 2016 6.993; 2017 6.886; 2019 6.9396; 2021 6.977; 2022 6.894; 2023 6.725; 2024 6.724; 2025 6.816 (2015 = 7.104, 2018 = 6.892 and 2020 = 6.951 are omitted to thin the chart).
- Cross-check: WHR 2024 lists the US score as 6.725 and WHR 2025 as 6.724, matching OWID's 2023 and 2024 values. So OWID dates each report by its last survey year.
- '23rd' comes from the existing card's source (WHR 2026 rank).

## Row 77 (us, bad -> bad, replace)

Source: Federal Reserve Bank of New York, *Quarterly Report on Household Debt and Credit*, November 2026 (2026 Q3). Underlying data workbook: https://www.newyorkfed.org/medialibrary/interactives/householdcredit/data/xls/HHD_C_Report_2026Q3.xlsx, sheet **'Page 12 Data'** ('Percent of Balance 90+ Days Delinquent by Loan Type'), column **CC**. Values: 03:Q4 9.24; 06:Q4 9.66; 08:Q4 10.18; 10:Q4 13.27 (the Q4 values peak here); 12:Q4 10.57; 14:Q4 7.31; 16:Q4 7.14; 18:Q4 7.77; 20:Q4 9.36; 22:Q4 7.67; 24:Q4 11.35; 25:Q4 12.70; 26:Q3 12.9. Landing page: https://www.newyorkfed.org/microeconomics/hhdc

## Row 80 (us, bad -> bad, fix)

Source: USGS data release 'Estimates of United States bird trends and bird group relative abundance trajectories, 1970 - 2022' (State of the Birds 2025), ScienceBase item 67acbe1ad34e329fb2045feb, file **Pct_Change_Trajectory_All.csv** (https://www.sciencebase.gov/catalog/file/get/67acbe1ad34e329fb2045feb?f=__disk__48%2F41%2Fa2%2F4841a2a6f6f8c05fe2ab0b54482bef83c410a217). Rows Group = 'Grassland', column 'Percent Change' (vs 1970): 1970 0; 1975 −5.925; 1980 −12.143; 1985 −19.874; 1990 −21.915; 1995 −20.74; 2000 −24.795; 2005 −25.534; 2010 −26.888; 2015 −31.659; 2019 −35.86; 2022 −43.259. Chart value = 100 + Percent Change (rounded to 1 decimal). 95% CI for 2022: −60.2 to −19.4.
- Same file, 2022: Waterbirds +16.037; Dabbling/Diving Ducks +24.265; Eastern Forest −26.877; Aridland −40.983.
- 3 billion / 29% (1970–2017): Rosenberg et al., Science 366:120 (2019), abstract and Results paragraph 1 ('net loss in total abundance of 2.9 billion ... a reduction of 29% ... since 1970'), https://pubmed.ncbi.nlm.nih.gov/31604313/ ; author manuscript https://www.birds.cornell.edu/home/wp-content/uploads/2019/09/DECLINE-OF-NORTH-AMERICAN-AVIFAUNA-SCIENCE-2019.pdf

## Row 82 (us, bad -> bad, replace)

Source: KFF State Health Facts, 'Alcohol-Induced Deaths and Death Rates per 100,000 Population', United States rows for each timeframe (data: CDC WONDER, NCHS mortality files), https://www.kff.org/state-health-policy-data/state-indicator/alcohol-induced-death-rate-per-100000-population/. United States (deaths; rate): 2010 25,692; 7.6 · 2012 27,762; 8.0 · 2014 30,722; 8.5 · 2016 34,865; 9.5 · 2018 37,329; 9.9 · 2019 39,043; 10.4 · 2020 49,061; 13.1 · 2021 54,258; 14.4 · 2022 51,191; 13.5 · 2023 47,938; 12.6 · 2024 46,714; 12.1.
- These are age-adjusted rates: the 2019 (10.4) and 2020 (13.1) values match NCHS Data Brief 448 key findings ('age-adjusted rate ... 10.4 in 2019 to 13.1 in 2020'), https://www.cdc.gov/nchs/products/databriefs/db448.htm, and the 2022 value matches KFF's brief ('7.97 to 13.53 deaths per 100,000 ... adjusted for population growth and age', https://www.kff.org/mental-health/issue-brief/a-look-at-the-latest-alcohol-death-data-and-change-over-the-last-decade/).
- Caveat: CDC FastStats gives 13.7 per 100,000 for 2024. That is the crude rate (46,714 deaths), not age-adjusted; https://www.cdc.gov/nchs/fastats/alcohol.htm

## Row 84 (us, bad -> bad, replace)

- 2023 = 28% and 2017 = 19% (Level 1 or below, literacy, ages 16–65): IES/NCES press release, Dec 10 2024, 'U.S. Adults Score on Par With International Average in Literacy Skills...', literacy bullet ('increased, from 19 percent in 2017 to 28 percent in 2023'), https://ies.ed.gov/learn/press-release/u-s-adults-score-par-international-average-literacy-skills-below-international-average-numeracy-and . Full report: NCES 2024-202 'Highlights of the 2023 U.S. PIAAC Results', https://ies.ed.gov/use-work/resource-library/report/first-look-ed-tab/highlights-2023-u-s-piaac-results
- 2012 ≈ 18%: LEO/PIAAC 2023 country brochure, United States, paragraph 1 ('has increased to 27 percent in 2023 (18% in 2012)'), https://leo.blogs.uni-hamburg.de/wp-content/uploads/2025/09/LEO-PIAAC-2023-Brochure_CountryStoryTable_USA-v3.pdf (its 2023 figure is 27% on a slightly different base; the chart uses NCES's 28%). NCES Fast Facts confirms that 2012/14 and 2017 were 'not measurably different': https://nces.ed.gov/fastfacts/display.asp?id=69
- 13-year-olds' NAEP LTT reading (description only): 2025 Technical and Results Appendix, table 'Average score results at age 13 in NAEP long-term trend reading ... 1971–2025', Overall average score: 1971 255; 2012 263; 2023 256; 2025 256. https://www.nationsreportcard.gov/ltt/2025/supporting-files/2025_technical_and_results_appendix_ltt.pdf

## Row 87 (us, bad -> bad, replace)

Source: BJS *Victims of Identity Theft* reports (NCVS Identity Theft Supplement), Highlights bullets:
- 2012 = ~7%: https://bjs.ojp.gov/library/publications/victims-identity-theft-2012 ('About 7% of persons age 16 or older were victims of identity theft in 2012').
- 2014 = ~7%: https://bjs.ojp.gov/library/publications/victims-identity-theft-2014 ('About 7% ... in 2014, similar to findings in 2012').
- 2016 = 10%: https://bjs.ojp.gov/content/pub/pdf/vit16.pdf, Highlights ('In 2016, 10% of persons age 16 or older had been victims').
- 2018 = ~9%: https://bjs.ojp.gov/library/publications/victims-identity-theft-2018 ('about 9% of persons age 16 or older had been victims ... during the prior 12 months').
- 2021 = 9% (23.9 million; $16.4 billion losses): https://bjs.ojp.gov/library/publications/victims-identity-theft-2021, Highlights bullets 1–2.
- Caveat: the 2021 ITS used a redesigned questionnaire (noted in BJS 'Data Breach Notifications and Identity Theft, 2021', methodology paragraph).

## Row 88 (us, bad -> bad, cut)

Checked:
- CDC, 'Antimicrobial Resistance Threats in the United States, 2021-2022' (July 2024), Key points / Findings: 'six bacterial antimicrobial-resistant hospital-onset infections increased by a combined 20% during the COVID-19 pandemic compared to the pre-pandemic period, peaking in 2021'. https://www.cdc.gov/antimicrobial-resistance/data-research/threats/update-2022.html
- CDC AR facts page: 'more than 2.8 million antimicrobial-resistant infections ... More than 35,000 people die', and 2019 report reductions 'by 18% overall'. https://www.cdc.gov/antimicrobial-resistance/data-research/facts-stats/index.html and https://www.cdc.gov/drugresistance/tracking.html
- GRAM (GBD 2021 AMR Collaborators, Lancet 2024;404:1199): 1990 = 1.06 million attributable deaths (EurekAlert release, 'In 1990, there were 1.06 million deaths directly due to AMR', https://www.eurekalert.org/news-releases/1057804); 2019 = 1.27 million (same release); 2021 = 1.14 million (Lancet abstract via https://healthdata.org/node/12105).

## Row 92 (us, bad -> bad, replace)

- 1999 = 29.4 and 2016 = 61.6: MMWR QuickStats 67(38):1079, 28 Sep 2018, 'Age-Adjusted Death Rates from Unintentional Falls Among Adults Aged ≥65 Years, by Sex — NVSS, 1999–2016', caption text ('increased 110% from 29.4 to 61.6 per 100,000'), https://www.cdc.gov/mmwr/volumes/67/wr/mm6738a9.htm
- 2007 = 47.0: MMWR 67(18):509, Burns & Kakara, 'Deaths from Falls Among Persons Aged ≥65 Years — United States, 2007–2016', summary ('29,668 ... died as the result of a fall (age-adjusted rate = 61.6 per 100,000), compared with 18,334 deaths (47.0) in 2007'), https://www.cdc.gov/mmwr/volumes/67/wr/mm6718a1.htm
- 2018–2024: Healthy People 2030 objective IVP-08 data page, table 'Total', 'Age adjusted to the year 2000 standard population', source NVSS-M: 2018 64.4; 2019 66.3; 2020 69.4; 2021 78.0; 2022 76.9; 2023 78.2; 2024 78.1. https://odphp.health.gov/healthypeople/objectives-and-data/browse-objectives/injury-prevention/reduce-fall-related-deaths-among-older-adults-ivp-08/data
- 43,020 deaths in 2024: NCHS QuickStats data table, https://stacks.cdc.gov/view/cdc/259934/cdc_259934_DS2.pdf ('All (65+) 43,020 70.3'; 70.3 is the crude rate).

## Row 100 (world, good -> good, fix)

Source: OWID grapher 'solar-pv-prices' (Nemet 2009; Farmer & Lafond 2016; IRENA), CSV https://ourworldindata.org/grapher/solar-pv-prices.csv, Entity = World, column 'Solar PV module cost' (US$ per watt, inflation-adjusted). Values: 1976 99.59758; 1980 36.604977; 1985 17.220385; 1990 12.091146; 1995 8.535535; 2000 6.495887; 2005 4.7456656; 2010 2.5118067; 2015 0.7357285; 2019 0.46694848; 2022 0.36692584; 2025 0.12021687. (1975 = 132.38 is not used, to keep the existing start year.)

## Row 101 (world, good -> good, cut)

No new chart points (cut or merge per audit). Audit verdict MERGE into row 100 (solar prices). The data issue (title says pack prices, chart label says cell prices) is moot once merged. If kept, the title must say "cell" or the chart must be replaced with BNEF pack prices.

## Row 121 (world, good -> good, fix)

- Chart: WHO Global Health Observatory indicator **SDGNTDTREATMENT** ('Reported number of people requiring interventions against NTDs', SDG 3.3.5), GLOBAL rows. API: https://ghoapi.azureedge.net/api/SDGNTDTREATMENT?$filter=SpatialDimType%20eq%20'GLOBAL'. Values: 2010 2,190,414,971; 2012 2,126,650,431; 2014 1,927,730,104; 2016 1,764,544,879; 2018 1,754,636,025; 2020 1,734,017,209; 2022 1,617,465,486; 2023 1,493,793,977; 2024 1,409,526,996.
- −36% and '63 countries had eliminated at least one disease by June 2026': WHO, *Global report on neglected tropical diseases 2026: mid-term evaluation ... Executive summary*, Overview paragraph, https://www.who.int/publications/i/item/B09964

## Row 126 (world, good -> good, replace)

Source: World Bank WDI indicator **SE.SEC.CMPT.LO.FE.ZS**, 'Lower secondary completion rate, female (% of relevant age group)', World aggregate (WLD), from the UNESCO Institute for Statistics. API: https://api.worldbank.org/v2/country/WLD/indicator/SE.SEC.CMPT.LO.FE.ZS?format=json&per_page=100. Values: 1994 54.98; 1997 56.48; 2000 59.92; 2003 65.77; 2006 68.96; 2009 72.00; 2012 74.80; 2015 75.09; 2018 75.72; 2021 78.09; 2024 77.97.
- Parity claim: WDI **SE.ENR.SECO.FM.ZS** (secondary gross enrollment GPI), World: 0.84 in 1990, 0.99 from 2013 to 2020.

## Row 128 (world, good -> good, fix)

- 2008 ≈ 25% and 2018 ≈ 21%: UNICEF press release 'Fast Facts: 10 facts illustrating why we must #EndChildMarriage', 10 Feb 2019 ('In the past decade, the proportion of women who were married as children decreased by 15 per cent, from 1 in 4 (25%) to approximately 1 in 5 (21%)'), https://www.unicef.org/press-releases/fast-facts-10-facts-illustrating-why-we-must-endchildmarriage. The years are approximate (estimates published 2018, 'past decade').
- 2022 = 19.49%: World Bank WDI indicator **SP.M18.2024.FE.ZS** (source: UNICEF), aggregate 1W (World), 2022. API: https://api.worldbank.org/v2/country/WLD/indicator/SP.M18.2024.FE.ZS?format=json. Consistent with the UNICEF May 2023 release ('declined from 21 per cent to 19 per cent'), https://www.unicef.org/press-releases/global-polycrisis-creating-uphill-battle-end-child-marriage-unicef
- 2025 = 18.468%: UNICEF SDMX data warehouse, dataflow GLOBAL_DATAFLOW, indicator **PT_F_20-24_MRD_U18**, REF_AREA **UNSDG_REGION_GLOBAL**, TIME_PERIOD 2025, DATA_SOURCE 'UNICEF estimates based on the most recent DHS, MICS and other nationally representative surveys'. Query: https://sdmx.data.unicef.org/ws/public/sdmxapi/rest/data/UNICEF,GLOBAL_DATAFLOW,1.0/UNSDG_REGION_GLOBAL.PT_F_20-24_MRD_U18..?format=csv. (The UNICEF programme-region aggregate UNICEF_PROG_REG_GLOBAL gives 20.461, a different country set.)
- '300 years', South Asia/India driving progress: UNICEF, 'Is an End to Child Marriage within Reach?' (May 2023), summary page https://data.unicef.org/resources/is-an-end-to-child-marriage-within-reach/ and UNICEF USA story https://www.unicefusa.org/stories/end-child-marriage-within-reach

## Row 133 (world, good -> good, replace)

Source: World Bank WDI indicator **EN.ATM.PM25.MC.M3**, 'PM2.5 air pollution, mean annual exposure (micrograms per cubic meter)', World (WLD). Population-weighted, from Global Burden of Disease estimates. API: https://api.worldbank.org/v2/country/WLD/indicator/EN.ATM.PM25.MC.M3?format=json&per_page=100. Values: 1990 36.67; 1995 35.51; 2000 36.85; 2005 36.38; 2010 36.03; 2015 36.54; 2017 35.01; 2019 33.38; 2020 32.50; 2021 33.20; 2023 32.87. Change 1990 to 2023: −10.4%.
- The WHO 2021 annual PM2.5 guideline is 5 µg/m³.

## Row 134 (world, good -> bad, fix)

Chart unchanged from the current card (WRI/University of Maryland Global Forest Watch tropical primary forest loss: 2002 2.66; 2010 3.31; 2016 6.13; 2020 4.21; 2024 6.73; 2025 4.29 Mha), source https://gfr.wri.org/latest-analysis-deforestation-trends. Not re-downloaded in this pass.

## Row 139 (world, good -> bad, fix)

Points from the existing cards (rows 139 and 154), UNHCR Global Trends, https://www.unhcr.org/global-trends: 2016 65.6M; 2022 108.4M; 2024 123.2M; 2025 117.8M (year-end forcibly displaced). Not re-downloaded in this pass. A checker should confirm in the Global Trends 2025 report's 'forcibly displaced worldwide' time-series figure (UNHCR Refugee Data Finder).

## Row 144 (world, good -> good, replace)

Source: Our World in Data grapher 'daily-per-capita-caloric-supply' (data: FAO Food Balance Sheets, old methodology to 2009, new from 2010). CSV: https://ourworldindata.org/grapher/daily-per-capita-caloric-supply.csv, Entity = World, column 'Daily calorie supply per person'. Values (rounded): 1961 2183.83; 1966 2295.29; 1971 2333.74; 1976 2359.12; 1981 2465.73; 1986 2549.49; 1991 2557.43; 1996 2618.19; 2001 2654.05; 2006 2692.91; 2011 2821.44; 2016 2883.49; 2020 2951.25; 2024 3013.32. 3013/2184 = +38%.
- Caveat: the break between the old and new FAO methods falls at 2009/2010.

## Row 163 (world, bad -> bad, cut)

No new chart points (cut or merge per audit). Audit verdict CUT: displacement counts include preemptive evacuations (often a life-saving success) and reflect better reporting. Data issue: the 45.8M (2024) big number was not on the chart, which ended at 26.4M in 2023. Not worth fixing given the cut.

## Row 164 (world, bad -> bad, fix)

Chart unchanged from the current card: Living Planet Index global, 1970 = 100 (1980 79.9; 1990 61.6; 2000 45.8; 2010 33.3; 2022 26.8), https://www.livingplanetindex.org/latest_results. Not re-downloaded in this pass. 26.8 implies −73.2%.

## Row 170 (world, bad -> good, fix)

Chart unchanged from the current card: FAO et al., *State of Food Security and Nutrition in the World (SOFI) 2026*, healthy-diet unaffordability, share of world population: 2017 38.4; 2019 35.4; 2020 36.9; 2022 33.5; 2024 31.9. FAO newsroom release: https://www.fao.org/newsroom/detail/un-report--global-hunger-levels-ease-for-third-consecutive-year-as-regional-disparities-persist/en. Not re-downloaded in this pass. The checker should confirm the series in SOFI 2026, the cost and affordability of a healthy diet (CoAHD) table, world row.

## Row 176 (world, bad -> good, replace)

- 2000 = 800,062 and 2023 = 107,482: CDC MMWR 73(45):1036, 14 Nov 2024, 'Progress Toward Measles Elimination — Worldwide, 2000–2023', **Table 2** (estimated measles deaths, global row), https://www.cdc.gov/mmwr/volumes/73/wr/mm7345a4.htm
- 2022 = 116,800: same report, Results / summary text ('Estimated measles deaths decreased 8%, from 116,800 in 2022 to 107,500 in 2023').
- 2024 = 95,000, −88% since 2000, ~11 million cases, MCV1 84%, MCV2 76%: WHO news release, 28 Nov 2025, 'Measles deaths down 88% since 2000, but cases surge', paragraphs 1–4, https://www.who.int/news/item/28-11-2025-measles-deaths-down-88--since-2000--but-cases-surge
- Chart values are rounded to thousands: 800, 117, 107, 95.

## Row 182 (world, bad -> bad, replace)

Source: OWID grapher 'people-living-in-democracies-autocracies' (V-Dem Regimes of the World, v-Dem 2026 release), CSV https://ourworldindata.org/grapher/people-living-in-democracies-autocracies.csv, Entity = World. Columns: 'No regime data', 'People living in closed autocracies', 'in electoral autocracies', 'in electoral democracies', 'in liberal democracies'. Share = (electoral + liberal democracies) / sum of all five columns × 100. Computed: 1950 17.5; 1975 19.4; 1977 18.4; 1978 34.4; 1980 33.6; 1985 33.8; 1990 41.9; 1995 47.3; 2000 53.0; 2005 50.3; 2010 50.0; 2015 51.9; 2016 51.1; 2017 32.6; 2020 32.0; 2024 24.0; 2025 26.5. 2025: democracies 2.18 bn, autocracies 6.04 bn.
- Regime changes behind the jumps: OWID grapher 'political-regime' (CSV https://ourworldindata.org/grapher/political-regime.csv): India Electoral autocracy from 2017; Indonesia and Mexico Electoral autocracy from 2024; Nigeria Electoral democracy again in 2025; United States Liberal to Electoral democracy in 2025 (still counted as a democracy).
- Alternative LDI: OWID grapher 'liberal-democracy-index', Entity 'World (population-weighted)': 1980 0.271, 1985 0.278, 2000 0.384, 2025 0.273.

## Row 185 (world, bad -> good, fix)

Chart unchanged from the current card: ILO/UNICEF global estimates of children in hazardous work (2000 170.5; 2008 115.3; 2012 85.3; 2016 72.5; 2020 79.0; 2024 54.0 million), https://www.ilo.org/resource/other/2024-global-estimates-child-labour-figures. Not re-downloaded in this pass. 54/170.5 = −68.3%.

## Row 187 (world, bad -> bad, replace)

Source: FAO, WFP & GNAFC, *2026 Global Report on Food Crises* (doi:10.4060/cd9424en; PDF mirror used: https://www.agensir.it/wp-content/uploads/2026/04/Global-Report-on-Food-Crises-2026.pdf). Section 2.5 'Trends in acute food insecurity 2016–2025', **Figure 2.7** ('Number of people and share of the population analysed facing high levels of acute food insecurity ... 2016 and 2025'), and **Figure 2.19** (same shares). Share values by year: 2016 11.3%; 2017 14.6%; 2018 14.0%; 2019 16.5%; 2020 21.1%; 2021 21.3%; 2022 22.7%; 2023 21.4%; 2024 22.7%; 2025 22.9%. The matching headcounts (millions) in Fig 2.7 are 105.3, 123.5, 112.8, 137.4, 159.0, 192.8, 257.8, 281.6 for 2016–2023. Note: the shares were read from PDF-extracted figure labels by x-position; a checker should confirm the 2022–2024 order against the figure image.
- 22.9%, 266 million, 47 countries, 'above 20 percent since 2020', and 11.3% in 2016: Al Jazeera, 24 Apr 2026 (https://www.aljazeera.com/news/2026/4/24/global-hunger-report-warns-of-rising-malnutrition-and-famine-risks), which also gives 22.7% for 2024; and EU Knowledge4Policy summary (https://knowledge4policy.ec.europa.eu/publication/global-report-food-crises-2026_en).

## Row 194 (world, bad -> bad, cut)

Checked (no chart proposed):
- 2026 Lancet Countdown (released 27–28 Oct 2026): 'Heat was linked to an average of 540,800 estimated deaths per year between 2016 and 2023, 68% of them (369,900) caused by climate change, up from 55% (219,100) per year in 2006–2015.' EurekAlert release https://eurekalert.org/news-releases/1148895. 'Annual average heat-related deaths rose by nearly 36% ... In 2023 alone, heat was linked to a record 710,000 deaths': UCL news https://www.ucl.ac.uk/population-health-sciences/news/2026/oct/lancet-countdown-authors-call-climate-change-be-recognised-global-health-emergency
- 2025 Lancet Countdown: 'heat-related deaths reached an estimated average 546 000 deaths annually in 2012–21, up by 63·2% from 1990–99 (indicator 1.1.5)', https://info.thelancet.com/hubfs/Press%20embargo/ClimateCountdown25.pdf; rate per 100,000 +23% since the 1990s: WHO news release 29 Oct 2025, https://www.who.int/news/item/29-10-2025-climate-inaction-is-claiming-millions-of-lives-every-year--warns-new-lancet-countdown-report
