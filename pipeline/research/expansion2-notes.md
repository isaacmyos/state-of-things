# Expansion 2 notes

New stats only. Checked against merged-stats.json (166 rows) and "Stats removed.md". Previously cut ideas were not re-added (food share of income, forest-fire loss, excess COVID deaths worldwide, blood-pressure control, terrorism, senior poverty).
Span band = last chart year minus first chart year: 50+ (>=50), decades (11-49), recent (<=10).

## Counts
- us/good 17 (50+: 2; decades: 12; recent: 3)
- us/bad 3 (decades: 1; recent: 2)
- world/good 9 (decades: 7; recent: 2)
- world/bad 1 (decades: 1)
- Total 30

## URL check (Dec 11, 2026)
Scripted curl got HTTP 200 for stateofglobalair.org, federalreserve.gov, FDIC GovDelivery, nces.ed.gov, childstats.gov, data.cdc.gov, opportunityinsights.org, worldbank.org (publication page), openknowledge.fao.org, who.int and eurekalert.org.
These returned 403 to scripts (bot blocking): cdc.gov, news.umich.edu, data.worldbank.org, ilostat.ilo.org. Every cdc.gov and umich URL was opened with a fetch tool and its text checked (quotes below). The data.worldbank.org pages are the standard indicator pages for series pulled from the WDI API. The ilostat URL came from a search result whose text is quoted below.

## Machine-readable sources used
World Bank WDI API (last updated 2026-11-11); WHO GHO OData API; ILOSTAT rplumber API; data.cdc.gov (Socrata) datasets 6rkc-nb2q, v6ab-adf5, 36ue-xht5, gj3i-hsbz, 6tn6-vc33; Federal Reserve SCF 2025 historical tables (scf2025_tables_internal_real_historical.xlsx); Opportunity Insights table1 xlsx; State of Global Air 2025 app CSV export; NCES Digest 2024 HTML tables; Fed SHED 2025 accessible-version tables.

## Items to double-check
- [us/good] Dementia: NHATS adults 72+, 4 points from a university news release. 2021 is lowered partly by COVID deaths (stated on card). Not confirmed as age-adjusted.
- [us/good] Retirement accounts: ownership was flat at 49–53% from 2001 to 2019, and part of the long rise is the shift from defined-benefit pensions to 401(k)s.
- [us/good] Tooth loss: series ends 2017–2018 (latest NHANES oral-health cycle in the NCHS table).
- [us/good] Hospital infections: only 3 survey points (2011, 2015, 2023).
- [us/good] HPV infections: latest national data 2015–2018; last estimate flagged unstable. CDC's adjusted figure is 88%; the title uses the raw 90%.
- [us/good] COVID deaths: a recovery-from-pandemic trend (2020–2024); 2022 value is the final count cited in press coverage of NCHS data.
- [us/good] Smoking in pregnancy: only 5 points; 2017–2020 not pulled.
- [us/bad] Cognitive difficulty: self-reported NHIS item; I did not check for a 2024–2025 questionnaire change.
- [us/bad] Gestational diabetes: national data begin 2016; partly reflects more screening; 2022–2023 not pulled.
- [us/bad] Mobility: chart x-axis is birth cohort (1940–1984); this is the latest edition of the series.
- [world/good] Health-cost hardship: uses the revised SDG 3.8.2 (2025). The old "10% of budget" indicator rose from 2000 to 2019, so a fact-checker should confirm they are comfortable with the new official measure.
- [world/good] Deforestation (FAO): 3 period averages, and the existing GFW "Tropical rainforest lost" card shows no such decline (different measure).
- [world/good] HPV coverage: chart window 2015–2025 chosen to fit the Recent band; full 2010–2025 series rises the same way.
- [world/good] Unemployment: record low but a small change since 1991 (5.1% to 4.8%); 2025 is an ILO modelled estimate.
- [world/good] Low birthweight and child anaemia: both flat since about 2014–2015, and the latest data are 2020 and 2019.
- [world/good] Pensions: about government programmes; the card reports coverage only.
- [world/bad] Myopia: pooled meta-analysis of heterogeneous studies, not a representative survey; weaker source than the rest.

