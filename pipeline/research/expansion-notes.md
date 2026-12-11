# Expansion notes

Scope: new stats only (none duplicate current-stats.json or longrun.json; none re-add rows the importance audit cut).
Also checked against fixes.json (written in parallel). Four of my stats duplicated its replacement rows, so I removed them: US PM2.5, credit-card serious delinquency, world calories per person, and lower-secondary completion.
Span band = last chart year minus first chart year: 50+ (≥50), decades (11–49), recent (≤10).

URL check (Dec 11, 2026, via curl): every URL resolved (200) except sites that block scripted requests
(data.worldbank.org, cdc.gov, bls.gov, oecd.org, jchs.harvard.edu, ox.ac.uk → 403; fred.stlouisfed.org/series → timeout).
Those URLs were taken from search results or are the standard series pages of the API data actually used
(World Bank WDI API, FRED CSV), so they should open in a browser.

Data pulled directly from machine-readable sources: World Bank WDI API (api.worldbank.org, last updated 2026-11-11),
FRED CSVs, WHO GHO OData API, OWID grapher CSVs, FAO FFPI workbook, Census h04.xlsx and HVS histtab19.xlsx,
EPA pm25_national_trends_2025.xlsx, EPA Automotive Trends 2025 PDF Table 2.1, MSHA coal fatality table,
NIFC wildfire table, NCES Digest table 219.70, NY Fed HHDC 2026Q3 workbook.

## Stats to double-check (flagged as unsure)
- [us/good] Teen drinking: only 3 points (2000, 2024, 2025); intermediate MTF years should be added.
- [us/good] Food share of income: chart mixes two USDA ERS data vintages.
- [us/bad] Trust in others: GSS series via OWID ends in 2018; newer GSS waves (2021–24, web mode) not included.
- [us/bad] Kindergarten MMR: 2020–21 to 2023–24 values recalled from CDC MMWR series; confirm in SchoolVaxView.
- [us/bad] Heat deaths: only 4 points; 2024 value is from an MMWR QuickStats, the others from a JAMA letter (same ICD codes).
- [us/bad] Rent burden: 2001, 2019 and 2022 counts derived from JCHS's stated changes relative to 2023.
- [world/bad] AMR deaths: 1990 value (~1.06M) derived from the "about 8% rise 1990–2021" statement.
- [world/bad] Learning poverty: 2022 value is a simulation; 2015 uses an older data vintage.
- [world/good] Global Gini: 2008 point is from an older World Bank vintage.
- [world/good] Hepatitis B in under-5s: values rounded to 0.1, so the chart is coarse.
- [world/good] Terrorism deaths: GTD public data end in 2021.
- [world/bad] Excess COVID deaths: model estimate (The Economist); WHO's own estimate is lower for 2020–21.
- [world/bad] Landmine casualties and malaria incidence: only 3 points each.

## [us/good] Prime-age employment is near a record high
- Span: 1950–2025 (75 yrs, 50+)
- URL: https://fred.stlouisfed.org/series/LNS12300060
- Chart points: BLS Current Population Survey series LNS12300060 (Employment-population ratio, 25–54 yrs, seasonally adjusted), via FRED; annual averages of monthly values computed for 1950, 1960, 1970, 1980, 1990, 2000, 2010, 2020, 2023, 2025. Jan–Nov 2026 average is also 80.6. Long-run rise partly reflects more women working.

## [us/good] Typical full-time pay is up 18% since 1980, after inflation
- Span: 1980–2025 (45 yrs, decades)
- URL: https://fred.stlouisfed.org/series/LES1252881600Q
- Chart points: BLS CPS series LES1252881600Q (Employed full time: median usual weekly real earnings, wage and salary workers 16+, 1982–84 CPI-adjusted dollars), via FRED; annual averages of the four quarters: 1980 317.5, 1985 319.25, 1990 315.75, 1995 314.25, 2000 334.25, 2010 342.25, 2019 358.75, 2020 380.0, 2022 361.5, 2025 375.0. The 2020 spike reflects job losses concentrated among lower-paid workers.

## [us/good] US output per person has quadrupled since 1950
- Span: 1950–2025 (75 yrs, 50+)
- URL: https://fred.stlouisfed.org/series/A939RX0Q048SBEA
- Chart points: BEA via FRED series A939RX0Q048SBEA (Real gross domestic product per capita, chained 2017 dollars, quarterly SAAR); annual averages of quarters: 1950 16,206; 1960 19,365; 1970 25,923; 1980 31,869; 1990 40,192; 2000 49,915; 2010 54,188; 2020 61,127; 2025 70,020.

## [us/bad] Prices are 26% higher than in 2019
- Span: 2013–2025 (12 yrs, decades)
- URL: https://fred.stlouisfed.org/series/CPIAUCSL
- Chart points: BLS CPI-U All items, series CUSR0000SA0 / FRED CPIAUCSL (seasonally adjusted), annual averages of monthly values: 2013 233.0, 2015 237.0, 2017 245.1, 2019 255.65, 2020 258.86, 2021 270.97, 2022 292.63, 2023 304.70, 2024 313.70, 2025 321.96. 2013→2019 = +9.7%; 2019→2025 = +25.9%. Note: 2025 average uses 11 months (no October 2025 CPI was published).

