# Sources

## Think first

Fill in each blank yourself, in plain words, before you look at the
request. Your agent leaves this section alone.

Section 2, the Census API. The request must name:

- the dataset and year: American Community Survey ("ACS") 5-year estimates - the most recent year. I expect that to be 2024, covering 2020 to 2024. 
- the fields: total population and median household income. Codes: B01003_001E and B19013_001E
- the places: every county in California (state code 06)
- who is asking: me, identified by my Census API key

Section 3, the USAFacts connector. You expect the request to name:

- the source: U.S. Bureau of Labor Statistics, reached through the USAFacts connector
- the places: California and the United States
- the years: the last 24 months available, roughly late 2024 through late 2026. 

## Template

Leave this template as it is. Each source note is a copy of it, added
under "Source notes".

1. Which method did the pull use?
2. What is the source, its URL, the date, and the exact request that
   would repeat the pull?
3. Why did this method fit this data?
4. Did the rows pass through your agent on the way to the file?
5. What did you compare to check the data, and what were the two
   values?

## Source notes

### Census API: California county population and income

1. Which method did the pull use?

   The Census Data API, called from a Python script
   (workshop-03/pulls/census_counties.py) in the .venv environment.

2. What is the source, its URL, the date, and the exact request that
   would repeat the pull?

   - Source: U.S. Census Bureau, American Community Survey 5-year
     estimates, 2020-2024 (variables B01003_001E total population and
     B19013_001E median household income), all 58 California counties.
   - URL: https://api.census.gov/data/2024/acs/acs5
   - Date pulled: 2026-12-01
   - Exact request (key replaced by KEY):
     https://api.census.gov/data/2024/acs/acs5?get=NAME,B01003_001E,B19013_001E&for=county:*&in=state:06&key=KEY
   - Key check (2026-12-01): workshop-03/pulls/check_key.py searched for the exact CENSUS_API_KEY value in all 44 files Git would commit and in all 23 commits (file contents and messages) on every ref; it was found nowhere, and Git still ignores .env.
   - To repeat: the exact request URL above (with your own key in place
     of KEY) repeats this pull exactly. Running
     `.venv/bin/python workshop-03/pulls/census_counties.py` may pick a
     newer ACS 5-year year than 2024.

3. Why did this method fit this data?
The Census Bureau offers an API, and the source is known. The script is a saved copy of the request: dataset, year, fields, places, and key. Anyone can run it and get the same pull (a later run may use a newer ACS year, which the note says). Also, 58 rows and 2 fields are small enough for one request.
4. Did the rows pass through your agent on the way to the file?
Partly, yes. The script itself only printed the request and a row count. But Claude displayed the first rows of the CSV file in the chat (the "OUT year,NAME,..." block), so those values reached the model. This is acceptable for public Census data. With client data like Meridian's, we'd run the script ourselves and keep the AI agent out of the output.
5. What did you compare to check the data, and what were the two
   values?
I compared the LA County median household income (B19013), ACS 5-year 2024. My CSV showed 90,112, which matches data.census.gov's estimate of 90,112 (±392) for median household income in the past 12 months (in 2024 inflation-adjusted dollars). Both come from the Census, which proves the script asked for the right year, field, and place. It doesn't prove the Census estimate itself is right.

### USAFacts connector (bls): California and U.S. monthly unemployment rate

1. Which method did the pull use?

   The USAFacts connector (MCP server), source `bls`. The connector
   returned the observations to the agent as JSON, and the agent wrote
   them to workshop-03/data/usafacts_unemployment.csv. No script.