## [us/good] Stroke death rate is down nearly 80% since 1950
- Span: 1950-2024 (74 yrs, 50+); chart direction: down
- URL: https://cdc.gov/nchs/products/databriefs/db548.htm
- 1950–2018: NCHS dataset "Age-adjusted Death Rates for Selected Major Causes of Death" (data.cdc.gov id 6rkc-nb2q, https://data.cdc.gov/d/6rkc-nb2q), Cause = Stroke, rows for 1950, 1960, 1970, 1980, 1990, 2000, 2010, 2018 (2000 US standard population).
- 2024: NCHS Data Brief 548, "Mortality in the United States, 2024", Figure 4 text: stroke 39.0 (2023) to 38.6 (2024).
- Caveat: rate rose to about 41 in 2020–2021 (not charted); the 2010–2024 plateau is stated in the description.

## [us/good] Air-pollution death rate fell by three-quarters
- Span: 1990-2023 (33 yrs, decades); chart direction: down
- URL: https://www.stateofglobalair.org/data
- All points: State of Global Air 2025 interactive data (HEI, data from IHME GBD 2023), Health > Burden, pollutant = "Air pollution" (ambient PM2.5 + household + ozone), Country = United States of America, Measure = Deaths, Metric = Rate (age-standardized, both sexes, all causes). Retrieved via the app's CSV export endpoint https://data3.zevross.com/hei/globalburden-2025/v1/burdens/country/find.csv?pollutant=airpoll&type=country&measure=death&metric=rate&region=country&names=United%20States%20of%20America ("Burden Mean" column): 1990 57.2, 1995 55.4, 2000 49.5, 2005 40.9, 2010 24.6, 2015 18.9, 2019 16.3, 2021 15.5, 2023 13.0.
- Counts in description: same export with metric=number: 1990 186,400; 2023 82,500.
- Note: the CSV's footer citation line still says "State of Global Air 2023 ... GBD 2021", but the app (heiYear 2025, heiDataYear 2023) and the values through 2023 are the SoGA 2025 release. Uncertainty interval for 2023: 7.1–21.
- Distinct from the existing EPA PM2.5-concentration card: this is a health outcome (deaths).

## [world/good] Air-pollution death rate has halved since 1990
- Span: 1990-2023 (33 yrs, decades); chart direction: down
- URL: https://www.stateofglobalair.org/data
- All points: State of Global Air 2025 interactive data (HEI / IHME GBD 2023), pollutant = "Air pollution", geography = Global, Deaths, Rate (age-standardized). CSV export endpoint https://data3.zevross.com/hei/globalburden-2025/v1/burdens/global/find.csv?pollutant=airpoll&type=global&measure=death&metric=rate&region=country&names=Global&names=Global: 1990 180, 1995 171, 2000 160, 2005 143, 2010 125, 2015 112, 2019 97.2, 2021 92.3, 2023 92.
- 2023 value of 92 also printed in the SoGA 2025 report, Table 1 ("Global 92"), and the report text says the age-standardized rate "decreased by 21% from 2013 to 2023 ... largely driven by a decline in HAP [household air pollution]".
- Counts (metric=number): 1990 7,107,000; 2023 7,915,000 (report headline: 7.9 million deaths in 2023).
- Caveat: rate flat 2020–2023 (90.9, 92.3, 93.7, 92); ambient PM2.5 and ozone death rates rose over 2013–2023 per the report.

## [us/good] Fewer older Americans are living with dementia
- Span: 2011-2021 (10 yrs, recent); chart direction: down
- URL: https://news.umich.edu/covid-accelerated-declines-in-dementia-trends-for-us-older-adults
- All four points: University of Michigan news release (July 2024) on Freedman VA & Cornman JC, "Dementia prevalence, incidence and mortality trends among US adults ages 72 and older, 2011–2021," Journals of Gerontology: Medical Sciences, doi:10.1093/gerona/glae105. Data: National Health and Aging Trends Study (NHATS), about 48,000 annual interviews. Quote: "declined from 11.9% in 2011 to 9.2% in 2019, and, after a small uptick to 9.6% in 2020, dropped to 8.2% in 2021."
- The release does not say whether rates are age-adjusted; treat as the share of the 72+ population. Intermediate NHATS years 2012–2018 are in the journal article (not charted; not verified here).
- Corroboration (not charted, different survey/method): HRS-based age-adjusted 65+ prevalence fell from 12.2% (2000) to 8.5% (2016), Hudomiet, Hurd & Rohwedder, PNAS 2022 (https://pmc.ncbi.nlm.nih.gov/articles/PMC9674270). I could not get the per-wave values from that paper's SI appendix, so I used NHATS instead.
- Caveat: the 2021 drop partly reflects COVID deaths among people with dementia (stated in the description). The pre-pandemic 2011–2019 decline is the core finding.

## [us/bad] Half of kids now out-earn their parents, down from 90%
- Span: 1940-1984 (44 yrs, decades); chart direction: down
- URL: https://opportunityinsights.org/paper/the-fading-american-dream/
- All points: Opportunity Insights online data for Chetty, Grusky, Hell, Hendren, Manduca & Narang, "The Fading American Dream: Trends in Absolute Income Mobility Since 1940," Science 356 (2017). File "table1_national_absmob_by_cohort_parpctile.xlsx" (linked from the paper page; https://opportunityinsights.org/wp-content/uploads/2018/04/table1_national_absmob_by_cohort_parpctile.xlsx), column "cohort_mean" (baseline estimate, CPI-U-RS deflated household income at age 30, children vs parents), rows cohort = 1940 0.915, 1945 0.864, 1950 0.785, 1955 0.696, 1960 0.623, 1965 0.593, 1970 0.610, 1975 0.586, 1980 0.500, 1984 0.503 (shown as %).
- Chart x-axis is birth year (not calendar year). The card year 2014 is when the 1984 cohort reached age 30. This is the latest edition of this national series; no newer cohorts have been published.
- Paper's headline: "fallen from approximately 90% for children born in 1940 to 50% for children born in the 1980s." Result is robust to the price deflator and to counting taxes and transfers (paper, Table 4 robustness file), though levels differ: e.g., with the PCE deflator, 1940 91.1% and 1984 53.8%.
- Neutrality: the card states only the trend, not the paper's causal claim about the distribution of growth.

## [us/good] Typical family wealth is up 82% since 1989
- Span: 1989-2025 (36 yrs, decades); chart direction: up
- URL: https://www.federalreserve.gov/econres/scfindex.htm
- All points: Federal Reserve, 2025 Survey of Consumer Finances, "Historical tables, estimates inflation-adjusted to 2025 dollars" (scf2025_tables_internal_real_historical.xlsx, linked from https://www.federalreserve.gov/econres/scfindex.htm), sheet "Table 4" (Family net worth, thousands of 2025 dollars), row "All families", Median columns: 1989 118.4, 1992 112.3 (not charted), 1995 122.5, 1998 143.1 (not charted), 2001 158.6, 2004 160.1, 2007 188.9, 2010 115.5, 2013 113.1, 2016 131.3, 2019 154.4, 2022 211.1, 2025 215.9.
- The 2025 Bulletin ("Changes in U.S. Family Finances from 2022 to 2025", https://www.federalreserve.gov/publications/files/scf26.pdf) says real median net worth rose 2% from 2022 to 2025.
- Caveat: gains were uneven. The bulletin says median net worth fell for families under 35 (−23%). That is distributional, so it isn't on the card.

## [us/good] More families are saving in retirement accounts
- Span: 1989-2025 (36 yrs, decades); chart direction: up
- URL: https://www.federalreserve.gov/econres/scfindex.htm
- All points: Federal Reserve SCF 2025 historical tables (2025 dollars), scf2025_tables_internal_real_historical.xlsx (linked from https://www.federalreserve.gov/econres/scfindex.htm), sheets "Table 6 YY %s & medians" (YY = 89 ... 25), row "All families", column "Retirement accounts", "Percentage of families holding asset": 1989 37.1, 1992 40.1, 1995 45.3, 1998 48.9, 2001 52.8, 2004 49.9, 2007 53.0, 2010 50.4, 2013 49.2, 2016 52.1, 2019 50.5, 2022 54.3, 2025 54.9.
- Median value for holders (second "All families" row, same column, thousands of 2025 $): 1989 27.8, 2025 106.0. The 2025 Bulletin (scf26.pdf) table shows "Retirement accounts 54.3 54.9 95.2 106.0" for 2022/2025.
- Caveat: ownership was roughly flat at 49–53% from 2001 to 2019. Retirement accounts here exclude defined-benefit pensions, and part of the rise reflects the shift from pensions to 401(k)s, which the description doesn't claim is all new saving.

## [us/good] Fewer households are without a bank account
- Span: 2009-2025 (16 yrs, decades); chart direction: down
- URL: https://content.govdelivery.com/accounts/USFDIC/bulletins/434f4e0
- 2009–2023: FDIC, 2023 FDIC National Survey of Unbanked and Underbanked Households, Executive Summary, Figure ES.1 "National Unbanked Rate, 2009–2023 (Percent)": 7.6, 8.2, 7.7, 7.0, 6.5, 5.4, 4.5, 4.2 (https://fdic.gov/household-survey/2023-fdic-national-survey-unbanked-and-underbanked-households-executive-summary).
- 2025: FDIC press release, Dec 3, 2026, on the 2025 "How America Banks" survey (renamed from the Unbanked/Underbanked survey): "95.9 percent of U.S. households were banked and 4.1 percent were unbanked," and the rate "remains at its lowest level since the FDIC survey began in 2009." The sourceUrl is FDIC's official GovDelivery bulletin. fdic.gov returned 403 to scripted requests, so I could not confirm the new report's URL on fdic.gov.
- Caveat: 2023 to 2025 (4.2 to 4.1) is not a meaningful change. The 2021 to 2023 change was also not statistically significant, per the FDIC.

## [us/good] Smoking during pregnancy fell by two-thirds since 2016
- Span: 2016-2024 (8 yrs, recent); chart direction: down
- URL: https://www.cdc.gov/nchs/data/nvsr/nvsr75/nvsr75-02.pdf
- 2016 7.2% and 2021 4.6%: NCHS Data Brief 458, "Declines in Cigarette Smoking During Pregnancy in the United States, 2016–2021" (https://cdc.gov/nchs/products/databriefs/db458.htm): "declined by more than one-third, from 7.2% to 4.6%." 2016 also in Data Brief 305.
- 2022 3.7%: MMWR QuickStats, 72(50):1355 (https://www.cdc.gov/mmwr/volumes/72/wr/mm7250a5.htm): "declined from 7.2% to 3.7% from 2016 to 2022."
- 2023 3.0% and 2024 2.4%: NVSR vol. 75 no. 2, "Births: Final Data for 2024": "2.4% reported smoking cigarettes (tobacco only) at any time while pregnant ... a 20% decline from 2023 (3.0%) ... down 67% from 2016 (7.2%)."
- Series starts in 2016 because that is the first year all states used the revised (2003) birth certificate, so national data begin then. It is a natural series start, not a chosen peak. Yearly values for 2017–2020 are in db458's data table (PDF), which I could not open.
- Caveat: the measure covers cigarettes only, not vaping.

## [us/good] COVID deaths fell more than 90% from the 2021 peak
- Span: 2020-2024 (4 yrs, recent); chart direction: down
- URL: https://cdc.gov/nchs/products/databriefs/db548.htm
- Final NCHS counts with COVID-19 as the underlying cause of death (ICD-10 U07.1):
  - 2020 350,831: NCHS STATCAST transcript, Jan 2022 ("The official 350,831 COVID-19 deaths for 2020 reflects deaths in which COVID was the underlying cause of death"), https://Www.Cdc.gov/nchs/pressroom/podcasts/2022/20220107/JANUARY_2022_STATCAST_TRANSCRIPT.pdf
  - 2021 416,893: MMWR 72(18) "Provisional Mortality Data — United States, 2022" ("12.0% (416,893 deaths) in 2021", the final 2021 figure), https://www.cdc.gov/mmwr/volumes/72/wr/mm7218a3.htm
  - 2022 186,552: final count (the provisional figure was 186,702), cited with the 2023 final data (CBS/Washington Times reports of NCHS "Mortality in the United States, 2023"). Check against NCHS Data Brief 492 (Mortality in the US, 2022).
  - 2023 49,932 and 2024 31,426: NCHS Data Brief 548, Mortality in the United States, 2024 (COVID-19 fell to 15th in 2024).
- "3rd leading cause" (2020–2021): NCHS podcast and MMWR above.
- Caveat: the series starts in 2020, when COVID deaths began (a natural start). It counts only deaths where COVID was the underlying cause. Deaths where it was a contributing cause are higher, e.g. 76,446 COVID-associated deaths in 2023.

## [us/good] Fewer adults have high cholesterol than in 2000
- Span: 2000-2023 (23 yrs, decades); chart direction: down
- URL: https://www.cdc.gov/nchs/products/databriefs/db515.htm
- All points: NCHS Data Brief 515, "Total and High-density Lipoprotein Cholesterol in Adults: United States, August 2021–August 2023" (Nov 2024), Figure 3 data table, age-adjusted prevalence of high total cholesterol (>=240 mg/dL), adults 20+: 1999–2000 18.3; 2001–2002 16.5; 2003–2004 16.8; 2005–2006 15.7; 2007–2008 14.3; 2009–2010 13.4; 2011–2012 12.9; 2013–2014 11.0; 2015–2016 12.4; 2017–March 2020 10.0; Aug 2021–Aug 2023 11.2. Plotted at each NHANES cycle's end year, as other NHANES cards on the site do.
- The headline 11.3% in the brief is crude; I used the age-adjusted 11.2% for consistency.
- The brief says the decline ran from 1999–2000 to 2013–2014, with no significant change after; the description says so.
- Earlier history (not charted): Health, United States table "Cholesterol in adults" (data.cdc.gov 6tn6-vc33) gives 20.8% age-adjusted for 1988–1994.

## [us/good] Death rate for young children fell over 80% since 1950
- Span: 1950-2024 (74 yrs, 50+); chart direction: down
- URL: https://cdc.gov/nchs/products/databriefs/db548.htm
- 1950–2018: NCHS dataset "Childhood Mortality Rates" (data.cdc.gov id v6ab-adf5, https://data.cdc.gov/d/v6ab-adf5), Age Group = "1-4 Years": 1950 139.4, 1960 109.1, 1970 84.5, 1980 63.9, 1990 46.8, 2000 32.4, 2010 26.5, 2018 24.0.
- 2023–2024: NCHS Data Brief 548, Mortality in the United States, 2024, text for Figure 3: death rate "decreased 6.2% for ages 1–4 (27.3 to 25.6)." The brief's Figure 3 data table prints 225.6 for 2024, an evident typo; the text's 25.6 matches the stated 6.2% decline.
- Caveat: the rate rose from 24.0 (2018) to 27.3 (2023), as the description says. 2019–2022 values were not pulled.
- Distinct from the existing infant mortality card (under age 1).

## [us/good] Crime against students at school fell nearly 90%
- Span: 1992-2023 (31 yrs, decades); chart direction: down
- URL: https://nces.ed.gov/programs/digest/d24/tables/dt24_228.20.asp
- All points: NCES Digest of Education Statistics 2024, Table 228.20, "Number of nonfatal victimizations against students ages 12-18 and rate of victimization per 1,000 students, by type of victimization and location: 1992 through 2023" (data from BJS National Crime Victimization Survey, School Crime Supplement), section "At school", column "Rate of victimization per 1,000 students — Total" (theft + violent): 1992 181.5, 1995 172.2, 2000 84.9, 2005 63.2, 2010 34.9, 2015 32.9, 2019 30.0, 2022 21.7, 2023 20.0.
- 2020 (11.2) and 2021 (6.8) are left out of the chart because schools were largely remote. The table footnotes those years, and including them would exaggerate the drop. 2016 has no estimate in the table (footnote 4).
- Bignumber −89% = 20.0/181.5 − 1.
- Caveat: the 2023 estimate has a wide standard error (2.86).

## [world/good] More homes have soap and water for handwashing
- Span: 2017-2024 (7 yrs, recent); chart direction: up
- URL: https://data.worldbank.org/indicator/SH.STA.HYGN.ZS?locations=1W
- All points: World Bank WDI indicator SH.STA.HYGN.ZS, "People with basic handwashing facilities including soap and water (% of population)", country = World (WLD). Source: WHO/UNICEF Joint Monitoring Programme. Pulled from the API https://api.worldbank.org/v2/country/WLD/indicator/SH.STA.HYGN.ZS?format=json (last updated 2026-11-11): 2017 68.83, 2018 70.16, 2019 71.35, 2020 72.46, 2021 73.92, 2022 75.07, 2023 77.50, 2024 78.01. The WDI world aggregate has no 2015–2016 values (country coverage too low).
- Corroboration: the JMP 2025 report (Progress on household drinking water, sanitation and hygiene 2000–2024, p. 60, https://washdata.org/report/jmp-2025-wash-households) says "Between 2015 and 2024, global coverage of basic hygiene services increased from 66% to 80%." It also notes 1.7 billion still lacked basic hygiene in 2024. JMP's own global estimate is about 2 points higher than the WDI aggregate. Values are not mixed in the chart.
- Distinct from the existing drinking-water, sanitation, and open-defecation cards (separate SDG indicator 6.2.1b).

## [world/good] Fewer people face hardship from medical bills
- Span: 2000-2022 (22 yrs, decades); chart direction: down
- URL: https://www.worldbank.org/en/topic/universalhealthcoverage/publication/2025-global-monitoring-report-gmr
- All points: World Bank WDI indicator SH_UHC_FH40, "Proportion of population facing financial hardship due to out-of-pocket health expenditure (%)", World, via https://api.worldbank.org/v2/country/WLD/indicator/SH_UHC_FH40?format=json: 2000 33.56, 2003 33.04, 2006 31.40, 2009 30.25, 2012 28.90, 2015 28.00, 2018 26.89, 2020 26.60, 2022 26.02 (every year 2000–2022 is available; a subset is charted).
- Report confirmation: World Bank publication page, Tracking UHC: 2025 Global Monitoring Report (Dec 5, 2025): "The share of the global population incurring financial hardship due to OOP ... health spending fell from 34% in 2000 to 26% in 2022." WHO fact sheet: "In 2022, 2.1 billion people faced financial hardship ... This equates to 26% of the population, a drop from 34% in 2000."
- Definition (revised SDG 3.8.2, adopted 2025): OOP health spending above 40% of the household's discretionary budget, or any OOP spending by households at or below the societal poverty line.
- Caveat for the fact-checker: under the old SDG 3.8.2 definition (OOP above 10% of the total budget), WHO GHO FINPROTECTION_CATA_TOT_10_LEVEL_SH rose from 9.57% (2000) to 13.46% (2019). WHO and the World Bank replaced that indicator in 2025, so the card uses the current official one. The decline mainly reflects fewer poor households being pushed further into poverty. The "large but non-impoverishing" component (SH_UHC_FH40_LARGE) rose from 4.65% to 5.59%.

## [world/good] Deforestation has slowed by nearly 40% since the 1990s
- Span: 2000-2025 (25 yrs, decades); chart direction: down
- URL: https://openknowledge.fao.org/server/api/core/bitstreams/2dee6e93-1988-4659-aa89-30dd20b43b15/content/FRA-2025/forest-extent-and-change.html
- All points: FAO, Global Forest Resources Assessment 2025, chapter "Forest extent and change": deforestation of 17.6 million ha per year in 1990–2000, 13.6 million ha per year in 2000–2015, and 10.9 million ha per year in 2015–2025. Each point is a period average, plotted at the period's end year (2000, 2015, 2025). FAO news release (Oct 21, 2025): "Deforestation slowed to 10.9 million hectares per year".
- Caveats: only 3 points, and they are multi-year averages. Net forest loss (deforestation minus forest expansion) fell from 10.7 Mha/yr (1990–2000) to 3.68 (2000–2015), then rose slightly to 4.12 (2015–2025). FAO data are country-reported. Satellite data on tropical primary forest (WRI/GFW, already on the site as "Tropical rainforest lost") show no comparable decline and a fire-driven record in 2024. The two cards measure different things, so a fact-checker should judge whether showing both reads as contradictory.
- South Korea is about 10 million ha.

## [us/bad] Diabetes in pregnancy is up 40% since 2016
- Span: 2016-2024 (8 yrs, recent); chart direction: up
- URL: https://www.cdc.gov/nchs/data/nvsr/nvsr75/nvsr75-02.pdf
- 2016 6.0% and 2021 8.3%: MMWR QuickStats 72(1):16 (Jan 2023), https://www.cdc.gov/mmwr/volumes/72/wr/mm7201a4.htm: "increased from 6.0% in 2016 to 8.3% in 2021."
- 2020 7.8%: NVSR vol. 71 no. 3, "Trends in Gestational Diabetes ... 2016–2020": "the overall rate of GDM was 7.8 per 100 births, an increase of 30% from 2016" (https://Www.Cdc.Gov/nchs/data/nvsr/nvsr71/nvsr71-03.pdf).
- 2024 8.5%: NVSR vol. 75 no. 2, Births: Final Data for 2024, Table C (gestational diabetes 8.5%; prepregnancy diabetes 1.3%).
- 2022 and 2023 values were not retrieved, so the chart has a gap between 2021 and 2024.
- National data start in 2016 (revised birth certificate in all states), a natural series start. Caveat: the MMWR note says GDM "might be underreported" on birth certificates, and part of the rise may reflect more screening. Risk factors behind the rise include higher maternal age and obesity.
- Bignumber math: 8.5/6.0 = +42%, rounded down to "40%" in the title.

## [us/good] Far fewer children breathe secondhand smoke
- Span: 1994-2020 (26 yrs, decades); chart direction: down
- URL: https://www.childstats.gov/americaschildren/tables/phy2a.asp?popup=true
- All points: America's Children (Federal Interagency Forum on Child and Family Statistics), Table PHY2.A "Secondhand smoke: Percentage of children ages 4–17 with specified blood cotinine levels," row "Total" under "Ages 4–17, any detectable cotinine at or above 0.05 ng/mL": 1988–1994 84.4; 1999–2000 64.2; 2001–2002 52.6; 2003–2004 61.1; 2005–2006 48.9; 2007–2008 50.0; 2009–2010 39.6; 2011–2012 37.3; 2013–2014 35.5; 2015–2016 35.6; 2017–March 2020 34.6. Data are from CDC NHANES serum cotinine, plotted at each cycle's end year.
- The table notes the 2017–March 2020 pre-pandemic data are "not strictly comparable with data for earlier years."
- Corroboration (all nonsmokers 3+, not charted): MMWR 67(48), 87.5% (1988–1991) to 25.2% (2013–2014).
- Cotinine above 0.05 ng/mL marks any recent exposure. The site's adult-smoking and teen-tobacco cards measure smoking itself, not exposure of nonsmoking children.

## [us/good] Far fewer older adults have lost all their teeth
- Span: 2000-2018 (18 yrs, decades); chart direction: down
- URL: https://data.cdc.gov/National-Center-for-Health-Statistics/DQS-NHANES-Select-Oral-Health-Prevalence-Estimates/36ue-xht5
- All points: NCHS Health, United States, "DQS NHANES Select Oral Health Prevalence Estimates" (data.cdc.gov id 36ue-xht5, updated 2026-05-28), TOPIC "Complete tooth loss", GROUP Total, SUBGROUP "60 years and older", ESTIMATE_TYPE "Percent of population, crude": 1999–2000 26.3; 2001–2002 22.7; 2003–2004 24.8; 2005–2006 19.6; 2007–2008 18.5; 2009–2010 15.3; 2011–2012 14.4; 2013–2014 14.1; 2015–2016 11.5; 2017–2018 11.6. Plotted at cycle end years.
- This is the latest NHANES oral-exam series in that dataset (it ends 2017–2018). Separately, NIH NIDCR's "Tooth Loss in Seniors" Table 2 gives 65+: 27.2% (1999–2004), 17.3% (2011–2016), 15.2% (2017–March 2020), the same direction.
- Crude, not age-adjusted. NCHS Data Brief 368 reports the age-adjusted 65+ prevalence fell from 29.9% to 13.1% (1999–2000 to 2017–2018), so the decline is not an artifact of age mix.

## [world/good] HPV vaccination of girls has nearly tripled in a decade
- Span: 2015-2025 (10 yrs, recent); chart direction: up
- URL: https://www.who.int/en/news-room/fact-sheets/detail/immunization-coverage
- All points: WHO Global Health Observatory indicator SDGHPVRECEIVED, "HPV immunization coverage estimates among primary target cohort (9-14 years old girls) (%)", SpatialDim GLOBAL (WHO/UNICEF estimates of national immunization coverage, updated 2026-07-14). From the GHO OData API https://ghoapi.azureedge.net/api/SDGHPVRECEIVED?$filter=SpatialDimType eq 'GLOBAL': 2015 12, 2017 15, 2019 17, 2021 16, 2022 20, 2023 26, 2024 31, 2025 33. Full series: 2010 4, 2011 5, 2012 7, 2013 7, 2014 11, 2016 13, 2018 15, 2020 17.
- Window choice: the chart shows 2015–2025 (10 years) so it falls in the Recent band. The full 2010–2025 series rises the same way (4 to 33), so the window does not change the direction or start at a trough.
- sourceUrl is the WHO immunization coverage fact sheet, which says: "Global coverage for the first dose of HPV vaccine in girls grew from 27% in 2023 to 31% in 2024." The GHO series gives 26 for 2023 (minor revision in the 2025 WUENIC round). Cervical cancer deaths: 349,000 in 2022 (GLOBOCAN, cited in Ilic & Ilic, Vaccines 2025, PMC12568012).
- Caveat: much of the 2022–2025 jump comes from WHO's 2022 move to a single-dose schedule and large new national programs, e.g. Bangladesh, Indonesia, Nigeria, India.

## [us/bad] More adults report trouble remembering or concentrating
- Span: 2019-2025 (6 yrs, recent); chart direction: up
- URL: https://data.cdc.gov/National-Center-for-Health-Statistics/DQS-NHIS-Adult-Summary-Health-Statistics/gj3i-hsbz
- All points: NCHS "DQS NHIS Adult Summary Health Statistics" (data.cdc.gov id gj3i-hsbz, updated 2026-08-27; also in the NCHS Data Query System), TOPIC "Any difficulty remembering or concentrating" (Functioning and disability), GROUP Total, 18 years and older, "Percent of population, crude": 2019 16.4; 2020 17.5; 2021 20.6; 2022 20.2; 2023 20.5; 2024 23.6; 2025 25.4 (95% CI 24.6–26.1).
- Age detail (same table): 18–34 years 12.7 (2019) to 25.5 (2025); 35–49 11.8 to 20.9; 50–64 16.2 to 22.8; 65+ 27.1 to 32.7. The rise is in every age group, so population aging does not explain it.
- Series starts in 2019 with the redesigned NHIS questionnaire (a natural start). The measure is self-reported ("some difficulty," "a lot," or "cannot do at all"), from the Washington Group short-set question.
- Caveat: causes are not established. I did not check for any 2024–2025 questionnaire or mode change; a fact-checker should look at the NHIS 2024–2025 survey description. Distinct from the clinical dementia card in US good, which covers adults 72+ and uses a different measure.

## [us/good] More adults could cover a $400 emergency in cash
- Span: 2013-2025 (12 yrs, decades); chart direction: up
- URL: https://www.federalreserve.gov/publications/2026-economic-well-being-of-us-households-in-2025-savings-investments.htm
- All points: Federal Reserve Board, "Economic Well-Being of U.S. Households in 2025" (May 2026), Savings and Investments section, Figure 24 "Would cover a $400 emergency expense completely using cash or its equivalent (by year)", among all adults. Values from the report's accessible version (https://www.federalreserve.gov/publications/2026-economic-well-being-of-us-households-in-2025-accessible-version.htm, Figure 24 table): 2013 50, 2014 53, 2015 54, 2016 56, 2017 59, 2018 61, 2019 63, 2020 64, 2021 68, 2022 63, 2023 63, 2024 63, 2025 63.
- The executive summary says 63% "was unchanged from the previous three years, but down from a high of 68 percent in 2021"; the description reflects that.
- "Cash or its equivalent" = cash, savings, or a credit card paid off at the next statement.
- Caveat: SHED is an online panel survey (Ipsos KnowledgePanel). Wording has been consistent since 2013.

## [us/good] More college students finish their degree
- Span: 1996-2017 (21 yrs, decades); chart direction: up
- URL: https://nces.ed.gov/programs/digest/d24/tables/dt24_326.10.asp
- All points: NCES Digest of Education Statistics 2024, Table 326.10 (prepared Dec 2024), "Graduation rate from first institution attended for first-time, full-time bachelor's degree-seeking students at 4-year postsecondary institutions," section "Graduating within 6 years after entry, male and female", row group "All 4-year institutions", Total column, by entry cohort: 1996 55.4; 2000 57.6; 2003 57.8; 2006 59.2; 2009 59.4; 2012 62.4; 2015 64.6; 2016 64.6; 2017 64.5. Not charted but in the table: 2002 57.4, 2004 58.4, 2005 58.6, 2007 59.4, 2008 59.6, 2010 59.7, 2011 60.4, 2013 63.4, 2014 64.0.
- X-axis is the entering class (fall of entry year), not the calendar year. The card year 2023 is when the 2017 class's six-year window closed. No 2025 Digest version of the table was online (dt25_326.10 returned 404 on Dec 11, 2026).
- Caveats: counts only completion at the first institution attended, so transfers who graduate elsewhere count as non-completers and the rate understates total completion. Covers Title IV 4-year institutions. Distinct from the existing "Adults with a bachelor's degree" attainment card.

## [world/good] Four in five older people now receive a pension
- Span: 2009-2023 (14 yrs, decades); chart direction: up
- URL: https://ilostat.ilo.org/the-plight-of-older-workers-in-labour-underutilization
- All points: ILOSTAT, indicator SDG_0131_SEX_SOC_RT_A (SDG 1.3.1, "Proportion of population covered by social protection floors/systems"), ref_area X01 (World), sex SEX_T, classif1 SOC_CONTIG_PENSION (persons above statutory pensionable age receiving a pension), ILO modelled estimates. Pulled from https://rplumber.ilo.org/data/indicator/?id=SDG_0131_SEX_SOC_RT_A&ref_area=X01&format=.csv: 2009 70.5, 2010 70.4, 2011 70.6, 2012 70.8, 2013 71.2, 2014 72.0, 2015 74.1, 2016 74.5, 2017 75.7, 2018 77.1, 2019 78.2, 2020 78.7, 2021 79.4, 2022 79.6, 2023 79.6.
- Text confirmation: ILOSTAT blog (sourceUrl): "According to the latest World Social Protection Report, in 2023, 79.6 per cent of people above the statutory retirement age in the world received a pension ... only 12.7 per cent ... in low-income countries compared to nearly universal coverage (96.8 per cent) in high-income nations."
- Caveats: the modelled series is revised with each report. Older editions printed 68% (2017–19 report) and 77.5% (2020–22 report), which differ from the current back-series, so don't mix vintages. The measure counts receipt of any pension (contributory or not), not whether it is adequate. Flat at 79.6% in 2022–2023.
- Neutrality note: the card reports coverage of older people, not spending levels or a preferred pension design.

## [world/good] World unemployment is the lowest since 1991
- Span: 1991-2025 (34 yrs, decades); chart direction: down
- URL: https://data.worldbank.org/indicator/SL.UEM.TOTL.ZS?locations=1W
- All points: World Bank WDI indicator SL.UEM.TOTL.ZS, "Unemployment, total (% of total labor force) (modeled ILO estimate)", World (WLD), from https://api.worldbank.org/v2/country/WLD/indicator/SL.UEM.TOTL.ZS?format=json (last updated 2026-11-11): 1991 5.12, 1995 5.92, 2000 6.11, 2003 6.48, 2007 5.77, 2009 6.41, 2015 6.00, 2019 5.59, 2020 6.59, 2022 5.23, 2024 4.81, 2025 4.79 (every year 1991–2025 is available; the 2025 value is the series minimum).
- Caveats: the 2025 value is an ILO modelled estimate and may be revised. Unemployment understates labour slack in low-income countries, where informal work and underemployment are common. The fall from 1991 is small (5.1% to 4.8%); the card's claim is the record low, not a large long-run decline.
- The WDI page blocks scripted requests (403); the values come from the WDI API for the same series.

## [world/good] Fewer babies are born underweight
- Span: 2000-2020 (20 yrs, decades); chart direction: down
- URL: https://data.worldbank.org/indicator/SH.STA.BRTW.ZS?locations=1W
- All points: World Bank WDI indicator SH.STA.BRTW.ZS, "Low-birthweight babies (% of births)", World, source UNICEF-WHO Joint Low Birthweight Estimates, from https://api.worldbank.org/v2/country/WLD/indicator/SH.STA.BRTW.ZS?format=json (last updated 2026-11-11): 2000 16.57, 2003 16.43, 2006 15.89, 2009 15.42, 2012 15.00, 2014 14.76, 2016 14.62, 2018 14.65, 2020 14.72 (every year 2000–2020 is available).
- 2020 is the latest year in the joint estimates (published 2023; Okwaraji et al., Lancet 2024), which report 14.7% (19.8 million) for 2020 vs 16.6% for 2000.
- Caveat: the rate has been flat since about 2014 (14.5–14.8). Only about 0.3 percentage points a year of progress, well short of the WHO 2030 target. The card says progress has slowed.
- The WDI and UNICEF pages block scripted requests (403); values come from the WDI API.

## [us/good] Cancer-causing HPV infections in teen girls fell 90%
- Span: 2006-2018 (12 yrs, decades); chart direction: down
- URL: https://www.cdc.gov/mmwr/volumes/70/wr/mm7012a2.htm
- All points: MMWR 70(12), "Declines in Prevalence of Human Papillomavirus Vaccine-Type Infection Among Females after Introduction of Vaccine — United States, 2003–2018" (Rosenblum et al., 2021), table, 4vHPV-type (HPV 6, 11, 16, 18) prevalence among females aged 14–19: 2003–2006 11.5 (95% CI 9.1–14.4); 2007–2010 5.0 (3.8–6.6); 2011–2014 3.3 (1.9–5.8); 2015–2018 1.1 (0.5–2.4, flagged unstable). Plotted at each period's end year. The MMWR summary states the decline was 88% (an adjusted prevalence ratio). The raw drop is 90% (11.5 to 1.1), which the title uses; a fact-checker may prefer "88%".
- Latest national data: NHANES HPV testing in this age group ends with 2015–2018 (Annals of Internal Medicine 2024, PMC11614147, uses the same periods). No newer national estimate was found.
- Caveats: 4 points; the last is statistically unstable. HPV types 16 and 18 cause most cervical cancers. The data show the drop after 2006; the card does not claim causation beyond what CDC reports. CDC also found declines among unvaccinated girls (herd effects).

## [world/bad] More children and teens are nearsighted
- Span: 2000-2023 (23 yrs, decades); chart direction: up
- URL: https://www.eurekalert.org/news-releases/1058745
- All points: Liang J et al., "Global prevalence, trend and projection of myopia in children and adolescents from 1990 to 2050: a comprehensive systematic review and meta-analysis," British Journal of Ophthalmology 2024, doi:10.1136/bjo-2024-325427 (PubMed 39317432). Period pooled prevalence per the BMJ press release on EurekAlert (sourceUrl): 24% (1990–2000), 25% (2001–2010), 30% (2011–2019), 36% (2020–2023). Abstract (as quoted by HealthDay and on PubMed): "from 24.32% (95% CI 15.23% to 33.40%) to 35.81% (95% CI 31.70% to 39.91%), observed from 1990 to 2023". Each point is a period estimate, plotted at the period's end year.
- Caveats: this is a pooled meta-analysis of 276 non-uniform studies from 50 countries (5.4 million participants), not a representative global survey. Study mix by region and age changes across periods; East Asia is heavily represented. The authors note varying definitions and study quality. The 2020–2023 jump may partly reflect COVID-era screen time and less time outdoors (the authors' suggestion, not established). Treat as a weaker source than a statistical-agency series; the confidence interval for 1990–2000 is wide (15–33%).
- sourceUrl is the publisher's (BMJ) press release; the journal page and PubMed block scripted access.

## [world/good] Fewer young children are anaemic than in 2000
- Span: 2000-2019 (19 yrs, decades); chart direction: down
- URL: https://www.who.int/data/gho/data/themes/topics/anaemia_in_women_and_children
- All points: WHO Global Health Observatory indicator NUTRITION_ANAEMIA_CHILDREN_PREV, "Prevalence of anaemia in children aged 6–59 months (%)", SpatialDim GLOBAL, Dim1 SEX_BTSX (and SEVERITY_TOTAL, same values), from https://ghoapi.azureedge.net/api/NUTRITION_ANAEMIA_CHILDREN_PREV: 2000 48.0 (95% UI 45.1–51.0), 2003 46.0, 2006 44.3, 2009 42.4, 2012 40.8, 2015 40.0, 2017 39.8, 2019 39.8 (36.0–43.8). 2019 is the last year in WHO's published series; it matches World Bank SH.ANM.CHLD.ZS, which ends in 2019 (40.5 in the WB vintage).
- "About 270 million": GHO NUTRITION_ANAEMIA_CHILDREN_NUM, GLOBAL, 2019 = 269,000 thousand (SEVERITY_TOTAL; SEX_BTSX 269,391.5 thousand).
- Caveats: flat from 2015 to 2019. The existing world/bad card "Anemia in women has risen since 2011" uses the companion women's series, so the two cards show different trends in the same WHO dataset (children improving, women worse), which is accurate. sourceUrl (WHO GHO anaemia theme page) returned HTTP 200.

## [us/good] Fewer hospital patients catch infections there
- Span: 2011-2023 (12 yrs, decades); chart direction: down
- URL: https://www.cdc.gov/hai/data/
- 2011 4.0% and 721,800 infections: Magill SS et al., "Multistate Point-Prevalence Survey of Health Care–Associated Infections," NEJM 2014;370:1198–208 (PMC4648343): "452 had 1 or more health care–associated infections (4.0%; 95% CI, 3.7 to 4.4) ... 648,000 patients with 721,800 health care–associated infections in U.S. acute care hospitals in 2011."
- 2015 3.2%: Magill SS et al., "Changes in Prevalence of Health Care–Associated Infections in U.S. Hospitals," NEJM 2018 (PMC7978499): "Fewer patients had health care–associated infections in 2015 (394 patients [3.2%; 95% CI, 2.9 to 3.5]) than in 2011." CDC's HAI annual-report page rounds this to "3%" with "an estimated 687,000 HAIs".
- 2023 2.6% and 518,000: CDC "HAIs: Reports and Data" (sourceUrl): "2.6% of hospitalized patients in the 2023 survey had one or more HAI ... an estimated 518,000 HAIs in U.S. acute care hospitals in 2023"; "Patients in the 2023 survey were 27% less likely than patients in the 2015 survey to have a HAI."
- Caveats: only 3 points, from one-day prevalence surveys of random patients in Emerging Infections Program hospitals (10 states), using the same definitions each time. The 2023 survey report is cited on the CDC page; I did not find the full 2023 paper. Supporting evidence (not charted): CDC's 2024 HAI Progress Report shows most standardized infection ratios fell in 2024 vs 2023, e.g. a 9% decrease in CLABSI.