## [us/bad] Grocery prices are up 30% since 2019
- Span: 2013–2025 (12 yrs, decades)
- URL: https://fred.stlouisfed.org/series/CUUR0000SAF11
- Chart points: BLS CPI-U Food at home, series CUUR0000SAF11 (via FRED), annual averages of monthly values: 2019 241.77, 2020 250.23, 2021 258.89, 2022 288.45, 2023 302.93, 2024 306.54, 2025 313.27; 2015 242.25. 2013 233.87, 2017 238.59. 2025 average uses 11 months (no October 2025 CPI). 2019→2025 = +29.6%.

## [us/bad] Child care prices rose nearly twice as fast as inflation
- Span: 1991–2025 (34 yrs, decades)
- URL: https://data.bls.gov/timeseries/CUUR0000SEEB03
- Chart points: BLS CPI-U series CUUR0000SEEB03 'Day care and preschool' (base Dec 1990 = 100), annual averages as compiled by Our World in Data (indicator 1210094, 'US consumer prices' dataset from BLS): 1991 103.2, 1995 124.5, 2000 156.3, 2005 195.4, 2010 240.432, 2015 283.099, 2020 311.888, 2025 386.417. All-items CPI-U annual average 1991 136.2 → 2025 321.96 (+136%).

## [us/bad] Renters who are cost-burdened hit a record
- Span: 2001–2024 (23 yrs, decades)
- URL: https://www.jchs.harvard.edu/blog/renters-affordability-challenges-worsened-last-year
- Chart points: Harvard Joint Center for Housing Studies tabulations of Census ACS 1-year data. 2023 = 22.6M ('all-time high of 22.6 million'); 2022 = 22.4M (2023 minus the stated 209,000 increase); 2019 = 20.4M and 2001 = 14.8M (2023 minus the stated increases of 2.2M since 2019 and 7.8M since 2001), JCHS blog Jan 2025. 2024 = 22.7M from JCHS 'America's Rental Housing 2026', Figure 3. Share: about 49–50% in 2023–24 (Census: 49.7% in 2023; CRS R48945: 49.4% in 2024).

## [us/bad] Income inequality is near its highest on record
- Span: 1967–2025 (58 yrs, 50+)
- URL: https://www.census.gov/data/tables/time-series/demo/income-poverty/historical-income-households.html
- Chart points: Census Bureau Historical Income Tables, Table H-4 'Gini Indexes for Households, by Race and Hispanic Origin' (h04.xlsx), 'All races' column: 1967 0.397, 1970 0.394, 1980 0.403, 1990 0.428, 2000 0.462, 2010 0.470, 2019 0.484, 2021 0.494, 2025 0.490. Census notes a survey redesign in 1993 that raised measured inequality.

## [us/bad] Americans save less of their income than in the 1970s
- Span: 1960–2025 (65 yrs, 50+)
- URL: https://fred.stlouisfed.org/series/PSAVERT
- Chart points: BEA NIPA via FRED series PSAVERT (Personal saving rate, monthly SAAR); annual averages: 1960 10.07, 1965 11.44, 1970 12.8, 1975 13.41, 1985 9.11, 1995 6.85, 2005 2.25, 2015 5.85, 2020 15.09, 2025 5.41.

## [us/bad] Depression rose 60% in a decade
- Span: 2014–2023 (9 yrs, recent)
- URL: https://www.cdc.gov/nchs/products/databriefs/db527.htm
- Chart points: NCHS Data Brief No. 527 (April 2025), Figure 3 data table, total age 12+: 2013–2014 8.2%; 2015–2016 7.3%; 2017–March 2020 8.3%; Aug 2021–Aug 2023 13.1%. Plotted at the end year of each NHANES cycle (2014, 2016, 2020, 2023).

## [us/bad] Fewer kindergartners are fully vaccinated against measles
- Span: 2020–2026 (6 yrs, recent)
- URL: https://www.cdc.gov/schoolvaxview/data/index.html
- Chart points: CDC SchoolVaxView kindergarten coverage (MMWR series 'Vaccination coverage and exemptions among kindergartners'): 2019–20 95.2; 2020–21 93.9; 2021–22 93.0; 2022–23 93.1; 2023–24 92.7; 2024–25 92.5; 2025–26 92.4 (CDC data posted Aug 17, 2026, as reported by AP/CBS/The Scientist; 95.2→93.9→…→92.4 sequence also shown in The Scientist chart). Exemptions 3.6% (2024–25) → 4.2% (2025–26). Fact-checker: confirm the 2021–22 to 2023–24 values in the SchoolVaxView interactive.

## [us/bad] Heat deaths more than doubled since 1999
- Span: 1999–2024 (25 yrs, decades)
- URL: https://www.cdc.gov/mmwr/volumes/75/wr/mm7534a3.htm
- Chart points: 1999 (1,069), 2004 (311, series low) and 2023 (2,325): Howard et al., JAMA research letter, Aug 26 2024, from CDC WONDER multiple-cause-of-death data. 2024 (2,391): CDC MMWR QuickStats, vol. 75 no. 34 ('In 2024, a total of 2,391 heat-related deaths were reported'), NCHS NVSS. Same ICD-10 definition (X30, T67, P81.0).

## [us/bad] Young adults' homeownership is below its 2004 peak
- Span: 1994–2025 (31 yrs, decades)
- URL: https://www.census.gov/housing/hvs/data/histtabs.html
- Chart points: Census Bureau Housing Vacancies and Homeownership survey, Historical Table 19 'Homeownership Rates by Age of Householder: 1994 to Present' (histtab19.xlsx), column 'Under 35 years'; annual averages of the four quarterly values: 1994 37.4, 1998 39.4, 2002 42.0, 2004 43.1, 2008 41.0, 2012 36.7, 2016 34.6, 2020 39.1, 2022 39.0, 2025 37.1. 2026 Q1–Q3 average 36.2.