2. What is the source, its URL, the date, and the exact request that
   would repeat the pull?

   - Source: U.S. Bureau of Labor Statistics. Unemployment rate,
     seasonally adjusted, monthly, November 2024 to October 2026.
     California: LASST060000000000003, Local Area Unemployment
     Statistics. United States: LNS14000000, Current Population Survey.
   - URL: https://data.bls.gov/pdq/SurveyOutputServlet?series_id=LASST060000000000003&series_id=LNS14000000&years_option=specific_years&from_year=2024&to_year=2026
   - Date pulled: 2026-12-01 local time (the connector's `date_accessed`
     says 2026-12-02).
   - Citation, exactly as the connector returned it (from the
     `getSeriesData` call):

     ```json
     {"title":"Fetch observations for up to 50 BLS series.","access_url":"https://api.bls.gov/publicAPI/v2/timeseries/data/","public_url":"https://data.bls.gov/pdq/SurveyOutputServlet?series_id=LASST060000000000003&series_id=LNS14000000&years_option=specific_years&from_year=2024&to_year=2026","resource_name":"BLS series LASST060000000000003, LNS14000000","date_published":null,"date_ingested":null,"author":"Bureau of Labor Statistics (BLS)","publisher":"U.S. Bureau of Labor Statistics","date_accessed":"2026-12-02","source_type":"api","disclaimer":"This product uses the Bureau of Labor Statistics (BLS) Data API but is not endorsed or certified by BLS. BLS.gov cannot vouch for the data or analyses derived from these data after the data have been retrieved from BLS.gov.","tos_url":"https://www.bls.gov/developers/termsOfService.htm"}
     ```

   - Every tool call, in order, with exact arguments:
     1. `list_sources` with no arguments
     2. `get_source` `{"source_id": "bls"}`
     3. `get_source` `{"source_id": "fred"}` (compared as a candidate;
        not used for the pull)
     4. `get_source_tools` `{"source_id": "bls", "tools": ["searchSeries", "resolveSeries", "listSeriesDimensions", "getSeriesData"]}`
     5. `call_source_tool` `{"source_id": "bls", "tool_name": "searchSeries", "arguments": {"query": "unemployment rate California", "survey": "la"}}`
        returned LASST060000000000003, "Unemployment Rate: California (S)".
     6. `call_source_tool` `{"source_id": "bls", "tool_name": "getSeriesData", "arguments": {"seriesid": ["LASST060000000000003", "LNS14000000"], "startyear": "2024", "endyear": "2026", "catalog": true}}`
        returned January 2024 to October 2026. The file keeps the last
        24 months.
   - LNS14000000 comes from the key series table in the connector's
     `bls` playbook. The catalog in call 6 confirms it: "(Seas)
     Unemployment Rate", seasonally adjusted, ages 16 and over.
   - No value: October 2025 for both series ("Data unavailable due to
     the 2025 lapse in appropriations."). The value is left blank, and
     the footnote is in the `footnote` column.

3. Why did this method fit this data?
I didn't know which agency had the data, and the connector found the producer (BLS) and pulled it with no script. The trade-off is that the agent writes the request, so I have to check its tool calls.
4. Did the rows pass through your agent on the way to the file?
Fully, yes. The connector returned the values to Claude as JSON, and Claude typed them into the CSV file itself. That's why I checked the whole column, and with client data like Meridian's I'd avoid it.
5. What did you compare to check the data, and what were the two
   values?
I compared the entire California column in my CSV against the Bureau of Labor Statistics page for series LASST060000000000003 (data.bls.gov), and all 23 months with values matched. For example, September 2026 was 5.1% in both my CSV and on the BLS website. October 2025 is blank in my CSV and on the website because BLS couldn't publish it during the 2025 government shutdown. I would leave it blank and flag it rather than fill it in with an estimate.

### Firecrawl scrape: largest U.S. public companies by revenue (Wikipedia)

1. Which method did the pull use?

   Firecrawl, its `firecrawl_scrape` tool, on the local `firecrawl`
   connector (not claude.ai Firecrawl). One call, 1 credit. The result
   was too large to show, so the connector saved it to a file. That file
   was copied unchanged to
   workshop-03/data/largest_companies_firecrawl_raw.json, and
   workshop-03/pulls/largest_companies.py turned the copy into the CSV.
   No rows were retyped.

2. What is the source, its URL, the date, and the exact request that
   would repeat the pull?

   - Source: Wikipedia, "List of largest companies in the United States
     by revenue", first table, under the heading "List of the largest
     public / publicly traded companies": 100 rows, ranks 1 to 100,
     7 columns.
   - URL: https://en.wikipedia.org/wiki/List_of_largest_companies_in_the_United_States_by_revenue
   - Permalink to the page version that was scraped (cached
     2026-12-01T03:31Z):
     https://en.wikipedia.org/w/index.php?title=List_of_largest_companies_in_the_United_States_by_revenue&oldid=1354288064
   - How the oldid was matched: per the page history, revision 1354288064 (13:37, 15 May 2026) is the latest edit, with no edits between it and the 2026-12-01T03:31Z cached copy.
   - Date pulled: 2026-12-01. Firecrawl served a cached copy
     (`"cacheState": "hit"`, `"cachedAt": "2026-12-01T03:31:14.618Z"`),
     so the content is as of that time, not a live fetch.
     `scrapeId`: 01a23435-441a-70fc-b7bf-ea9dfba8f6ec.
   - Exact request: `firecrawl_scrape` on the local `firecrawl`
     connector with
     `{"url": "https://en.wikipedia.org/wiki/List_of_largest_companies_in_the_United_States_by_revenue", "formats": ["markdown"], "onlyMainContent": true}`
     plus this `objective`, word for word: "Save the table of the
     largest US public companies by revenue as a CSV for a data-methods
     workshop."
     Add `"maxAge": 0` to force a live fetch instead of the cache.
   - Request that repeats this pull exactly: `firecrawl_scrape` on the
     local `firecrawl` connector with
     `{"url": "https://en.wikipedia.org/w/index.php?title=List_of_largest_companies_in_the_United_States_by_revenue&oldid=1354288064", "formats": ["markdown"], "onlyMainContent": true, "maxAge": 0}`
     plus this `objective`, word for word: "Save the table of the
     largest US public companies by revenue as a CSV for a data-methods
     workshop."
   - Then run: `.venv/bin/python workshop-03/pulls/largest_companies.py`
   - What the script changes: it removes markdown markup only. Links
     become their text. The Increase/Decrease arrow images become their
     alt text, because they carry the sign of revenue growth. `<br>`
     becomes a space. Numbers keep their commas and % signs. Two rows
     read "Increase2.0%" and "Increase3.3%" with no space, as in the
     scraped markdown.

3. Why did this method fit this data?
The information is available only on a webpage, organized in a table. Wikipedia offers an API and downloadable data, but its standard options provide the page markup rather than the table. For a single page, scraping is a reasonable approach. The tradeoff is that it can break if the page's layout changes.
4. Did the rows pass through your agent on the way to the file?
Partly. The result was too large to display, so Firecrawl saved it as a file. Claude copied the file and used a script to convert it into a CSV, without retyping any rows. However, Claude did see the page content through the scrape and summarized a few values in the chat, so some of the data reached the model.
5. What did you compare to check the data, and what were the two
   values?
I scanned all 100 rows in the Revenue column and confirmed each contained a number, then checked the headings and the count of 100 companies against the page. The two figures are Walmart's revenue of 680,985 (USD millions) in my CSV and total revenues of $680,985 million for fiscal 2025 in Walmart's 10-K on SEC EDGAR. They match, and the 10-K is an independent source, unlike Wikipedia.

## A source I checked

The data I wanted is which Amazon Prime benefits members use beyond fast shipping (expedited shipping such as same-day delivery, or 2-3 day delivery), such as Prime Video, Music, Reading, Rx, and Gaming, and how often. The data could then potentially answer the question: how could Amazon get members to use more Prime benefits? As of right now, only Amazon has the actual records of its members using each benefit, and it doesn't publish the data. Public versions are surveys run by private research firms and sold as paid reports. None offers a download or API. Hence, any public source gives survey answers about use (self-reported), not counts of actual use. I'd use the CIRP Amazon Report, which is based on CIRP's own 2024 survey. It's a Substack article, paywalled, and it covers Prime Video only (watch frequency, and how use changes with membership length). I chose it over Search Logistics, which only collects other sources' numbers and has no benefit-usage data beyond shipping, and over the eMarketer chart, which is from 2017 and doesn't name its original survey. However, the flaws in my pick are that it only covers Prime Video, not other Prime benefits, and it's self-reported survey data, not actual usage. It's also paywalled, and the preview doesn't give sample size, dates, or methods. So I'd treat it as a stand-in for Amazon's internal usage data.

## Which method first

The data I'd want is which Amazon Prime benefits members use beyond fast shipping, and how often. Only Amazon holds the real usage records, so I'd use CIRP's 2024 survey, which comes as a paywalled Substack article. I'd try Firecrawl first. CIRP doesn't seem to offer an API, no MCP connector reaches it because it isn't a government agency, and it doesn't seem to offer a downloadable file. Since Firecrawl cannot get past a paywall, I would use it for the free preview and read the paid content myself. To check the data, I would see whether the survey's direction lines up with what Amazon does report, such as membership counts and subscription revenue. Since Amazon doesn't publish usage data, this is a partial check, not proof. The paid content couldn't go through my agent, because I would have to pay for it and my agent cannot sign in as me or pass it around, and the firm's terms of use may not allow copying or scraping its report. If Amazon ever shared real customer data with me as a client, the same confidentiality rule as Meridian would apply.