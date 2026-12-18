# Custom Dataset Documentation
The dataset, [RockEpicCategoryInflationEdited.csv](data/RockEpicCategoryInflationEdited.csv) is the complete dataset. This dataset contains 9 columns holding 293 rows of data. This data comes from the [H1B Salary Database](https://h1bdata.info/index.php). This data is public information provided by the Department of Labor. Labor Condition Applications(LCA) are needed to hire foreign workers and as a result are public. These LCAs hold a lot of information regarding salaries, job titles, and starting dates. To create this dataset, I scraped the database for two companies. Epic Games Inc and Rockstar Games Inc. These two companies are very large and prominent in the games industry. It seemed reasonable to use these two companies to build the dataset since they had a lot of LCAs on the website. I needed more information than the website provided, so I added two columns at the end. My datasets column variables and their descriptions are as follows:
- Employer: The company who submitted the LCA
- Job Title: The type of job an employee is going to work.
- Salary (USD): The amount of money made in a year, in U.S. currency.
- Location: The place the job will be.
- Submit Date: The date the company submitted the LCA.
- Starting Date: The date the employee starts work.
- Adjusted Salary (2020 USD): The amount of money made in a year, adjusted to the value of the U.S. dollar in 2020.
- Job Category: The broader area that an employee works in.

## Transformative Steps
The first creation of the dataset, collected with my [table_scraping](code/table_scraping.py) script resulted in [Rockstar_Epic_H1B_Job_Salaries.csv](data/Rockstar_Epic_H1B_Job_Salaries.csv). This was the raw data with all data left unchanged. This was a good place to start, but the LCAs had been submitted through many years. I required adding a new column that represented the inflation/deflation that has happened across years. I settled on the year 2020 since the data I planned on auditing had many submissions from that year. Using my [inflation_adjust script](code/inflation_adjust.py), I had a new dataset called [Rockstar_Epic_H1B_Job_Salaries_Adjusted.csv](data/Rockstar_Epic_H1B_Job_Salaries_Adjusted.csv). This dataset lost several rows of data that were submitted in 2026 since the inflation library I used did not have the capability to calculate it. 

The dataset went through two more transformations. In order to have overlap between my custom dataset and the to be audited dataset, I wanted to put rows of data into categories. Using my [categorizer script](code/categorizer.py), rows of data were given a 'Job Category' based on their job title. If a job title had the words "Lead", "Director", "Senior", etc., I would label them as seniors. If a job title had words like "Programmer", "Engineer", "QA", "Artist", I would categorize them as such. The biggest issue with this is that a lot of people are labeled 'Software Developers' even if they have varying job titles. However, I stuck with this because I was roughly following how the dataset I planned to audit categorized these job titles. Regardless, this resulted in [RockEpicCategoryInflation.csv](data/RockEpicCategoryInflation.csv). 

After all that, I went through every instance of 'Senior' to further categorize their job category. If the job title had words like "programmer", "engineer", etc., I would label them as "Senior X" where X is whatever dominant word was in their job title. This still resulted in a lot of uncategorized rows of data and lots of generic rows labeled "Seniors". This resulted in a lot of data going unused. However, the data remains because the salary data is still valuable. This is seen in the final version of the dataset [RockEpicCategoryInflationEdited.csv](data/RockEpicCategoryInflationEdited.csv). 

### Reuse Conditions
You are free to reuse this custom dataset and the scripts that went into it to your liking. Change the user-agent to an appropriate user-agent when scraping.

To get started, run 

```
pip install -r requirements.txt
```



If you are not transforming the data, be aware that the Job Category column is very intepretative. There is room for improvement there in how you categorize it. 


# Global_GameDev_Salaries Audit

The dataset I audited was created by Evva Karr. They are a veteran in the games industry. Karr is the CEO and Founder of the company, Glitch. Separate of that, Karr created an open survey for game developers to share their salaries. Karr made this survey in 2020 with the goal of helping people to get paid what they deserve (Karr, 2021). This dataset added data between the years 2020-2022. This directory has since then not added more data. As a result, this dataset rests with 800 rows of data from game developers all over the world. The [Global Game Dev Salaries dataset](data/Global_GameDev_Salaries_EvvaKarr.csv) records the job title, country, currency, gross salary in USD and their own currency, gender, ethnicity and more. This was a comprehensive dataset that would allow for a lot of analysis of many types of questions. This dataset inspired the entirety of the project. I wanted to investigate the demographics of game developers. I wanted to investigate the differences between Male and Female developers in the industry. 

To analyze these topics, I used a [jupyter notebook](notebooks/salary_Analysis.ipynb), pandas, and altair. I looked at the initial dataset from Karr that revealed that of the 819 responses, 494 respondees were male. 268 were female. This male dominance seems to be consistent with other research in the industry(Buck, 2022). I decided to make a subset of the data. I first filtered out non-American responses. Since the custom dataset was comprised of only American LCAs, even if foreign salaries were adjusted to USD, they would be lower than American salaries. I also filtered the data to only rows from 2020. I did this so I would not have to adjust for inflation or other mishaps. Additionally, for the majority of the analysis I filtered out genders that fell outside of the typical binary. Unfortunately, there was not a lot of data with these identities and were hard to analyze. For the scope of this project, it was limited to the analysis between male and female respondees. This resulted in the final subset being 332 rows of data. 

From there, I created a histogram to visualize wage distribution between male and female respondees. The histogram shows a couple of points that may be obvious, but are valuable to see regardless. First, the majority of respondees in this subset continue to be male. Additionally, male respondees also have more high paying jobs in the highest salary tiers, in particular the $150,000-$200,000 bracket had a 1:10 female to male ratio. However, that population was low with only 22 respondees being in that bracket. The majority, 151 respondees, fell into the $50,000-$100,000 salary bracket where the amount of male and female respondees are pretty close. About 43% of people in that bracket were female. Below is the histogram visualization. 
![Female and Male Salary Histogram](images/karrFemaleMaleHist.png)

From there, I examined three common jobs categories in Karr's dataset. I examined software developers, artists, and producers. I created three boxplot visualizations to show the range of salaries between male and female respondees. For software developers and artists, male respondees had higher salary medians than female respondees. In fact, male respondees made about 5.5% and 9.2% more, respectively. Producers, interestingly, had more female in population and also had a higher median salary than males with a 24% higher median. In the end, male respondees made more money than female respondees in most fields with some exceptions.     

![Box plot of Software Developers](images/boxSoftware.png)
![Box plot of Artists](images/boxArtists.png)
![Box plot of Producers](images/boxProducers.png)

## Limitations
This data could be even more useful if we knew what companies these people worked at. However, that would be too much information and would make this less anonymous. Additionally, comparisons to the custom dataset are difficult. The custom dataset is made up of LCAs and are influenced by immigration policy. Adding on to that, the companies that I scraped are two of the wealthiest in the industry. They have a lot more money to spend when hiring developers. As a result, attempts to compare are difficult with skewed data and not even truly comparable data. 

# Why Investigate?
The discussion of wage discrimination is not new. There are many social factors that affect wages and social mobility. Men (primarily White men) are the majority of workers in video game development(Buck, 2022). This seems to be seen in Karr's dataset where, around 60% are male and 33% are female. 

Alison R. Buck, investigated some features of video game development that may result in largely male development teams. Buck examines the idea of identity wages. These "wages" represent the wages that one is paid in the form of being surrounded by people like you. Video game development is prone to crunch work, unpaid overtime, and many other challenges. Many developers go underpaid, women even more-so because there of a atmosphere of "masculine camaraderie"(Buck, 2022). 

This is seen across the industry. In the company, Riot Games, they have quite a large female portion making up their staff, hovering around 20%. Despite this, many women have given interviews citing a "sexist 'bro culture'"(Bailey, 2019). In fact, across Riot's top management of 23 people, 21 are men. 

Eric N. Bailey, in an investigation of gender composition in game development, notes that at Rockstar North, "the UK’s Gender Pay Gap database revealed that women working there earn a mean of 36% that of men". Bailey explains at the same time that this statistic does not show that women are making less for the same position(Bailey, 2019). 

Survey data in regards to wage discrimination is not new or novel, but finding data in regards to their job categories can empower people to advocate for oneself. While this investigation seeks to find wage discrimination in the games industry, it is ultimately meant to help people fight for better salaries based on their job title/category. 

# Reflection

This was a very difficult thing to research. I definitely bit more than I could chew. The statistical analysis could have been deeper and more novel. However, I am an amateur in regards to statistical analysis so I think I did pretty decent. There is a lot of interesting avenues to take this data though. We can examine to see if there are differences between queer identities and non-queer identities, the differences between foreign workers and citizens, or even comparing the people in Karr's dataset to employees from Epic and Rockstar. This research has opened my interest into exploring other areas of the game industry and the people involved. 

# References

Bailey, E. N., Miyata, K., & Yoshida, T. (2019). Gender composition of teams and studios in video game development. Games and Culture, 16(1), 155541201986838. https://doi.org/10.1177/1555412019868381


Buck, A. R. (2022). The price of consent: Identity wages in the games industry. Journal of Contemporary Ethnography, 51(6), 868–894. https://doi.org/10.1177/08912416221085558

Evva Karr (@EvvaKarr) on x. X (formerly Twitter). (2021, August 12). https://x.com/EvvaKarr/status/1425938472146292746 