## [us/good] Coal mining is 97% less deadly than in 1907
- Span: 1907–2025 (118 yrs, 50+)
- URL: https://www.msha.gov/coal-fatalities
- Chart points: MSHA 'Coal Fatalities for 1900 Through 2025' table (Year / Miners / Fatalities); rate = fatalities ÷ miners × 100,000: 1907 3,242/680,492 = 476; 1920 2,272/784,621 = 290; 1930 2,063/644,006 = 320; 1940 1,388/533,267 = 260; 1950 643/483,239 = 133; 1970 260/144,480 = 180; 1980 133/253,007 = 53; 1990 66/168,625 = 39; 2000 38/108,098 = 35; 2010 48/135,500 = 35; 2025 8/62,246 = 13. Deaths: 3,242 (1907) vs 8 (2025).

## [us/good] New cars' fuel economy has doubled since 1975
- Span: 1975–2024 (49 yrs, decades)
- URL: https://www.epa.gov/system/files/documents/2026-02/420r26001.pdf
- Chart points: EPA Automotive Trends Report 2025 (EPA-420-R-26-001, Feb 2026), Table 2.1 'Production and Fuel Economy for Model Year 1975–2025', column Real-World FE (MPG): 1975 13.1, 1980 19.2, 1987 22.0, 1995 20.5, 2004 19.3, 2010 22.6, 2015 24.6, 2020 25.4, 2024 27.2 (record; MY2025 preliminary 28.1 not used).

## [us/good] High school dropout rate fell to a record low
- Span: 1960–2022 (62 yrs, 50+)
- URL: https://nces.ed.gov/programs/digest/d23/tables/dt23_219.70.asp
- Chart points: NCES Digest of Education Statistics 2023, Table 219.70 'Percentage of high school dropouts among persons 16 to 24 years old (status dropout rate)', column Total: 1960 27.2, 1970 15.0, 1980 14.1, 1990 12.1, 2000 10.9, 2005 9.4, 2010 7.4, 2015 5.9, 2022 5.0. Footnotes mark method changes in 1992 and 2003/2010 (CPS → ACS from 2010).

## [us/bad] Wildfires burn over twice the land they did 30 years ago
- Span: 1995–2025 (30 yrs, decades)
- URL: https://www.nifc.gov/fire-information/statistics/wildfires
- Chart points: National Interagency Fire Center, 'Total Wildland Fires and Acres (1983–2025)' table (National Interagency Coordination Center). 10-year averages computed from the annual Acres column: 1986–95 2.94M; 1996–2005 5.48M; 2006–15 6.99M; 2016–25 7.05M. Single years vary a lot (2020: 10.1M; 2025: 5.1M). 2004 is flagged with an asterisk by NIFC (8,097,880).

## [us/good] Women's pay gap has narrowed by half since 1979
- Span: 1979–2025 (46 yrs, decades)
- URL: https://www.bls.gov/opub/reports/womens-earnings/2024/home.htm
- Chart points: BLS CPS annual averages of median usual weekly earnings, full-time wage and salary workers, via FRED: women = LEU0252882700A, men = LEU0252881800A. Ratio = women ÷ men: 1979 182/292 = 62.3 (matches BLS 'Highlights of Women's Earnings in 2024' table, 62.3); 1985 277/407; 1990 346/481; 1995 406/538; 2000 493/641; 2005 585/722; 2010 669/824; 2015 726/895; 2020 891/1082; 2025 1089/1326 = 82.1. BLS report: ratio stayed in the 81–84% range 2010–2024. Gap 37.7 → 17.9 points.

## [us/good] Teen drinking has fallen by nearly half since 2000
- Span: 2000–2025 (25 yrs, decades)
- URL: https://nida.nih.gov/news-events/news-releases/2025/12/reported-use-of-most-drugs-remains-low-among-us-teens
- Chart points: Monitoring the Future (Univ. of Michigan, funded by NIDA). 2025: 41% of 12th graders used alcohol in past 12 months (NIDA Dec 2025 release). 2000: 73% and 2024: 42% (MTF 2024 results as reported Dec 2024: '73% to 42% in 12th grade' from 2000 to 2024). Fact-checker: fill intermediate years from MTF Table 'Trends in annual prevalence of alcohol use, grade 12' (monitoringthefuture.org data tables). Unsure: only 3 points; the NIDA URL is the Spanish-release's English counterpart and should be confirmed.

## [us/good] Food takes a much smaller share of income than in 1960
- Span: 1960–2025 (65 yrs, 50+)
- URL: https://www.ers.usda.gov/data-products/ag-and-food-statistics-charting-the-essentials/food-prices-and-spending
- Chart points: USDA ERS Food Expenditure Series. 1960 16.8, 2000 9.9, 2018 9.7: ERS Chart of Note 95223 (2019 vintage). 2025 9.7: ERS chart 76967 / 'Food Prices and Spending' (June 2026), current vintage (BEA revised disposable income in 2024, so post-1997 values shifted; current vintage gives 10.4% for 1997). Caveat: points mix two data vintages; long-run decline is not in doubt but exact values differ by vintage (e.g., 1960 shown as 17.0 in other ERS charts).

## [us/bad] Fewer Americans say most people can be trusted
- Span: 1972–2018 (46 yrs, decades)
- URL: https://ourworldindata.org/grapher/interpersonal-trust-in-the-us
- Chart points: OWID grapher 'interpersonal-trust-in-the-us' (NORC General Social Survey variable TRUST, weighted WTSSCOMP): 1972 46.25, 1980 44.29, 1990 38.38, 2000 35.14, 2010 32.24, 2018 31.85. Pew (May 2025) cites the same GSS trend (46% in 1972 to 34% in 2018) and its own 2023–24 poll at 34%. UNSURE: GSS 2021–2024 waves exist (mode change to web in 2021) and are not in this OWID series; update if a consistent newer value is available.

## [us/bad] US teens' math score fell to its lowest on record
- Span: 2003–2025 (22 yrs, decades)
- URL: https://www.oecd.org/en/publications/pisa-2025-results-volume-i_73451bc5-en.html
- Chart points: OECD PISA 2025 Results (Volume I), Sept 2026; series via OWID grapher 'pisa-test-score-mean-performance-on-the-mathematics-scale', entity United States: 2003 482.9, 2006 474.4, 2009 487.4, 2012 481.4, 2015 469.6, 2018 478.2, 2022 464.9, 2025 462.8. Reading: 2018 505.4 → 2025 489.5. US 2025 math is about equal to the OECD average (463.0).

## [us/good] Mortgage delinquency is near a record low
- Span: 1991–2025 (34 yrs, decades)
- URL: https://fred.stlouisfed.org/series/DRSFRMACBS
- Chart points: Federal Reserve Board, Charge-off and Delinquency Rates on Loans and Leases at Commercial Banks, via FRED series DRSFRMACBS (seasonally adjusted, quarterly); annual averages of quarters: 1991 3.19, 1995 2.13, 2000 2.06, 2005 1.55 (series low), 2008 4.98, 2010 10.88 (peak), 2013 9.00, 2016 4.47, 2019 2.52, 2022 1.92, 2025 1.79. 2026 Q1–Q3 average 1.85.

## [us/good] Debt payments take a smaller bite of household income
- Span: 2005–2025 (20 yrs, decades)
- URL: https://fred.stlouisfed.org/series/TDSP
- Chart points: Federal Reserve Board Household Debt Service Ratio, via FRED series TDSP (quarterly, SA); annual averages of quarters: 2005 14.95, 2007 15.68 (peak), 2009 15.21, 2011 13.02, 2013 11.91, 2015 11.60, 2017 11.78, 2019 11.63, 2021 9.78 (low), 2023 10.75, 2025 11.20. FRED's current vintage begins in 2005.

## [us/good] Home broadband went from rare to nearly universal
- Span: 2000–2024 (24 yrs, decades)
- URL: https://data.worldbank.org/indicator/IT.NET.BBND.P2?locations=US
- Chart points: World Bank WDI IT.NET.BBND.P2 (ITU World Telecommunication/ICT Indicators), USA: 2000 2.51, 2003 9.57, 2006 20.16, 2009 25.97, 2012 29.17, 2015 31.34, 2018 33.06, 2021 37.01, 2024 38.86. Census ACS: share of households with a broadband subscription rose from 81% (2016) to 90% (2021).

## [us/good] The US economy uses far less energy per dollar
- Span: 2000–2022 (22 yrs, decades)
- URL: https://data.worldbank.org/indicator/EG.EGY.PRIM.PP.KD?locations=US
- Chart points: World Bank WDI EG.EGY.PRIM.PP.KD (Energy intensity level of primary energy; IEA/UN Statistics Division/IRENA SDG 7.3.1 data), USA: 2000 6.72, 2004 6.23, 2008 5.65, 2012 5.13, 2016 4.75, 2019 4.51, 2020 4.27, 2022 4.17.

## [us/good] A smaller share of health spending comes out of pocket
- Span: 2000–2023 (23 yrs, decades)
- URL: https://data.worldbank.org/indicator/SH.XPD.OOPC.CH.ZS?locations=US
- Chart points: World Bank WDI SH.XPD.OOPC.CH.ZS (WHO Global Health Expenditure Database), USA: 2000 15.12, 2005 13.91, 2010 12.37, 2015 11.75, 2019 11.31, 2020 10.07, 2023 10.93. CMS National Health Expenditure data show the same direction.

## [us/bad] Billion-dollar weather disasters are far more frequent
- Span: 2020–2024 (4 yrs, recent)
- URL: https://www.ncei.noaa.gov/access/billions/
- Chart points: NOAA NCEI U.S. Billion-Dollar Weather and Climate Disasters (CPI-adjusted to 2024 $). 2024: 27; 2023: 28 (record); 2022: 18; 2021: 20; 2020: 22 (NOAA Climate.gov year-in-review posts by A. Smith; 2024 post: '1980–2023 annual average … is 9.0 events; the annual average for the most recent 5 years (2020–2024) is 23.0'). NCEI retired this product in 2025, so 2024 is the final year. Earlier annual counts (1980 onward) are in the NCEI time-series tool and could extend the chart; not added here because the CSV endpoint was not reachable.

## [world/good] Average income per person has tripled since 1960
- Span: 1960–2025 (65 yrs, 50+)
- URL: https://data.worldbank.org/indicator/NY.GDP.PCAP.KD?locations=1W
- Chart points: World Bank WDI series NY.GDP.PCAP.KD (GDP per capita, constant 2015 US$), country code WLD/1W, values for 1960, 1970, 1980, 1990, 2000, 2010, 2020, 2025 (rounded to $1). Pulled via api.worldbank.org, last updated 2026-11-11.

## [world/good] Teen birth rate worldwide fell by more than half
- Span: 1960–2024 (64 yrs, 50+)
- URL: https://data.worldbank.org/indicator/SP.ADO.TFRT?locations=1W
- Chart points: World Bank WDI SP.ADO.TFRT (Adolescent fertility rate; underlying source UN World Population Prospects), WLD, years 1960–2024 as listed.

## [world/good] College enrollment worldwide nearly quadrupled
- Span: 1975–2024 (49 yrs, decades)
- URL: https://data.worldbank.org/indicator/SE.TER.ENRR?locations=1W
- Chart points: World Bank WDI SE.TER.ENRR (UNESCO Institute for Statistics), WLD: 1975 11.53, 1985 13.62, 1995 16.34, 2005 24.33, 2015 36.61, 2024 43.62. (The 1970 value of 17.4 was skipped because it breaks with the 1971–75 series, an apparent coverage artifact.)

## [world/good] Adults' average schooling has grown ninefold since 1900
- Span: 1900–2020 (120 yrs, 50+)
- URL: https://ourworldindata.org/grapher/mean-years-of-schooling-long-run
- Chart points: OWID grapher 'mean-years-of-schooling-long-run' (Barro & Lee 2015; Lee & Lee 2016), entity World, columns Year / 'Average years of schooling': 1900 1.008, 1930 2.018, 1950 3.034, 1970 4.316, 1990 6.175, 2000 7.282, 2010 8.150, 2020 8.841.

## [world/good] Girls now attend secondary school about as often as boys
- Span: 1970–2020 (50 yrs, 50+)
- URL: https://data.worldbank.org/indicator/SE.ENR.SECO.FM.ZS?locations=1W
- Chart points: World Bank WDI SE.ENR.SECO.FM.ZS (School enrollment, secondary (gross), gender parity index), WLD: 1970 0.76, 1980 0.82, 1990 0.84, 2000 0.92, 2010 0.97, 2020 0.99 (latest world value).

## [world/good] Most adults now have a bank or mobile-money account
- Span: 2011–2024 (13 yrs, decades)
- URL: https://data.worldbank.org/indicator/FX.OWN.TOTL.ZS?locations=1W
- Chart points: World Bank WDI FX.OWN.TOTL.ZS (Global Findex database), WLD, all five survey waves 2011, 2014, 2017, 2021, 2024.

## [world/good] Newborn death rate halved since 1990
- Span: 1990–2024 (34 yrs, decades)
- URL: https://data.worldbank.org/indicator/SH.DYN.NMRT?locations=1W
- Chart points: World Bank WDI SH.DYN.NMRT (Mortality rate, neonatal; source UN Inter-agency Group for Child Mortality Estimation), WLD, 1990–2024 at 5-year steps plus 2024.

## [world/good] Risk of dying early from chronic disease fell
- Span: 2000–2021 (21 yrs, decades)
- URL: https://data.worldbank.org/indicator/SH.DYN.NCOM.ZS?locations=1W
- Chart points: World Bank WDI SH.DYN.NCOM.ZS (WHO Global Health Estimates; SDG 3.4.1), WLD: 2000 22.56, 2005 21.32, 2010 19.96, 2015 18.86, 2019 18.48, 2021 18.29.

## [world/good] Global suicide rate fell by a quarter
- Span: 2000–2021 (21 yrs, decades)
- URL: https://data.worldbank.org/indicator/SH.STA.SUIC.P5?locations=1W
- Chart points: World Bank WDI SH.STA.SUIC.P5 (WHO Global Health Estimates), WLD: 2000 12.51, 2005 11.73, 2010 10.67, 2015 9.74, 2019 9.42, 2021 9.13.

## [world/good] Sulfur dioxide pollution fell by half since 1979
- Span: 1950–2022 (72 yrs, 50+)
- URL: https://ourworldindata.org/grapher/so-emissions-by-world-region-in-million-tonnes
- Chart points: OWID grapher 'so-emissions-by-world-region-in-million-tonnes' (Community Emissions Data System, CEDS), entity World, values in tonnes divided by 1e6: 1950 56.14, 1970 124.13, 1979 141.00 (series peak), 1990 135.49, 2000 107.80, 2010 105.69, 2020 69.56, 2022 73.47.

## [world/good] Child wasting fell by a quarter since 2000
- Span: 2000–2024 (24 yrs, decades)
- URL: https://data.worldbank.org/indicator/SH.STA.WAST.ZS?locations=1W
- Chart points: World Bank WDI SH.STA.WAST.ZS (UNICEF/WHO/World Bank Joint Child Malnutrition Estimates), WLD: 2000 8.78, 2005 8.33, 2010 7.68, 2015 7.10, 2020 6.71, 2024 6.60.

## [world/good] Women's share of seats in parliament more than doubled
- Span: 1997–2025 (28 yrs, decades)
- URL: https://data.worldbank.org/indicator/SG.GEN.PARL.ZS?locations=1W
- Chart points: World Bank WDI SG.GEN.PARL.ZS (Inter-Parliamentary Union), WLD: 1997 11.69, 2000 13.90, 2005 16.47, 2010 19.16, 2015 22.85, 2020 25.58, 2025 27.25.

## [world/good] Protected land keeps growing
- Span: 2013–2025 (12 yrs, decades)
- URL: https://data.worldbank.org/indicator/ER.LND.PTLD.ZS?locations=1W
- Chart points: World Bank WDI ER.LND.PTLD.ZS (UNEP-WCMC World Database on Protected Areas), WLD: 2013 14.95, 2015 15.00, 2017 15.13, 2019 15.11, 2021 15.79, 2023 16.08, 2025 16.51.

## [world/good] Mobile phones went from rare to nearly universal
- Span: 1990–2025 (35 yrs, decades)
- URL: https://data.worldbank.org/indicator/IT.CEL.SETS.P2?locations=1W
- Chart points: World Bank WDI IT.CEL.SETS.P2 (ITU), WLD: 1990 0.21, 1995 1.59, 2005 33.9, 2010 76.6, 2015 96.1, 2020 104.8, 2025 111.5. (WB world aggregate has no values for 2000–2004.)

## [world/good] Terrorism deaths fell three-quarters from their 2014 peak
- Span: 2000–2021 (21 yrs, decades)
- URL: https://ourworldindata.org/grapher/fatalities-from-terrorism
- Chart points: OWID grapher 'fatalities-from-terrorism' (Global Terrorism Database, START, University of Maryland), entity World, yearly totals as listed. GTD public data end in 2021.

## [world/bad] Anemia in women has risen since 2011
- Span: 2000–2023 (23 yrs, decades)
- URL: https://data.worldbank.org/indicator/SH.ANM.ALLW.ZS?locations=1W
- Chart points: World Bank WDI SH.ANM.ALLW.ZS (WHO Global Health Observatory anaemia estimates), WLD: 2000 29.37, 2005 28.42, 2010 27.63, 2011 27.59, 2015 28.04, 2019 28.96, 2023 30.72.

## [world/bad] Forest lost to wildfires hit a record
- Span: 2001–2024 (23 yrs, decades)
- URL: https://ourworldindata.org/grapher/tree-cover-loss-from-wildfires
- Chart points: OWID grapher 'tree-cover-loss-from-wildfires' (Global Forest Watch / WRI, University of Maryland), entity World, column 'Wildfire' (hectares ÷ 1e6): 2001 2.526, 2004 5.619, 2008 4.290, 2012 6.929, 2016 9.061, 2020 9.108, 2023 11.954, 2024 13.877.

## [world/bad] Plastic production has grown 230-fold since 1950
- Span: 1950–2019 (69 yrs, 50+)
- URL: https://ourworldindata.org/grapher/global-plastics-production
- Chart points: OWID grapher 'global-plastics-production' (Geyer et al. 2017, Science Advances, to 2015; OECD Global Plastics Outlook 2022 for 2016–2019), entity World, tonnes ÷ 1e6: 1950 2, 1960 8, 1970 35, 1980 70, 1990 120, 2000 213, 2010 313, 2019 459.7.

## [world/bad] Oceans are growing more acidic
- Span: 1992–2024 (32 yrs, decades)
- URL: https://ourworldindata.org/grapher/seawater-ph
- Chart points: OWID grapher 'seawater-ph' (Hawaii Ocean Time-series, Station ALOHA; Dore et al. 2009, updated), entity Hawaii, column 'Annual average', value on the last observation of each listed year: 1992 8.1068, 1996 8.0978, 2000 8.0854, 2004 8.0899, 2008 8.0800, 2012 8.0718, 2016 8.0681, 2020 8.0517, 2024 8.0424. '~16% more acidic' = 10^0.065 ≈ 1.16 increase in hydrogen-ion concentration.

## [world/bad] The COVID pandemic caused about 26 million excess deaths
- Span: 2020–2023 (3 yrs, recent)
- URL: https://ourworldindata.org/grapher/excess-deaths-cumulative-economist-single-entity
- Chart points: OWID grapher 'excess-deaths-cumulative-economist-single-entity' (The Economist excess-mortality model), entity World, column 'Central estimate' at the last weekly estimate of each year: 2020-12-28 4,937,022; 2021-12-27 15,692,055; 2022-12-26 21,906,348; 2023-12-25 25,647,560 (95% interval 18.9M–33.8M). Confirmed COVID deaths on 2023-12-25: 7,010,794. The Economist stopped updating after 2023. WHO's own estimate for 2020–21 alone is 14.9M.

## [world/bad] World food prices are far above 2000, after inflation
- Span: 1990–2025 (35 yrs, decades)
- URL: https://www.fao.org/worldfoodsituation/foodpricesindex/en/
- Chart points: FAO workbook 'food_price_index_nominal_real.xlsx' (linked from the FFPI page as 'Nominal and real indices from 1990 onwards'), sheet FFPI_Historical, column 'Real', annual rows: 1990 76.63, 1995 83.62, 2000 67.48, 2005 77.17, 2008 114.55, 2011 118.73, 2015 95.14, 2019 95.48, 2022 123.10, 2025 109.61; 1974 138.07 (series high since 1961). 2026 partial-year value (112.6) not used.

## [world/bad] 7 in 10 children in poorer countries can't read by age 10
- Span: 2015–2022 (7 yrs, recent)
- URL: https://www.worldbank.org/en/news/press-release/2022/06/23/70-of-10-year-olds-now-in-learning-poverty-unable-to-read-and-understand-a-simple-text
- Chart points: World Bank et al., 'The State of Global Learning Poverty: 2022 Update' and launch presentation (thedocs.worldbank.org/.../State-of-Global-Learning-Poverty-2022-HD-PL-presentation.pdf): 'Between 2015 and 2019, learning poverty rose slightly from 53% to 57%'; 2022 = 70% (simulation of pandemic impact, the report's 'preferred simulation'). Caveat: the 2022 point is a model estimate, and 2015 was estimated with an earlier data vintage. This is the latest global estimate published.

## [world/bad] Drug-resistant infections kill over a million a year
- Span: 1990–2021 (31 yrs, decades)
- URL: https://www.ox.ac.uk/news/2024-09-17-antibiotic-resistance-has-claimed-least-one-million-lives-each-year-1990
- Chart points: GBD 2021 Antimicrobial Resistance Collaborators, Lancet 2024;404:1199–226. 2021: 1.14M (95% UI 1.00–1.28) attributable deaths (abstract). 2019: 1.27M (EurekAlert press release for the paper: 'AMR deaths in 2021 were lower than in 2019 (1.27 million direct AMR deaths)'). 1990: about 1.06M — derived from the paper's statement that annual attributable deaths rose about 8% 1990–2021 (Oxford press release); fact-checker should confirm the exact 1990 figure in the paper's Results section. Forecast for 2050 (1.91M) not charted.

## [world/good] Access to essential health care keeps improving
- Span: 2000–2023 (23 yrs, decades)
- URL: https://data.who.int/indicators/i/3805B1E/9A706FD
- Chart points: WHO Global Health Observatory, indicator UHC_INDEX_REPORTED (SDG 3.8.1), SpatialDim GLOBAL, via ghoapi.azureedge.net: 2000 54, 2005 57, 2010 63, 2015 68, 2019 70, 2021 70, 2023 71. Matches WHO fact sheet (Dec 2025): 'increased from 54 to 71 between 2000 and 2023'.

## [world/good] Preschool enrollment has nearly quadrupled since 1970
- Span: 1970–2020 (50 yrs, 50+)
- URL: https://data.worldbank.org/indicator/SE.PRE.ENRR?locations=1W
- Chart points: World Bank WDI SE.PRE.ENRR (UNESCO UIS), WLD: 1970 15.86, 1980 21.03, 1990 28.72, 2000 33.00, 2010 46.22, 2015 55.95, 2020 60.86 (latest world value in WDI).

## [world/good] The world spends a growing share of income on research
- Span: 1996–2023 (27 yrs, decades)
- URL: https://data.worldbank.org/indicator/GB.XPD.RSDV.GD.ZS?locations=1W
- Chart points: World Bank WDI GB.XPD.RSDV.GD.ZS (UNESCO Institute for Statistics), WLD: 1996 1.96, 2000 2.05, 2005 1.95, 2010 2.00, 2015 2.10, 2018 2.22, 2020 2.46, 2023 2.60.

## [world/good] Researchers per person up by half since 2000
- Span: 2000–2020 (20 yrs, decades)
- URL: https://data.worldbank.org/indicator/SP.POP.SCIE.RD.P6?locations=1W
- Chart points: World Bank WDI SP.POP.SCIE.RD.P6 (UNESCO UIS), WLD: 2000 1080.9, 2005 1195.0, 2010 1267.1, 2015 1380.8, 2018 1523.8, 2020 1651.6 (latest world value).

## [world/good] More births are attended by trained health workers
- Span: 2000–2019 (19 yrs, decades)
- URL: https://data.worldbank.org/indicator/SH.STA.BRTC.ZS?locations=1W
- Chart points: World Bank WDI SH.STA.BRTC.ZS (WHO/UNICEF joint database), WLD aggregate: 2000 61.97, 2010 69.44, 2019 83.27 (only world values published). UNICEF's own global figure for 2018–2024 is about 86%.

## [world/good] Open defecation fell by four-fifths since 2000
- Span: 2000–2024 (24 yrs, decades)
- URL: https://data.worldbank.org/indicator/SH.STA.ODFC.ZS?locations=1W
- Chart points: World Bank WDI SH.STA.ODFC.ZS (WHO/UNICEF Joint Monitoring Programme), WLD: 2000 21.96, 2005 17.89, 2010 14.15, 2015 10.64, 2020 7.10, 2024 4.35.

## [world/good] Far more people have high blood pressure under control
- Span: 1990–2019 (29 yrs, decades)
- URL: https://ghoapi.azureedge.net/api/NCD_HYP_CONTROL_A
- Chart points: WHO Global Health Observatory indicator NCD_HYP_CONTROL_A (effective treatment coverage, age-standardized; NCD-RisC estimates), SpatialDim GLOBAL, both sexes, via ghoapi.azureedge.net: 1990 5.2, 1995 6.6, 2000 9.1, 2005 12.8, 2010 16.5, 2015 19.3, 2019 20.8 (latest in GHO). Still means about 4 in 5 people with hypertension are not controlled. URL is the WHO GHO OData endpoint for the indicator (filter SpatialDim = GLOBAL, Dim1 = SEX_BTSX).

## [world/bad] Child obesity worldwide is seven times its 1980 level
- Span: 1980–2024 (44 yrs, decades)
- URL: https://ghoapi.azureedge.net/api/NCD_BMI_PLUS2C
- Chart points: WHO Global Health Observatory indicator NCD_BMI_PLUS2C (obesity among children and adolescents, BMI-for-age > +2 SD, crude), SpatialDim GLOBAL, both sexes, age group 5–19, via ghoapi.azureedge.net: 1980 1.1, 1990 1.9, 2000 3.2, 2005 4.0, 2010 4.9, 2015 5.9, 2020 7.2, 2024 8.2.

## [world/bad] Nearly a third of adults don't get enough exercise
- Span: 2000–2022 (22 yrs, decades)
- URL: https://www.who.int/data/gho/data/indicators/indicator-details/GHO/prevalence-of-insufficient-physical-activity-among-adults-aged-18-years-(age-standardized-estimate)-(-)
- Chart points: WHO Global Health Observatory indicator NCD_PAA (prevalence of insufficient physical activity among adults 18+, age-standardized; Strain et al., Lancet Global Health 2024), SpatialDim GLOBAL, both sexes, via ghoapi.azureedge.net: 2000 23.4, 2005 24.7, 2010 26.4, 2015 28.2, 2019 29.9, 2022 31.3. 'Insufficient' = under 150 min moderate activity per week. Confirm GHO page slug.

## [world/bad] Teens' math scores in rich countries hit a record low
- Span: 2003–2025 (22 yrs, decades)
- URL: https://www.oecd.org/en/publications/pisa-2025-results-volume-i_73451bc5-en.html
- Chart points: OECD PISA 2025 Results (Volume I), Sept 2026; series via OWID grapher 'pisa-test-score-mean-performance-on-the-mathematics-scale', entity 'OECD countries': 2003 499.5, 2006 490.4, 2009 491.7, 2012 488.2, 2015 484.9, 2018 487.0, 2022 472.4, 2025 463.0. Reading (same source, 'pisa-test-score-mean-performance-on-the-reading-scale'): 2000 493.5 → 2025 460.9. OECD press release: 'lowest average ever recorded… in mathematics and reading'. Note: the set of OECD countries in the average can differ by round.

## [world/bad] Landmine casualties are rising again
- Span: 2023–2025 (2 yrs, recent)
- URL: https://www.hrw.org/news/2026/11/24/landmines-new-use-production-undermine-ban-treaty
- Chart points: Landmine Monitor (ICBL-CMC). 2025: 6,929 (Landmine Monitor 2026, via HRW release Nov 24 2026: 'at least 6,929 people in 2025, the highest annual total since 2020'). 2024: 6,279 and 2023: 5,757 (Landmine Monitor 2025 press release / Humanity & Inclusion summary). Only 3 points; Monitor annual reports go back to 1999 (record low in the early 2010s) — fact-checker could add earlier years from the Monitor's casualty tables.

## [world/good] Global income inequality fell from 1990 to 2019
- Span: 1990–2019 (29 yrs, decades)
- URL: https://blogs.worldbank.org/en/opendata/income-growth-of-the-poor-matters-for-reducing-global-income-ine
- Chart points: World Bank (Poverty and Inequality Platform, Sept 2024 vintage), Data Blog 'Income growth of the poor matters for reducing global income inequality': 'The global Gini index fell from 70 points in 1990 to 62 points by 2019'; also World Bank SDG Atlas Goal 10 ('about 70 in 1990 to 62 in 2019'; 2020 saw the largest increase in three decades). 2008 = 67 from World Bank Poverty and Shared Prosperity 2016 (older data vintage, Lakner/Milanovic). UNSURE: the 2008 point is from a different vintage; the Sept 2024 PIP figure 1a has annual values that should replace it.

## [world/bad] Greenhouse gas emissions hit a new record
- Span: 1970–2024 (54 yrs, 50+)
- URL: https://data.worldbank.org/indicator/EN.GHG.ALL.MT.CE.AR5?locations=1W
- Chart points: World Bank WDI EN.GHG.ALL.MT.CE.AR5 (Total greenhouse gas emissions excluding LULUCF, Mt CO2e, AR5 GWPs; source EDGAR/JRC), WLD, Mt ÷ 1000: 1970 23.23, 1980 28.44, 1990 32.25, 2000 35.79, 2005 40.92, 2010 45.43, 2015 48.45, 2020 48.96, 2024 53.21.

## [world/bad] Renewable fresh water per person has fallen by 60%
- Span: 1961–2022 (61 yrs, 50+)
- URL: https://data.worldbank.org/indicator/ER.H2O.INTR.PC?locations=1W
- Chart points: World Bank WDI ER.H2O.INTR.PC (FAO AQUASTAT), WLD: 1961 13,680; 1970 11,321; 1980 9,330; 1990 7,772; 2000 7,028; 2010 6,182; 2020 5,476; 2022 5,393. Note a small series break in 1992 (7,638 in 1991 → 7,984 in 1992). The total resource is roughly fixed, so the per-person figure tracks population.

## [world/bad] Malaria infection rate has crept up since 2015
- Span: 2015–2024 (9 yrs, recent)
- URL: https://www.who.int/teams/global-malaria-programme/reports/world-malaria-report-2025
- Chart points: WHO World Malaria Report 2025 (Dec 2025): 282M cases in 2024, incidence 64 per 1,000 at risk; 2023 incidence 62.7 (WHO GHO malaria page); 2015 = 59 (WMR 2025: incidence 'grew in the period 2015–2024 from 59 to 64'; GHO: '8.5% global increase in incidence rate since 2015'). Only 3 points; WMR annex Table with annual incidence 2000–2024 can fill in (2000 ≈ 79).

## [world/good] Hepatitis B infection in young children keeps falling
- Span: 2015–2024 (9 yrs, recent)
- URL: https://www.who.int/data/gho/data/indicators/indicator-details/GHO/hepatitis-b-surface-antigen-(hbsag)-prevalence-among-children-under-5-years
- Chart points: WHO Global Health Observatory indicator SDGHEPHBSAGPRV (SDG 3.3.4), SpatialDim GLOBAL, age group under 5, via ghoapi.azureedge.net: 2015 0.8, 2016 0.8, 2017 0.7, 2018 0.7, 2019 0.7, 2020 0.7, 2021 0.6, 2022 0.6, 2023 0.6, 2024 0.6. UNSURE: values are rounded to 0.1 so the chart is coarse; pre-vaccine era prevalence was ~4.7% (WHO), not in this series. Confirm GHO page slug.
